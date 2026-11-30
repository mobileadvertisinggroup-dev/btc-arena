"""Build clean Parquet datasets + quality checks for one symbol.

Usage: python3 -I build.py <data_root> <SYMBOL>
Never fills gaps, never shifts timestamps. Anomalies are flagged, not fixed.
"""
import csv, io, json, os, sys, zipfile, hashlib, re
from datetime import date
from pathlib import Path
import numpy as np
import pyarrow as pa, pyarrow.compute as pc, pyarrow.csv as pcsv, pyarrow.parquet as pq

ROOT = SYM = None  # set by configure()


def configure(root, sym):
    global ROOT, SYM
    ROOT, SYM = root, sym
DEC = pa.decimal128(38, 8)
DEC_COLS = {"open": 1, "high": 2, "low": 3, "close": 4, "volume": 5,
            "quote_volume": 7, "taker_buy_base_volume": 9, "taker_buy_quote_volume": 10}
MIN, HOUR, DAY = 60_000, 3_600_000, 86_400_000
STEP = {"1m": MIN, "1h": HOUR}
DERIVED = {"5m": 5*MIN, "15m": 15*MIN, "30m": 30*MIN, "1h": HOUR, "2h": 2*HOUR, "4h": 4*HOUR,
           "6h": 6*HOUR, "8h": 8*HOUR, "12h": 12*HOUR, "1d": DAY, "3d": 3*DAY, "1w": 7*DAY, "1M": None}
# Anchors confirmed against official Binance 3d / 1w files: 3d buckets start on epoch-day % 3 == 1,
# weeks start Monday 00:00 UTC (1970-01-05 = epoch + 4 days), months are calendar months.
ANCHOR = {"3d": DAY, "1w": 4*DAY}
iso = lambda ms: None if ms is None else str(np.datetime64(int(ms), "ms")) + "Z"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()


def _manifest_inputs(iv):
    """Validate the manifest and enumerate only the selected ZIPs before reading any."""
    root = Path(ROOT).resolve() / "raw"
    if root.is_symlink():
        raise ValueError("Unsafe raw directory")
    paths = {}
    seen = set()
    manifest = root.parent / "manifest/download_manifest.csv"
    if manifest.resolve() != manifest or not manifest.is_file():
        raise ValueError("Missing or unsafe download manifest")
    with manifest.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, strict=True)
        fields = reader.fieldnames or []
        required = {"kind", "interval", "symbol", "file", "source_url", "bytes",
                    "sha256_official", "sha256_local", "checksum_match"}
        if not required.issubset(fields) or len(fields) != len(set(fields)):
            raise ValueError("Invalid manifest columns")
        for row in reader:
            if None in row or any(value is None for value in row.values()):
                raise ValueError("Invalid manifest row")
            kind, interval, symbol, rel = (row[k] for k in ("kind", "interval", "symbol", "file"))
            if kind not in ("monthly", "daily") or interval not in STEP or not re.fullmatch(r"[A-Z0-9]+", symbol):
                raise ValueError("Invalid manifest identity")
            date_pattern = r"\d{4}-\d{2}" if kind == "monthly" else r"\d{4}-\d{2}-\d{2}"
            name = Path(rel).name
            match = re.fullmatch(re.escape(f"{symbol}-{interval}-") + f"({date_pattern})" + r"\.zip", name)
            if not match:
                raise ValueError("Invalid manifest filename")
            period = match[1]
            try:
                date.fromisoformat(period + ("-01" if kind == "monthly" else ""))
            except ValueError as err:
                raise ValueError("Invalid manifest period") from err
            if rel != f"{kind}/{interval}/{symbol}/{name}" or rel in seen:
                raise ValueError("Invalid or duplicate manifest path")
            seen.add(rel)
            expected_url = f"https://data.binance.vision/data/spot/{kind}/klines/{symbol}/{interval}/{name}"
            want = row["sha256_official"]
            if (row["source_url"] != expected_url or not re.fullmatch(r"[0-9a-f]{64}", want)
                    or row["sha256_local"] != want or row["checksum_match"] != "True"
                    or not re.fullmatch(r"[1-9][0-9]*", row["bytes"])):
                raise ValueError("Invalid manifest provenance")
            if symbol != SYM or interval != iv:
                continue
            paths[rel] = (root / rel, want, int(row["bytes"]), period)
    directories = [root / kind / iv / SYM for kind in ("monthly", "daily")]
    if any(directory.resolve() != directory for directory in directories):
        raise ValueError("Unsafe raw input directory")
    actual = {p.relative_to(root).as_posix() for directory in directories for p in directory.glob("*.zip")}
    if not paths or actual != set(paths):
        raise ValueError("Manifest and local ZIP set differ")
    return [paths[k] for k in sorted(paths, key=lambda k: (k.startswith("daily/"), k))]


