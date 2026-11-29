import json, glob, os, sys, csv, hashlib
ROOT = sys.argv[1]
SYMS = "BTCUSDT ETHUSDT BNBUSDT SOLUSDT XRPUSDT DOGEUSDT ADAUSDT TRXUSDT LINKUSDT LTCUSDT".split()
man = list(csv.DictReader(open(f"{ROOT}/manifest/download_manifest.csv")))
feb = json.load(open(f"{ROOT}/reports/feb2018_anomaly.json"))
mb = lambda b: f"{int(b)/1e6:,.1f} MB"
os.makedirs(f"{ROOT}/reports/coins", exist_ok=True)
summary = []

for s in SYMS:
    r = json.load(open(f"{ROOT}/reports/json/{s}.json"))
    L = [f"# {s} data quality report", "",
         "Source: data.binance.vision spot klines (monthly files to 2026-10, daily files 2026-11-01..28).",
         "Nothing was filled, shifted or corrected. Anomalies are flagged in the Parquet files.", ""]
    L += ["## Raw input files", "", "| Interval | Files | Bytes | Checksum mismatches |", "|---|---|---|---|"]
    for iv in ("1m", "1h"):
        rows = [m for m in man if m["symbol"] == s and m["interval"] == iv]
        L.append(f"| {iv} | {len(rows)} | {mb(sum(int(m['bytes']) for m in rows))} | {sum(m['checksum_match'] != 'True' for m in rows)} |")
    L += ["", "Per-file SHA-256 (local and official) is in `manifest/download_manifest.csv`.", ""]
    L += ["## Coverage and checks (official data)", "",
          "| Check | 1m | 1h |", "|---|---|---|"]
    d1, dh = r["datasets"]["1m"], r["datasets"]["1h"]
    for k, label in [("rows", "Candles"), ("first_open_time", "First open"), ("last_open_time", "Last open"),
                     ("expected_aligned_slots", "Expected grid slots"), ("missing_aligned_slots", "Empty grid slots"),
                     ("coverage_pct_aligned", "Coverage % (on-grid)"), ("gap_events", "Gap events"),
                     ("exact_duplicate_rows_removed", "Exact duplicates removed"),
                     ("conflicting_duplicate_keys", "Conflicting duplicates"),
                     ("misaligned_rows", "Off-grid timestamps"), ("irregular_duration_rows", "Irregular duration"),
                     ("invalid_ohlcv_rows", "Invalid OHLCV"), ("zero_volume_rows", "Zero-volume candles (info)"),
                     ("null_cells", "Null cells"), ("rows_ms_unit", "Rows in milliseconds"),
                     ("rows_us_unit", "Rows in microseconds (2025+)"),
                     ("us_open_with_submillisecond_part", "Microsecond opens losing precision"),
                     ("header_rows_skipped", "Header rows skipped")]:
        a, b = d1[k], dh[k]
        if isinstance(a, list): a, b = len(a), len(b)
        L.append(f"| {label} | {a:,} | {b:,} |" if isinstance(a, (int, float)) and not isinstance(a, bool) else f"| {label} | {a} | {b} |")
    for iv, d in (("1h", dh), ("1m", d1)):
        L += ["", f"### Gaps in official {iv} (every gap)", "", "| After | Next | Missing slots | Kind |", "|---|---|---|---|"]
        for g in d["gaps"]:
            L.append(f"| {g['after_open_time']} | {g['next_open_time']} | {g['missing_slots']} | {g['kind']} |")
    L += ["", "### Irregular-duration candles (1h)", "", "| Open | Close | Duration ms | File |", "|---|---|---|---|"]
    for x in dh["irregular_duration_examples"]:
        L.append(f"| {x['open_time']} | {x['close_time']} | {x['duration_ms']:,} | {x['source_file']} |")
    c = r["compare_1h_from_1m_vs_official"]
    L += ["", "## 1h rebuilt from 1m vs official 1h", "",
          f"- Official 1h candles: {c['official_rows']:,}; rebuilt: {c['aggregated_rows']:,}; same timestamp: {c['matched_keys']:,}",
          f"- Only in official: {len(c['only_in_official'])}; only in rebuilt: {len(c['only_in_aggregated'])} (off-grid Feb 2018 candles cannot share a timestamp)",
          f"- **Exact match on all 9 fields: {c['hours_exact_match_all_fields']:,} hours**; any difference: {c['hours_with_any_mismatch']:,} (of which in complete hours: {c['complete_hours_with_mismatch']:,})",
          "- Compared exactly as decimals (8 dp), no tolerance.", "",
          "| Field | Differences (complete hours) | Differences (incomplete hours) |", "|---|---|---|"]
    for f, v in c["field_mismatches"].items():
        L.append(f"| {f} | {v['in_complete_hours']:,} | {v['in_incomplete_hours']:,} |")
    L += ["", "Hours with a difference, by year: " + ", ".join(f"{y}: {n}" for y, n in c["mismatch_hours_by_year"].items() if n),
          f"", f"Full list: `reports/compare_1h/{s}_1h_mismatches.csv`."]
    if s in feb:
        L += ["", "## February 2018 timestamp anomaly", "", "See `reports/SUMMARY.md` and `reports/feb2018_anomaly.json`."]
    L += ["", "## Derived datasets (built from official 1m)", "", "| Timeframe | Candles | Incomplete buckets | Buckets with off-grid 1m |", "|---|---|---|---|"]
    for tf, v in r["derived"].items():
        L.append(f"| {tf} | {v['rows']:,} | {v['incomplete_buckets']:,} | {v['buckets_with_misaligned_1m']:,} |")
    L += ["", "## Output files", "", "| File | Rows | Size | SHA-256 |", "|---|---|---|---|"]
    for o in r["outputs"]:
        L.append(f"| {o['path']} | {o['rows']:,} | {mb(o['bytes'])} | `{o['sha256']}` |")
    open(f"{ROOT}/reports/coins/{s}.md", "w").write("\n".join(L) + "\n")
    summary.append((s, d1, dh, c, r))

