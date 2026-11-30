# Binance spot candle data: pipeline and quality reports

Reproducible preparation of Binance spot klines for 10 coins (BTC, ETH, BNB, SOL, XRP, DOGE, ADA, TRX, LINK, LTC vs USDT),
1m and 1h, from each listing date to 2026-11-28 23:59 UTC.

**This folder contains no market data.** Raw Binance ZIP files, Parquet files and per-candle reports are excluded
(see `.gitignore`) and are rebuilt locally with `setup_and_prepare.sh`.

## V2 hardening — candidate, not an accepted dataset

The historical V1 hashes and reports below are retained for provenance. This branch
changes completeness flags and raw input validation, so a new independently
reviewed baseline is required before accepting a rebuild. The setup script now
fails on any mismatch; it does not silently bless new hashes. Build inputs must
match the manifest and local checksum files exactly. The builder parses the
verified bytes and checks that candle opens belong to the declared archive
period. A complete bucket requires each aligned minute exactly once, with
valid source candles. Do not use this
candidate for backtests before synthetic tests and authorized dataset validation
have passed. No new data access is authorized by these code changes.

## What is here

| Path | Contents |
|---|---|
| `setup_and_prepare.sh` | One command: environment, tests, verified download, build, reports, hash check |
| `requirements.txt` | Pinned library versions (needed for byte-identical Parquet output) |
| `pipeline/` | Scripts (see below) |
| `tests/` | Tests on synthetic data |
| `manifest/download_manifest.csv` | All 2,560 source files: URL, size, local SHA-256 and official Binance SHA-256 |
| `OUTPUT_SHA256SUMS` | SHA-256 of all 150 Parquet files and the shareable reports |
| `reports/SUMMARY.md` | Overview, Feb 2018 anomaly, the 172-candle explanation |
| `reports/coins/<SYM>.md` | Per-coin coverage, every gap, checks, derived datasets, output hashes |
| `reports/discrepancy_1m_vs_1h.{md,csv}` | Rebuilt-from-1m vs official 1h: per-field counts, absolute and % deviations |
| `reports/feb2018_anomaly_timestamps.json` | Every irregular candle around Feb 2018 (timestamps only) |

## Run it (on your own machine)

```bash
./setup_and_prepare.sh ~/binance_data          # Python 3.10+, ~5 GB disk, ~3 GB RAM per parallel job
JOBS=1 ./setup_and_prepare.sh ~/binance_data   # lower memory use
```

Steps:

1. Creates `~/binance_data/.venv` and installs the pinned libraries
2. Runs the tests
3. Downloads **exactly the files in the manifest** from data.binance.vision. Each file is kept only if its SHA-256 equals the manifest, and files already verified are skipped.
4. Builds the Parquet datasets
5. Writes the reports
6. Compares the listed outputs with `OUTPUT_SHA256SUMS`. That file records the
   historical V1 baseline. A V2 rebuild needs an independently reviewed baseline.

The script writes only inside the data folder you give it. It is safe to re-run.

## Output layout (in the data folder, not in git)

```
raw/                          original ZIPs + official .CHECKSUM files (never modified)
manifest/download_manifest.csv
parquet/official/{1m,1h}/<SYM>.parquet           Binance data as published
parquet/derived_from_1m/<TF>/<SYM>.parquet       rebuilt from official 1m:
                                                 5m 15m 30m 1h 2h 4h 6h 8h 12h 1d 3d 1w 1M
reports/                      full reports, including per-candle mismatch lists
```

**Official and reconstructed data are kept apart and never replace each other.** For example,
`derived_from_1m/1h` is the reconstruction and `official/1h` is Binance's file. The pipeline never writes one into the other.

## Rules the pipeline follows

- **No gap filling.** Missing candles stay missing. A partial bucket is kept with `is_complete=false`, plus `n_1m_candles` and `expected_1m_candles`.
- **No silent corrections.** Anomalies are flagged per row: `is_misaligned`, `is_irregular_duration`, `is_invalid_ohlcv` and `is_zero_volume`. Derived buckets also carry `has_misaligned_1m_source`.
- **Timestamps.** Binance files use milliseconds up to 2024 and microseconds from 2025-01. Both are normalized to ms UTC (`open_time`, `close_time`), and the original values are kept in `raw_open_time` and `raw_close_time` with a `time_unit` column. A sub-millisecond opening is flagged as misaligned.
- **Exact checks.** Validation and the 1m→1h comparison use exact 8-decimal arithmetic. Parquet stores float64.
- **Exact duplicates** would be dropped and counted, and conflicting duplicates kept and listed. Neither occurs in this snapshot.
- **Bucket anchors match Binance.** Time buckets are UTC. 3d buckets start on days where (days since 1970) mod 3 = 1, weeks start Monday, and months are calendar months. This was checked against official 3d and 1w files.

## Pipeline scripts

| Script | Purpose |
|---|---|
| `fetch_from_manifest.py` | Verified download driven by the manifest |
| `manifest.py` | Re-creates the manifest from a local `raw/` folder (used for the original snapshot) |
| `build.py` | Parquet build, quality checks, aggregation, 1m→1h comparison (one coin per run) |
| `feb2018.py` | Analyses Jan–Mar 2018 straight from the original ZIPs |
| `discrepancy.py` | Aggregate deviation statistics |
| `report.py` | Markdown reports and `SHA256SUMS` |
| `verify_outputs.py` | Hash comparison against `OUTPUT_SHA256SUMS` |

## Updating later

The manifest is a fixed snapshot. Adding newer months, such as the monthly 2026-11 file, means extending the manifest
deliberately. Doing that changes the outputs and their hashes, so treat it as a new snapshot.
