# LINKUSDT data quality report

Source: data.binance.vision spot klines (monthly files to 2026-10, daily files 2026-11-01..28).
Nothing was filled, shifted or corrected. Anomalies are flagged in the Parquet files.

## Raw input files

| Interval | Files | Bytes | Checksum mismatches |
|---|---|---|---|
| 1m | 122 | 151.4 MB | 0 |
| 1h | 122 | 3.3 MB | 0 |

Per-file SHA-256 (local and official) is in `manifest/download_manifest.csv`.

## Coverage and checks (official data)

| Check | 1m | 1h |
|---|---|---|
| Candles | 4,133,870 | 68,907 |
| First open | 2019-01-16T10:00:00.000Z | 2019-01-16T10:00:00.000Z |
| Last open | 2026-11-28T23:59:00.000Z | 2026-11-28T23:00:00.000Z |
| Expected grid slots | 4,137,960 | 68,966 |
| Empty grid slots | 4,090 | 59 |
| Coverage % (on-grid) | 99.90116 | 99.91445 |
| Gap events | 22 | 20 |
| Exact duplicates removed | 0 | 0 |
| Conflicting duplicates | 0 | 0 |
| Off-grid timestamps | 0 | 0 |
| Irregular duration | 9 | 9 |
| Invalid OHLCV | 0 | 0 |
| Zero-volume candles (info) | 130,323 | 5 |
| Null cells | 0 | 0 |
| Rows in milliseconds | 3,130,190 | 52,179 |
| Rows in microseconds (2025+) | 1,003,680 | 16,728 |
| Microsecond opens losing precision | 0 | 0 |
| Header rows skipped | 0 | 0 |

### Gaps in official 1h (every gap)

| After | Next | Missing slots | Kind |
|---|---|---|---|
| 2019-03-12T01:00:00.000Z | 2019-03-12T08:00:00.000Z | 6.0 | missing |
| 2019-05-15T02:00:00.000Z | 2019-05-15T13:00:00.000Z | 10.0 | missing |
| 2019-08-15T01:00:00.000Z | 2019-08-15T10:00:00.000Z | 8.0 | missing |
| 2019-11-13T01:00:00.000Z | 2019-11-13T04:00:00.000Z | 2.0 | missing |
| 2019-11-25T01:00:00.000Z | 2019-11-25T04:00:00.000Z | 2.0 | missing |
| 2020-02-09T01:00:00.000Z | 2020-02-09T03:00:00.000Z | 1.0 | missing |
| 2020-02-19T11:00:00.000Z | 2020-02-19T17:00:00.000Z | 5.0 | missing |
| 2020-03-04T09:00:00.000Z | 2020-03-04T11:00:00.000Z | 1.0 | missing |
| 2020-04-25T01:00:00.000Z | 2020-04-25T04:00:00.000Z | 2.0 | missing |
| 2020-06-28T01:00:00.000Z | 2020-06-28T05:00:00.000Z | 3.0 | missing |
| 2020-11-30T05:00:00.000Z | 2020-11-30T07:00:00.000Z | 1.0 | missing |
| 2020-12-21T14:00:00.000Z | 2020-12-21T18:00:00.000Z | 3.0 | missing |
| 2020-12-25T01:00:00.000Z | 2020-12-25T03:00:00.000Z | 1.0 | missing |
| 2021-02-11T03:00:00.000Z | 2021-02-11T05:00:00.000Z | 1.0 | missing |
| 2021-03-06T01:00:00.000Z | 2021-03-06T03:00:00.000Z | 1.0 | missing |
| 2021-04-20T01:00:00.000Z | 2021-04-20T04:00:00.000Z | 2.0 | missing |
| 2021-04-25T04:00:00.000Z | 2021-04-25T08:00:00.000Z | 3.0 | missing |
| 2021-08-13T01:00:00.000Z | 2021-08-13T06:00:00.000Z | 4.0 | missing |
| 2021-09-29T06:00:00.000Z | 2021-09-29T09:00:00.000Z | 2.0 | missing |
| 2023-03-24T12:00:00.000Z | 2023-03-24T14:00:00.000Z | 1.0 | missing |

### Gaps in official 1m (every gap)

