"""Synthetic-data tests for the Binance data pipeline. Run: python3 -m pytest -q tests"""
import csv, hashlib, io, json, os, subprocess, sys, zipfile
import numpy as np, pyarrow as pa, pyarrow.parquet as pq, pytest

HERE = os.path.dirname(os.path.abspath(__file__))
PIPE = os.path.join(HERE, "..", "pipeline")
sys.path.insert(0, PIPE)
import build  # noqa: E402
import fetch_from_manifest as ffm  # noqa: E402

MIN, HOUR = 60_000, 3_600_000
T0 = 1735682400000          # 2024-12-31 22:00 UTC
T1 = 1735689600000          # 2025-01-01 00:00 UTC (files from here use microseconds)


def kline(t_ms, step, px, unit="ms", dur=None):
    m = 1000 if unit == "us" else 1
    close = (t_ms + (dur or step) - 1) * m + (999 if unit == "us" else 0)
    p = f"{px:.8f}"; hi = f"{px + 1:.8f}"; lo = f"{px - 1:.8f}"
    return f"{t_ms * m},{p},{hi},{lo},{p},1.00000000,{close},{px:.8f},3,0.50000000,{px / 2:.8f},0"


def write_zip(path, lines):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with zipfile.ZipFile(path, "w") as z:
        z.writestr(os.path.basename(path).replace(".zip", ".csv"), "\n".join(lines) + "\n")


@pytest.fixture(scope="module")
def dataset(tmp_path_factory):
    root = str(tmp_path_factory.mktemp("data")); sym = "TESTUSDT"
    raw = f"{root}/raw"
    # 1m Dec (ms): 22:00-23:59 with 22:30-22:34 missing (5 candles) -> must NOT be filled
    m_dec = [kline(T0 + i * MIN, MIN, 100 + i) for i in range(120) if not 30 <= i < 35]
    write_zip(f"{raw}/monthly/1m/{sym}/{sym}-1m-2024-12.zip", m_dec)
    # 1m Jan 1 (us): 00:00-00:59, plus one candle 14.789 s off the grid
    m_jan = [kline(T1 + i * MIN, MIN, 300 + i, "us") for i in range(60)]
    m_jan.append(kline(T1 + 60 * MIN + 14789, MIN, 400, "us"))
    write_zip(f"{raw}/daily/1m/{sym}/{sym}-1m-2025-01-01.zip", m_jan)
    # official 1h: 22:00, 23:00 (ms) and 00:00 (us); 23:00 open deliberately differs from 1m
    h = [kline(T0, HOUR, 100), kline(T0 + HOUR, HOUR, 555)]
    write_zip(f"{raw}/monthly/1h/{sym}/{sym}-1h-2024-12.zip", h)
    write_zip(f"{raw}/daily/1h/{sym}/{sym}-1h-2025-01-01.zip", [kline(T1, HOUR, 300, "us")])
    subprocess.run([sys.executable, "-I", os.path.join(PIPE, "build.py"), root, sym], check=True)
    rep = json.load(open(f"{root}/reports/json/{sym}.json"))
    return root, sym, rep


def test_no_gap_filling(dataset):
    root, sym, rep = dataset
    t = pq.read_table(f"{root}/parquet/official/1m/{sym}.parquet")
    assert t.num_rows == 115 + 61
    assert rep["datasets"]["1m"]["missing_aligned_slots"] == 5
    gaps = [g for g in rep["datasets"]["1m"]["gaps"] if g["kind"] == "missing"]
    assert gaps[0]["missing_slots"] == 5


def test_microseconds_normalized_and_raw_preserved(dataset):
    root, sym, rep = dataset
    t = pq.read_table(f"{root}/parquet/official/1m/{sym}.parquet").to_pydict()
    i = t["raw_open_time"].index(T1 * 1000)
    assert t["time_unit"][i] == "us"
    assert int(t["open_time"][i].timestamp() * 1000) == T1
    assert rep["datasets"]["1m"]["rows_us_unit"] == 61 and rep["datasets"]["1m"]["rows_ms_unit"] == 115


