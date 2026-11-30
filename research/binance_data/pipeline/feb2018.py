import json, runpy, sys, numpy as np
from pathlib import Path

# Load the sibling verifier by its exact path so this works under python -I.
verifier = runpy.run_path(str(Path(__file__).with_name("build.py")))
ROOT = sys.argv[1]
iso = lambda ms: str(np.datetime64(int(ms), "ms")) + "Z"
out = {}
for sym in ["BTCUSDT", "ETHUSDT", "BNBUSDT", "LTCUSDT"]:
    verifier["configure"](ROOT, sym)
    out[sym] = {}
    for iv, step in (("1h", 3600000), ("1m", 60000)):
        rows = []
        filenames = {f"{sym}-{iv}-{month}.zip" for month in ("2018-01", "2018-02", "2018-03")}
        for path, _, data in verifier["verified_csvs"](iv, filenames=filenames):
            for line in data.decode().splitlines():
                c = line.split(","); rows.append((int(c[0]), int(c[6]), c[1], c[4], c[5], path.name))
        rows.sort()
        o = np.array([r[0] for r in rows]); c = np.array([r[1] for r in rows])
        mis = np.nonzero(o % step)[0]
        short = [i for i in range(len(rows)) if c[i] - o[i] != step - 1]
        info = {"misaligned_rows": int(len(mis))}
        if len(mis):
            i0, i1 = mis[0], mis[-1]
            info.update({"first_misaligned_open": iso(o[i0]), "raw_first_misaligned_open": int(o[i0]),
                         "offset_from_grid_ms": int(o[i0] % step), "last_misaligned_open": iso(o[i1]),
                         "first_realigned_open": iso(o[i1 + 1]) if i1 + 1 < len(o) else None,
                         "offset_consistent": bool(len(set((o[mis] % step).tolist())) == 1),
                         "files": sorted({rows[i][5] for i in mis})})
        info["irregular_duration_candles"] = [{"open": iso(o[i]), "close": iso(c[i]), "raw_open": int(o[i]),
                                               "raw_close": int(c[i]), "duration_ms": int(c[i] - o[i] + 1),
                                               "open_px": rows[i][2], "close_px": rows[i][3], "volume": rows[i][4]} for i in short]
        d = np.diff(o); g = np.nonzero(d > step)[0]
        info["gaps_over_1h"] = [{"from": iso(o[i]), "to": iso(o[i + 1]), "hours": round(d[i] / 3.6e6, 3)} for i in g if d[i] >= 3600000]
        out[sym][iv] = info
json.dump(out, open(f"{ROOT}/reports/feb2018_anomaly.json", "w"), indent=1)  # local only: contains prices
# Shareable version: timestamps, offsets and durations only (no prices or volumes).
PRICE_KEYS = {"open_px", "close_px", "volume"}
safe = {s: {iv: {k: ([{a: b for a, b in c.items() if a not in PRICE_KEYS} for c in v] if k == "irregular_duration_candles" else v)
                 for k, v in d.items()} for iv, d in x.items()} for s, x in out.items()}
json.dump(safe, open(f"{ROOT}/reports/feb2018_anomaly_timestamps.json", "w"), indent=1)
print("written feb2018_anomaly.json (local) and feb2018_anomaly_timestamps.json (shareable)")