| After | Next | Missing slots | Kind |
|---|---|---|---|
| 2019-03-12T01:59:00.000Z | 2019-03-12T08:00:00.000Z | 360.0 | missing |
| 2019-05-15T02:59:00.000Z | 2019-05-15T13:00:00.000Z | 600.0 | missing |
| 2019-06-07T21:13:00.000Z | 2019-06-07T22:15:00.000Z | 61.0 | missing |
| 2019-08-15T01:59:00.000Z | 2019-08-15T10:00:00.000Z | 480.0 | missing |
| 2019-11-13T01:59:00.000Z | 2019-11-13T04:20:00.000Z | 140.0 | missing |
| 2019-11-13T05:29:00.000Z | 2019-11-13T05:33:00.000Z | 3.0 | missing |
| 2019-11-25T01:59:00.000Z | 2019-11-25T04:00:00.000Z | 120.0 | missing |
| 2020-02-09T01:59:00.000Z | 2020-02-09T03:00:00.000Z | 60.0 | missing |
| 2020-02-19T11:35:00.000Z | 2020-02-19T17:30:00.000Z | 354.0 | missing |
| 2020-03-04T09:21:00.000Z | 2020-03-04T11:30:00.000Z | 128.0 | missing |
| 2020-04-25T01:59:00.000Z | 2020-04-25T04:30:00.000Z | 150.0 | missing |
| 2020-06-28T01:59:00.000Z | 2020-06-28T05:30:00.000Z | 210.0 | missing |
| 2020-11-30T05:59:00.000Z | 2020-11-30T07:00:00.000Z | 60.0 | missing |
| 2020-12-21T14:08:00.000Z | 2020-12-21T18:00:00.000Z | 231.0 | missing |
| 2020-12-25T01:59:00.000Z | 2020-12-25T03:00:00.000Z | 60.0 | missing |
| 2021-02-11T03:40:00.000Z | 2021-02-11T05:00:00.000Z | 79.0 | missing |
| 2021-03-06T01:59:00.000Z | 2021-03-06T03:30:00.000Z | 90.0 | missing |
| 2021-04-20T01:59:00.000Z | 2021-04-20T04:30:00.000Z | 150.0 | missing |
| 2021-04-25T04:00:00.000Z | 2021-04-25T08:45:00.000Z | 284.0 | missing |
| 2021-08-13T01:59:00.000Z | 2021-08-13T06:30:00.000Z | 270.0 | missing |
| 2021-09-29T06:59:00.000Z | 2021-09-29T09:00:00.000Z | 120.0 | missing |
| 2023-03-24T12:39:00.000Z | 2023-03-24T14:00:00.000Z | 80.0 | missing |

### Irregular-duration candles (1h)

| Open | Close | Duration ms | File |
|---|---|---|---|
| 2019-06-07T21:00:00.000Z | 2019-06-07T21:13:18.844Z | 798,845 | monthly/1h/LINKUSDT/LINKUSDT-1h-2019-06.zip |
| 2020-02-19T11:00:00.000Z | 2020-02-19T11:35:36.218Z | 2,136,219 | monthly/1h/LINKUSDT/LINKUSDT-1h-2020-02.zip |
| 2020-03-04T09:00:00.000Z | 2020-03-04T09:21:48.826Z | 1,308,827 | monthly/1h/LINKUSDT/LINKUSDT-1h-2020-03.zip |
| 2020-12-21T14:00:00.000Z | 2020-12-21T13:47:22.125Z | -757,874 | monthly/1h/LINKUSDT/LINKUSDT-1h-2020-12.zip |
| 2021-02-11T03:00:00.000Z | 2021-02-11T03:40:56.650Z | 2,456,651 | monthly/1h/LINKUSDT/LINKUSDT-1h-2021-02.zip |
| 2021-04-25T04:00:00.000Z | 2021-04-25T04:01:00.132Z | 60,133 | monthly/1h/LINKUSDT/LINKUSDT-1h-2021-04.zip |
| 2021-08-13T01:00:00.000Z | 2021-08-13T01:59:59.000Z | 3,599,001 | monthly/1h/LINKUSDT/LINKUSDT-1h-2021-08.zip |
| 2021-12-24T04:00:00.000Z | 2021-12-24T04:59:57.827Z | 3,597,828 | monthly/1h/LINKUSDT/LINKUSDT-1h-2021-12.zip |
| 2023-03-24T12:00:00.000Z | 2023-03-24T12:39:44.685Z | 2,384,686 | monthly/1h/LINKUSDT/LINKUSDT-1h-2023-03.zip |

## 1h rebuilt from 1m vs official 1h

- Official 1h candles: 68,907; rebuilt: 68,907; same timestamp: 68,907
- Only in official: 0; only in rebuilt: 0 (off-grid Feb 2018 candles cannot share a timestamp)
- **Exact match on all 9 fields: 67,466 hours**; any difference: 1,441 (of which in complete hours: 1,440)
- Compared exactly as decimals (8 dp), no tolerance.