def test_misaligned_flagged_not_shifted(dataset):
    root, sym, rep = dataset
    t = pq.read_table(f"{root}/parquet/official/1m/{sym}.parquet").to_pydict()
    idx = [k for k, f in enumerate(t["is_misaligned"]) if f]
    assert len(idx) == 1 and t["raw_open_time"][idx[0]] == (T1 + 60 * MIN + 14789) * 1000


def test_derived_kept_separate_and_incomplete_flagged(dataset):
    root, sym, rep = dataset
    off = pq.read_table(f"{root}/parquet/official/1h/{sym}.parquet")
    der = pq.read_table(f"{root}/parquet/derived_from_1m/1h/{sym}.parquet").to_pydict()
    assert off.num_rows == 3                                  # official file untouched
    assert der["n_1m_candles"][0] == 55 and der["is_complete"][0] is False
    assert der["is_complete"][1] is True
    assert der["has_misaligned_1m_source"][-1] is True


def test_compare_detects_open_difference(dataset):
    _, _, rep = dataset
    c = rep["compare_1h_from_1m_vs_official"]
    assert c["field_mismatches"]["open"]["in_complete_hours"] >= 1


def test_bucket_anchors():
    days = lambda d: int(np.datetime64(d, "ms").astype(np.int64))
    o = np.array([days("2024-01-03T12:00"), days("2024-01-10T12:00"), days("2024-02-29T23:59")])
    dec = pa.array([1, 1, 1], pa.int64()).cast(build.DEC)
    t = pa.table({"open_time_ms": o, "open": dec, "high": dec, "low": dec, "close": dec, "volume": dec,
                  "quote_volume": dec, "trades": pa.array([1, 1, 1]), "taker_buy_base_volume": dec,
                  "taker_buy_quote_volume": dec})
    w = build.aggregate(t, "1w")["open_time_ms"].to_pylist()
    assert w == [days("2024-01-01"), days("2024-01-08"), days("2024-02-26")]   # Mondays
    d3 = build.aggregate(t, "3d")["open_time_ms"].to_pylist()
    assert d3[0] == days("2024-01-01") and all((x // 86_400_000) % 3 == 1 for x in d3)
    mo = build.aggregate(t, "1M")
    assert mo["open_time_ms"].to_pylist() == [days("2024-01-01"), days("2024-02-01")]
    assert mo["expected_1m_candles"].to_pylist() == [31 * 1440, 29 * 1440]


def test_fetch_from_manifest_verifies(tmp_path):
    src = tmp_path / "src"; src.mkdir()
    good = src / "A-1m-2024-01.zip"; good.write_bytes(b"good-bytes")
    bad = src / "B-1m-2024-01.zip"; bad.write_bytes(b"tampered")
    for f, content in ((good, b"good-bytes"), (bad, b"original")):
        (src / (f.name + ".CHECKSUM")).write_text(f"{hashlib.sha256(content).hexdigest()}  {f.name}\n")
    man = tmp_path / "manifest.csv"
    with open(man, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["file", "source_url", "sha256_official"]); w.writeheader()
        for f, content in ((good, b"good-bytes"), (bad, b"original")):
            w.writerow({"file": f"monthly/1m/X/{f.name}", "source_url": f.as_uri(),
                        "sha256_official": hashlib.sha256(content).hexdigest()})
    root = str(tmp_path / "root")
    assert ffm.main(root, str(man)) == 1                                  # tampered file rejected
    assert os.path.exists(f"{root}/raw/monthly/1m/X/{good.name}")
    assert not os.path.exists(f"{root}/raw/monthly/1m/X/{bad.name}")
    rows = list(csv.DictReader(open(man)))
    assert ffm.process(root, rows[0])[0] == "already_verified"            # no re-download