def _verified_zip(path, want, size):
    sidecar = path.with_name(path.name + ".CHECKSUM")
    if any(p.resolve() != p or not p.is_file() for p in (path, sidecar)):
        raise ValueError(f"Missing or unsafe input: {path.name}")
    tokens = sidecar.read_text(encoding="ascii").split()
    if len(tokens) != 2 or tokens[0] != want or tokens[1].removeprefix("*") != path.name:
        raise ValueError(f"Input verification failed: {path.name}")
    with path.open("rb") as f:
        if os.fstat(f.fileno()).st_size != size:
            raise ValueError(f"Input verification failed: {path.name}")
        data = f.read(size + 1)
    if len(data) != size or hashlib.sha256(data).hexdigest() != want:
        raise ValueError(f"Input verification failed: {path.name}")
    return data


def verified_inputs(iv):
    """Return paths whose ZIP bytes and local checksum match the snapshot."""
    sources = _manifest_inputs(iv)
    for path, digest, size, _ in sources:
        _verified_zip(path, digest, size)
    return [str(path) for path, _, _, _ in sources]


def verified_csvs(iv, *, filenames=None):
    """Yield only CSV members from the exact bytes verified against the manifest."""
    sources = _manifest_inputs(iv)
    if filenames is not None:
        sources = [s for s in sources if s[0].name in filenames]
        if {s[0].name for s in sources} != filenames:
            raise ValueError("Requested archive is absent from the manifest")
    for path, digest, size, period in sources:
        member = path.with_suffix(".csv").name
        with zipfile.ZipFile(io.BytesIO(_verified_zip(path, digest, size))) as z:
            members = z.infolist()
            if len(members) != 1 or members[0].filename != member:
                raise ValueError(f"Unexpected ZIP contents: {path.name}")
            data = z.read(members[0])
        yield path, period, data