| Field | Differences (complete hours) | Differences (incomplete hours) |
|---|---|---|
| open | 1,353 | 1 |
| high | 115 | 0 |
| low | 137 | 1 |
| close | 0 | 0 |
| volume | 87 | 0 |
| quote_volume | 87 | 0 |
| trades | 87 | 0 |
| taker_buy_base_volume | 87 | 0 |
| taker_buy_quote_volume | 87 | 0 |

Hours with a difference, by year: 2019: 1301, 2020: 46, 2021: 82, 2022: 4, 2023: 3, 2026: 5

Full list: `reports/compare_1h/LINKUSDT_1h_mismatches.csv`.

## Derived datasets (built from official 1m)

| Timeframe | Candles | Incomplete buckets | Buckets with off-grid 1m |
|---|---|---|---|
| 5m | 826,778 | 7 | 0 |
| 15m | 275,595 | 9 | 0 |
| 30m | 137,802 | 11 | 0 |
| 1h | 68,907 | 18 | 0 |
| 2h | 34,461 | 25 | 0 |
| 4h | 17,237 | 34 | 0 |
| 6h | 11,494 | 28 | 0 |
| 8h | 8,621 | 28 | 0 |
| 12h | 5,748 | 24 | 0 |
| 1d | 2,874 | 22 | 0 |
| 3d | 959 | 23 | 0 |
| 1w | 411 | 21 | 0 |
| 1M | 95 | 19 | 0 |

## Output files

| File | Rows | Size | SHA-256 |
|---|---|---|---|
| parquet/official/1m/LINKUSDT.parquet | 4,133,870 | 163.4 MB | `b3e342b21d30d62543220e48a334e5f575b4a9a75f52a24b591f2090cd327ea7` |
| parquet/official/1h/LINKUSDT.parquet | 68,907 | 4.6 MB | `16523f05f766a755e9eb7c70461ac149e7f3a7cfb7755d40ef1048e3ad69f625` |
| parquet/derived_from_1m/5m/LINKUSDT.parquet | 826,778 | 31.8 MB | `b1df28880f5b03d86fef6da204eef7b09366ff88eccc00ea28e1f2d1710e065c` |
| parquet/derived_from_1m/15m/LINKUSDT.parquet | 275,595 | 12.3 MB | `66a4dc0b8350c6722307e34a4ec214697349719856bb3de0f64a33565296a87a` |
| parquet/derived_from_1m/30m/LINKUSDT.parquet | 137,802 | 7.2 MB | `75e45f3e2c6fb6d062bbf0f58b575b1f5a0e93f3d1158c6556f67654f9028290` |
| parquet/derived_from_1m/1h/LINKUSDT.parquet | 68,907 | 3.8 MB | `ff6c2cecaf28f195810228cca88e0f8f6529c84f14411fcf90887cd167b5c5af` |
| parquet/derived_from_1m/2h/LINKUSDT.parquet | 34,461 | 2.0 MB | `420e2984f0e62b6dbf6498d13af48b06390f57c0598f54f6b7c0b1059caf9b70` |
| parquet/derived_from_1m/4h/LINKUSDT.parquet | 17,237 | 1.0 MB | `968b7a2a38bb76e384a6dab679626c7566ca576c3de0296d95fac40cdf18f52a` |
| parquet/derived_from_1m/6h/LINKUSDT.parquet | 11,494 | 0.7 MB | `f5035b3256ae07be047e586ab658a088855b6ffa4f1e028659be89bd481b4579` |
| parquet/derived_from_1m/8h/LINKUSDT.parquet | 8,621 | 0.5 MB | `66dbd2399f35a10a8164e0e0155b4c37c16cb1528a688a70851fc27c97a3549b` |
| parquet/derived_from_1m/12h/LINKUSDT.parquet | 5,748 | 0.4 MB | `73cae6c883ea6be22240910fd1b5b6c76b63e8cf7e09576f1c254f6b2f969ead` |
| parquet/derived_from_1m/1d/LINKUSDT.parquet | 2,874 | 0.2 MB | `3767900a7c9a0196c0a97dca3d676fd407e4694f9c47a2a8d1971a405d2c0c47` |
| parquet/derived_from_1m/3d/LINKUSDT.parquet | 959 | 0.1 MB | `9ac3ab2a9a2c03133b5470f88d675df1d425e63fe080f5f5b2a4ce2698752296` |
| parquet/derived_from_1m/1w/LINKUSDT.parquet | 411 | 0.0 MB | `eb6c8a7cf4f548d7feaf330b3614ca35e26e38d25b59e5903a05c54625f6e8da` |
| parquet/derived_from_1m/1M/LINKUSDT.parquet | 95 | 0.0 MB | `1bf1784a6fe55a015a34356666e4812f3314288d01fdf9c0286eddc58c652738` |
