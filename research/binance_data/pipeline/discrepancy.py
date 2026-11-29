"""Quantify differences between 1h rebuilt from official 1m and official 1h.

Usage: python3 -I discrepancy.py <data_root>
Reads reports/json/<SYM>.json (counts) and reports/compare_1h/<SYM>_1h_mismatches.csv
(exact decimal strings). Writes aggregate statistics only (no per-candle prices):
  reports/discrepancy_1m_vs_1h.csv and reports/discrepancy_1m_vs_1h.md
Deviation = rebuilt_from_1m - official. Percent deviation = deviation / official * 100.
"""
import csv, json, sys
from decimal import Decimal
from statistics import median

ROOT = sys.argv[1]
SYMS = "BTCUSDT ETHUSDT BNBUSDT SOLUSDT XRPUSDT DOGEUSDT ADAUSDT TRXUSDT LINKUSDT LTCUSDT".split()
Q = Decimal("1e-8")
FIELDS = ["open", "high", "low", "close", "volume", "quote_volume", "trades"]


def pct(vals, q):
    s = sorted(vals); return s[min(len(s) - 1, int(round(q * (len(s) - 1))))]


def stats(devs, rels):
    if not devs:
        return dict(n=0, mean_abs="", median_abs="", p95_abs="", max_abs="", mean_signed="",
                    mean_abs_pct="", median_abs_pct="", p95_abs_pct="", max_abs_pct="", undefined_pct=0)
    a = [abs(d) for d in devs]; r = [abs(x) for x in rels if x is not None]
    f = lambda x: format(x.normalize() if isinstance(x, Decimal) else x, "f")
    out = dict(n=len(devs), mean_abs=f((sum(a) / len(a)).quantize(Q)), median_abs=f(median(a)), p95_abs=f(pct(a, .95)),
               max_abs=f(max(a)), mean_signed=f((sum(devs) / len(devs)).quantize(Q)), undefined_pct=sum(x is None for x in rels))
    if r:
        out.update(mean_abs_pct=f"{float(sum(r) / len(r)):.6f}", median_abs_pct=f"{float(median(r)):.6f}",
                   p95_abs_pct=f"{float(pct(r, .95)):.6f}", max_abs_pct=f"{float(max(r)):.6f}")
    else:
        out.update(mean_abs_pct="", median_abs_pct="", p95_abs_pct="", max_abs_pct="")
    return out


rows = []
for s in SYMS:
    rep = json.load(open(f"{ROOT}/reports/json/{s}.json"))["compare_1h_from_1m_vs_official"]
    mm = list(csv.DictReader(open(f"{ROOT}/reports/compare_1h/{s}_1h_mismatches.csv")))
    compared = rep["matched_keys"]
    for f in FIELDS:
        for scope in ("complete", "incomplete", "all"):
            devs, rels = [], []
            for m in mm:
                comp = m["is_complete"] == "true"
                if scope != "all" and comp != (scope == "complete"): continue
                x, y = Decimal(m[f + "_from_1m"]), Decimal(m[f + "_official"])
                if x == y: continue
                d = x - y; devs.append(d); rels.append(None if y == 0 else d / y * 100)
            row = dict(symbol=s, field=f, hours=scope, compared_hours=compared,
                       pct_of_compared_hours=f"{100 * len(devs) / compared:.4f}", **stats(devs, rels))
            rows.append(row)

with open(f"{ROOT}/reports/discrepancy_1m_vs_1h.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)

L = ["# 1h rebuilt from 1m vs official 1h: discrepancy statistics", "",
     "Deviation = rebuilt-from-1m minus official, exact 8-decimal comparison. Stats cover only hours where the field differs.",
     "Percent = deviation / official x 100. `complete` = all 60 one-minute candles present.",
     "Neither dataset was changed: official and rebuilt files are kept separately.", ""]
for f in ["open", "high", "low", "close", "volume"]:
    L += [f"## {f} (complete hours)", "",
          "| Coin | Hours differing | % of hours | Median abs dev | Max abs dev | Median abs % | P95 abs % | Max abs % |",
          "|---|---|---|---|---|---|---|---|"]
    for r in rows:
        if r["field"] == f and r["hours"] == "complete":
            L.append(f"| {r['symbol']} | {r['n']:,} | {r['pct_of_compared_hours']} | {r['median_abs']} | {r['max_abs']} | "
                     f"{r['median_abs_pct']} | {r['p95_abs_pct']} | {r['max_abs_pct']} |")
    L.append("")
L += ["Incomplete-hour rows, quote volume, trades, mean and signed-mean values: `discrepancy_1m_vs_1h.csv`.", ""]
open(f"{ROOT}/reports/discrepancy_1m_vs_1h.md", "w").write("\n".join(L))
print("written", len(rows), "rows")