def load(iv):
    parts = []
    header_rows = 0
    raw = Path(ROOT).resolve() / "raw"
    for f, period, data in verified_csvs(iv):
        t = pcsv.read_csv(io.BytesIO(data), read_options=pcsv.ReadOptions(autogenerate_column_names=True),
                          convert_options=pcsv.ConvertOptions(column_types={f"f{i}": pa.string() for i in range(12)}))
        if t.column_names != [f"f{i}" for i in range(12)]:
            raise ValueError(f"Unexpected CSV columns: {f.name}")
        first = t["f0"][0].as_py() if len(t) else None
        if first and first.strip().lower().replace(" ", "_") == "open_time":
            header_rows += 1
            t = t.slice(1)
        if not len(t) or not pc.all(pc.fill_null(pc.match_substring_regex(t["f0"], r"^[0-9]+$"), False)).as_py():
            raise ValueError(f"Missing rows or invalid opening timestamp: {f.name}")
        raw_open = pc.cast(t["f0"], pa.int64()).to_numpy()
        ms = (raw_open // 1000) if period >= "2025-01" else raw_open
        days = ms.astype("datetime64[ms]").astype("datetime64[D]" if len(period) == 10 else "datetime64[M]")
        if np.any(days != np.datetime64(period)) or np.any((raw_open > 10**14) != (period >= "2025-01")):
            raise ValueError(f"Opening timestamp outside manifest period: {f.name}")
        t = t.append_column("source_file", pa.array([f.relative_to(raw).as_posix()] * len(t)))
        parts.append(t)
    t = pa.concat_tables(parts)
    raw_open = pc.cast(t["f0"], pa.int64()); raw_close = pc.cast(t["f6"], pa.int64())
    ro, rc = raw_open.to_numpy(), raw_close.to_numpy()
    us = ro > 10**14                       # Binance switched spot files to microseconds from 2025-01
    open_ms = np.where(us, ro // 1000, ro); close_ms = np.where(rc > 10**14, rc // 1000, rc)
    cols = {"open_time_ms": pa.array(open_ms), "close_time_ms": pa.array(close_ms),
            "raw_open_time": raw_open, "raw_close_time": raw_close,
            "time_unit": pa.array(np.where(us, "us", "ms"))}
    for name, i in DEC_COLS.items():
        cols[name] = pc.cast(t[f"f{i}"], DEC)  # errors if >8 decimals: no silent rounding
    cols["trades"] = pc.cast(t["f8"], pa.int64())
    cols["source_file"] = t["source_file"]
    out = pa.table(cols)
    idx = pc.sort_indices(out, [("open_time_ms", "ascending"), ("raw_open_time", "ascending")])
    info = {"source_files": len(parts), "header_rows_skipped": header_rows,
            "rows_ms_unit": int((~us).sum()), "rows_us_unit": int(us.sum()),
            "us_open_with_submillisecond_part": int(((ro % 1000) != 0)[us].sum())}
    return out.take(idx), info


def checks(t, step):
    if any(t[n].null_count for n in t.column_names):
        raise ValueError("Null value in source candle data")
    o = t["open_time_ms"].to_numpy(); c = t["close_time_ms"].to_numpy()
    if np.any(o[1:] < o[:-1]):
        raise ValueError("Source candles must be sorted by opening time")
    # duplicates
    vals, counts = np.unique(o, return_counts=True)
    dup_keys = vals[counts > 1]
    exact_dup_rows, conflicting = 0, []
    keep = np.ones(len(t), bool)
    if len(dup_keys):
        cmp_cols = [n for n in t.column_names if n != "source_file"]
        for k in dup_keys:
            rows = np.nonzero(o == k)[0]
            sub = t.take(rows).select(cmp_cols).to_pylist()
            first = sub[0]
            if all(r == first for r in sub):
                exact_dup_rows += len(rows) - 1; keep[rows[1:]] = False
            else:
                conflicting.append({"open_time": iso(k), "rows": len(rows)})
    t = t.filter(pa.array(keep)); o = t["open_time_ms"].to_numpy(); c = t["close_time_ms"].to_numpy()

    misaligned = (o % step) != 0
    ro = t["raw_open_time"].to_numpy(); rc = t["raw_close_time"].to_numpy()
    us = ro > 10**14
    irregular_dur = ((rc > 10**14) != us) | ((rc - ro) != np.where(us, step * 1000 - 1, step - 1))
    misaligned |= us & ((ro % 1000) != 0)
    D = lambda n: t[n]
    hi_bad = pc.or_(pc.less(D("high"), D("open")), pc.less(D("high"), D("close")))
    lo_bad = pc.or_(pc.greater(D("low"), D("open")), pc.greater(D("low"), D("close")))
    zero = pa.scalar(0, DEC)
    nonpos = pc.or_(pc.or_(pc.less_equal(D("open"), zero), pc.less_equal(D("high"), zero)),
                    pc.or_(pc.less_equal(D("low"), zero), pc.less_equal(D("close"), zero)))
    negvol = pc.or_(pc.or_(pc.less(D("volume"), zero), pc.less(D("quote_volume"), zero)),
                    pc.or_(pc.less(D("taker_buy_base_volume"), zero), pc.less(D("taker_buy_quote_volume"), zero)))
    taker_bad = pc.or_(pc.greater(D("taker_buy_base_volume"), D("volume")),
                       pc.greater(D("taker_buy_quote_volume"), D("quote_volume")))
    neg_trades = pc.less(D("trades"), 0)
    invalid = np.asarray(pc.or_(pc.or_(pc.or_(hi_bad, lo_bad), pc.or_(nonpos, negvol)), pc.or_(taker_bad, neg_trades)))
    zero_vol = np.asarray(pc.equal(D("volume"), zero))
    null_cells = sum(t[n].null_count for n in t.column_names)

    d = np.diff(o); gi = np.nonzero((d > 0) & (d != step))[0]
    gaps = [{"after_open_time": iso(o[i]), "next_open_time": iso(o[i+1]), "gap_ms": int(d[i]),
             "missing_slots": max(0, round(float(d[i]) / step - 1, 4)),
             "kind": "missing" if (d[i] % step == 0 and not misaligned[i] and not misaligned[i+1]) else "irregular"}
            for i in gi]
    a = o[~misaligned]
    expected = int((a[-1] - a[0]) // step + 1) if len(a) else 0
    missing_aligned = expected - len(np.unique(a))
    invalid_rows = [{"open_time": iso(o[i]), "open": str(t["open"][i]), "high": str(t["high"][i]),
                     "low": str(t["low"][i]), "close": str(t["close"][i]), "volume": str(t["volume"][i])}
                    for i in np.nonzero(invalid)[0][:50]]
    rep = {"rows": len(t), "first_open_time": iso(o[0]) if len(o) else None,
           "last_open_time": iso(o[-1]) if len(o) else None,
           "exact_duplicate_rows_removed": exact_dup_rows, "conflicting_duplicate_keys": conflicting,
           "misaligned_rows": int(misaligned.sum()), "irregular_duration_rows": int(irregular_dur.sum()),
           "invalid_ohlcv_rows": int(invalid.sum()), "invalid_ohlcv_examples": invalid_rows,
           "irregular_duration_examples": [{"open_time": iso(o[i]), "close_time": iso(c[i]), "raw_open_time": int(t["raw_open_time"][i].as_py()),
                "raw_close_time": int(t["raw_close_time"][i].as_py()), "duration_ms": int(c[i] - o[i] + 1), "source_file": t["source_file"][i].as_py()}
                for i in np.nonzero(irregular_dur)[0][:60]],
           "zero_volume_rows": int(zero_vol.sum()), "null_cells": int(null_cells),
           "expected_aligned_slots": expected, "missing_aligned_slots": int(missing_aligned),
           "coverage_pct_aligned": round(100 * (expected - missing_aligned) / expected, 5) if expected else None,
           "gap_events": len(gaps), "gaps": gaps}
    flags = {"is_misaligned": misaligned, "is_irregular_duration": irregular_dur,
             "is_invalid_ohlcv": invalid, "is_zero_volume": zero_vol}
    return t, flags, rep


def to_float_table(t, flags=None, drop=()):
    cols = {}
    for n in t.column_names:
        if n in drop: continue
        col = t[n]
        if n in ("open_time_ms", "close_time_ms"):
            cols[n.replace("_ms", "")] = pc.cast(col, pa.timestamp("ms", tz="UTC")); continue
        cols[n] = pc.cast(col, pa.float64()) if pa.types.is_decimal(col.type) else col
    for k, v in (flags or {}).items(): cols[k] = pa.array(v)
    return pa.table(cols)


def write(table, path, meta):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    table = table.replace_schema_metadata({b"provenance": json.dumps(meta).encode()})
    pq.write_table(table, path, compression="zstd", compression_level=9)
    return {"path": os.path.relpath(path, ROOT), "rows": table.num_rows,
            "bytes": os.path.getsize(path), "sha256": sha256(path)}


def aggregate(m1, tf):
    o = m1["open_time_ms"].to_numpy()
    if m1["open_time_ms"].null_count or np.any(o[1:] < o[:-1]):
        raise ValueError("Minute candles must have non-null openings sorted by time")
    if tf == "1M":
        months = o.astype("datetime64[ms]").astype("datetime64[M]")
        b = months.astype("datetime64[ms]").astype(np.int64)
        e = (months + np.timedelta64(1, "M")).astype("datetime64[ms]").astype(np.int64)
    else:
        size, anc = DERIVED[tf], ANCHOR.get(tf, 0)
        b = (o - anc) // size * size + anc; e = b + size
    mis = ((o % MIN) != 0) | pc.fill_null(m1["is_misaligned"], True).to_numpy(zero_copy_only=False)
    t = m1.select(["open", "high", "low", "close", "volume", "quote_volume", "trades",
                   "taker_buy_base_volume", "taker_buy_quote_volume"])
    t = t.append_column("bucket", pa.array(b)).append_column("bucket_end", pa.array(e))
    bad = mis.copy()
    for flag in ("is_irregular_duration", "is_invalid_ohlcv"):
        bad |= pc.fill_null(m1[flag], True).to_numpy(zero_copy_only=False)
    for col in t.columns:
        if col.null_count:
            bad |= pc.is_null(col).to_numpy(zero_copy_only=False)
    # Duplicate/conflicting opens cannot substitute for missing grid minutes.
    bad[1:] |= o[1:] == o[:-1]
    t = t.append_column("mis", pa.array(mis.astype(np.int64))).append_column("one", pa.array(np.ones(len(o), np.int64)))
    t = t.append_column("bad", pa.array(bad.astype(np.int64)))
    t = t.append_column("idx", pa.array(np.arange(len(o), dtype=np.int64)))  # rows are sorted by time
    g = t.group_by("bucket", use_threads=False).aggregate([
        ("idx", "min"), ("high", "max"), ("low", "min"), ("idx", "max"),
        ("volume", "sum"), ("quote_volume", "sum"), ("trades", "sum"),
        ("taker_buy_base_volume", "sum"), ("taker_buy_quote_volume", "sum"),
        ("one", "sum"), ("mis", "sum"), ("bad", "sum"), ("bucket_end", "max")])
    g = g.sort_by("bucket")
    bk, be = g["bucket"].to_numpy(), g["bucket_end_max"].to_numpy()
    expected = (be - bk) // MIN; n = g["one_sum"].to_numpy()
    out = pa.table({
        "open_time_ms": g["bucket"], "close_time_ms": pa.array(be - 1),
        "open": m1["open"].take(g["idx_min"]), "high": g["high_max"], "low": g["low_min"],
        "close": m1["close"].take(g["idx_max"]),
        "volume": g["volume_sum"], "quote_volume": g["quote_volume_sum"], "trades": g["trades_sum"],
        "taker_buy_base_volume": g["taker_buy_base_volume_sum"],
        "taker_buy_quote_volume": g["taker_buy_quote_volume_sum"],
        "n_1m_candles": g["one_sum"], "expected_1m_candles": pa.array(expected),
        "is_complete": pa.array((n == expected) & (g["bad_sum"].to_numpy() == 0)), "has_misaligned_1m_source": pa.array(g["mis_sum"].to_numpy() > 0)})
    return out


def compare_1h(agg, off):
    F = ["open", "high", "low", "close", "volume", "quote_volume", "trades",
         "taker_buy_base_volume", "taker_buy_quote_volume"]
    a = agg.select(["open_time_ms", "is_complete", "n_1m_candles"] + F)
    b = off.select(["open_time_ms"] + F).rename_columns(["open_time_ms"] + [f + "_off" for f in F])
    j = a.join(b, "open_time_ms", join_type="full outer").sort_by("open_time_ms")
    in_a = pc.is_valid(j["open"]).to_numpy(zero_copy_only=False)
    in_b = pc.is_valid(j["open_off"]).to_numpy(zero_copy_only=False)
    both = in_a & in_b
    times = j["open_time_ms"].to_numpy()
    res = {"official_rows": int(in_b.sum()), "aggregated_rows": int(in_a.sum()), "matched_keys": int(both.sum()),
           "only_in_official": [iso(x) for x in times[in_b & ~in_a]],
           "only_in_aggregated": [iso(x) for x in times[in_a & ~in_b]], "field_mismatches": {}}
    jb = j.filter(pa.array(both)); comp = jb["is_complete"].to_numpy(zero_copy_only=False)
    any_mis = np.zeros(len(jb), bool)
    for f in F:
        neq = np.asarray(pc.not_equal(jb[f], jb[f + "_off"]))   # exact decimal comparison
        any_mis |= neq
        res["field_mismatches"][f] = {"total": int(neq.sum()), "in_complete_hours": int((neq & comp).sum()),
                                      "in_incomplete_hours": int((neq & ~comp).sum())}
    res["hours_exact_match_all_fields"] = int((~any_mis).sum())
    res["hours_with_any_mismatch"] = int(any_mis.sum())
    res["complete_hours_with_mismatch"] = int((any_mis & comp).sum())
    ex = []
    for i in np.nonzero(any_mis)[0][:40]:
        r = {"open_time": iso(jb["open_time_ms"][i].as_py()), "complete": bool(comp[i]),
             "n_1m": jb["n_1m_candles"][i].as_py()}
        for f in F:
            x, y = jb[f][i].as_py(), jb[f + "_off"][i].as_py()
            if x != y: r[f] = {"from_1m": str(x), "official": str(y)}
        ex.append(r)
    res["mismatch_examples"] = ex
    yrs = jb["open_time_ms"].to_numpy().astype("datetime64[ms]").astype("datetime64[Y]").astype(str)
    res["mismatch_hours_by_year"] = {y: int(((yrs == y) & any_mis).sum()) for y in sorted(set(yrs))}
    sel = jb.filter(pa.array(any_mis))
    cols = {"open_time": pc.cast(sel["open_time_ms"], pa.timestamp("ms", tz="UTC")),
            "is_complete": sel["is_complete"], "n_1m_candles": sel["n_1m_candles"]}
    for f in F: cols[f + "_from_1m"] = pc.cast(sel[f], pa.string()); cols[f + "_official"] = pc.cast(sel[f + "_off"], pa.string())
    os.makedirs(f"{ROOT}/reports/compare_1h", exist_ok=True)
    pcsv.write_csv(pa.table(cols), f"{ROOT}/reports/compare_1h/{SYM}_1h_mismatches.csv")
    return res


def main():
    report = {"symbol": SYM, "datasets": {}, "outputs": []}
    tabs = {}
    for iv in ("1m", "1h"):
        t, info = load(iv)
        t, flags, rep = checks(t, STEP[iv])
        rep.update(info); report["datasets"][iv] = rep
        tabs[iv] = t
        for flag, values in flags.items():
            tabs[iv] = tabs[iv].append_column(flag, pa.array(values))
        ft = to_float_table(t, flags)
        report["outputs"].append(write(ft, f"{ROOT}/parquet/official/{iv}/{SYM}.parquet",
                                       {"symbol": SYM, "interval": iv, "source": "data.binance.vision spot klines",
                                        "note": "timestamps normalized to ms UTC; raw_* columns keep original values; no gap filling"}))
    for tf in DERIVED:
        agg = aggregate(tabs["1m"], tf)
        if tf == "1h":
            report["compare_1h_from_1m_vs_official"] = compare_1h(agg, tabs["1h"])
        n_inc = int((~agg["is_complete"].to_numpy(zero_copy_only=False)).sum())
        report.setdefault("derived", {})[tf] = {"rows": agg.num_rows, "incomplete_buckets": n_inc,
            "buckets_with_misaligned_1m": int(agg["has_misaligned_1m_source"].to_numpy(zero_copy_only=False).sum())}
        report["outputs"].append(write(to_float_table(agg), f"{ROOT}/parquet/derived_from_1m/{tf}/{SYM}.parquet",
                                       {"symbol": SYM, "interval": tf, "built_from": "official 1m",
                                        "note": "only existing 1m candles aggregated; partial buckets kept and flagged is_complete=false"}))
    os.makedirs(f"{ROOT}/reports/json", exist_ok=True)
    with open(f"{ROOT}/reports/json/{SYM}.json", "w") as f: json.dump(report, f, indent=1)
    print(SYM, "done")

if __name__ == "__main__":
    configure(sys.argv[1], sys.argv[2])
    main()