S = ["# Binance spot data: summary report", "",
     "10 coins, 1m and 1h, from listing to 2026-11-28 23:59 UTC. Raw files verified against official SHA-256 checksums.", "",
     "## Per coin", "", "| Coin | 1m candles | 1m empty slots | 1h candles | 1h empty slots | Off-grid 1h | Invalid OHLCV | Duplicates | 1h exact-match % |",
     "|---|---|---|---|---|---|---|---|---|"]
for s, d1, dh, c, r in summary:
    pct = 100 * c["hours_exact_match_all_fields"] / c["matched_keys"]
    S.append(f"| {s} | {d1['rows']:,} | {d1['missing_aligned_slots']:,} | {dh['rows']:,} | {dh['missing_aligned_slots']:,} | {dh['misaligned_rows']} | "
             f"{d1['invalid_ohlcv_rows'] + dh['invalid_ohlcv_rows']} | {d1['exact_duplicate_rows_removed'] + dh['exact_duplicate_rows_removed']} | {pct:.2f}% |")
S += ["", "## February 2018 anomaly (BTC, ETH, BNB, LTC)", "",
      "| Coin | Last normal candle closes | Trading resumes (1h) | 1h offset | 1h back on grid | 1m back on grid |", "|---|---|---|---|---|---|"]
for s in ["BTCUSDT", "ETHUSDT", "BNBUSDT", "LTCUSDT"]:
    h, m = feb[s]["1h"], feb[s]["1m"]
    pre = [x for x in h["irregular_duration_candles"] if x["open"].startswith("2018-02-08")][0]
    S.append(f"| {s} | {pre['close']} | {h['first_misaligned_open']} | +{h['offset_from_grid_ms']/1000:.3f} s | {h['first_realigned_open']} | {m['first_realigned_open']} |")
S += ["", "**The 172 anomalous hourly candles = 43 off-grid 1h candles x 4 coins (BTC, ETH, BNB, LTC).**",
      "Each coin has 43 hourly candles opening at HH:28:1x.xxx from 2018-02-09 09:28 to 2018-02-11 03:28 UTC,",
      "all in the official `<SYM>-1h-2018-02.zip`. They are kept as published and flagged `is_misaligned`.", "",
      "Related: Dec 4-18 2017, 20,401 one-minute candles per coin (BTC, ETH, BNB) open about 20.8 s off the minute grid.", "",
      "Every irregular candle (timestamps only): `reports/feb2018_anomaly_timestamps.json`.",
      "1m vs 1h discrepancy statistics: `reports/discrepancy_1m_vs_1h.md`.", ""]
open(f"{ROOT}/reports/SUMMARY.md", "w").write("\n".join(S) + "\n")

# SHA-256 of every file except raw zips (already in manifest)
lines = []
for p in sorted(glob.glob(f"{ROOT}/**/*", recursive=True)):
    if os.path.isfile(p) and "/raw/" not in p and not p.endswith("SHA256SUMS"):
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        lines.append(f"{h}  {os.path.relpath(p, ROOT)}")
open(f"{ROOT}/SHA256SUMS", "w").write("\n".join(lines) + "\n")
print("reports written;", len(lines), "files hashed")
