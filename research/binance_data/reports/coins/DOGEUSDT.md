# DOGEUSDT data quality report

Source: data.binance.vision spot klines (monthly files to 2026-10, daily files 2026-11-01..28).
Nothing was filled, shifted or corrected. Anomalies are flagged in the Parquet files.

## Raw input files

| Interval | Files | Bytes | Checksum mismatches |
|---|---|---|---|
| 1m | 116 | 140.7 MB | 0 |
| 1h | 116 | 3.2 MB | 0 |

Per-file SHA-256 (local and official) is in `manifest/download_manifest.csv`.

## Coverage and checks (official data)

| Check | 1m | 1h |
|---|---|---|
| Candles | 3,889,971 | 64,841 |
| First open | 2019-07-05T12:00:00.000Z | 2019-07-05T12:00:00.000Z |
| Last open | 2026-11-28T23:59:00.000Z | 2026-11-28T23:00:00.000Z |
| Expected grid slots | 3,893,040 | 64,884 |
| Empty grid slots | 3,069 | 43 |
| Coverage % (on-grid) | 99.92117 | 99.93373 |
| Gap events | 19 | 18 |
| Exact duplicates removed | 0 | 0 |
| Conflicting duplicates | 0 | 0 |
| Off-grid timestamps | 0 | 0 |
| Irregular duration | 8 | 8 |
| Invalid OHLCV | 0 | 0 |
| Zero-volume candles (info) | 356,540 | 3 |
| Null cells | 0 | 0 |
| Rows in milliseconds | 2,886,291 | 48,113 |
| Rows in microseconds (2025+) | 1,003,680 | 16,728 |
| Microsecond opens losing precision | 0 | 0 |
| Header rows skipped | 0 | 0 |

### Gaps in official 1h (every gap)

| After | Next | Missing slots | Kind |
|---|---|---|---|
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
| 2020-02-19T11:00:00.000Z | 2020-02-19T11:35:37.239Z | 2,137,240 | monthly/1h/DOGEUSDT/DOGEUSDT-1h-2020-02.zip |
| 2020-03-04T09:00:00.000Z | 2020-03-04T09:21:49.356Z | 1,309,357 | monthly/1h/DOGEUSDT/DOGEUSDT-1h-2020-03.zip |
| 2020-12-21T14:00:00.000Z | 2020-12-21T13:47:22.517Z | -757,482 | monthly/1h/DOGEUSDT/DOGEUSDT-1h-2020-12.zip |
| 2021-02-11T03:00:00.000Z | 2021-02-11T03:40:55.487Z | 2,455,488 | monthly/1h/DOGEUSDT/DOGEUSDT-1h-2021-02.zip |
| 2021-04-25T04:00:00.000Z | 2021-04-25T04:00:58.902Z | 58,903 | monthly/1h/DOGEUSDT/DOGEUSDT-1h-2021-04.zip |
| 2021-08-13T01:00:00.000Z | 2021-08-13T01:59:59.000Z | 3,599,001 | monthly/1h/DOGEUSDT/DOGEUSDT-1h-2021-08.zip |
| 2021-12-24T04:00:00.000Z | 2021-12-24T04:59:55.588Z | 3,595,589 | monthly/1h/DOGEUSDT/DOGEUSDT-1h-2021-12.zip |
| 2023-03-24T12:00:00.000Z | 2023-03-24T12:39:42.562Z | 2,382,563 | monthly/1h/DOGEUSDT/DOGEUSDT-1h-2023-03.zip |

## 1h rebuilt from 1m vs official 1h

- Official 1h candles: 64,841; rebuilt: 64,841; same timestamp: 64,841
- Only in official: 0; only in rebuilt: 0 (off-grid Feb 2018 candles cannot share a timestamp)
- **Exact match on all 9 fields: 60,200 hours**; any difference: 4,641 (of which in complete hours: 4,637)
- Compared exactly as decimals (8 dp), no tolerance.

| Field | Differences (complete hours) | Differences (incomplete hours) |
|---|---|---|
| open | 4,504 | 4 |
| high | 445 | 0 |
| low | 463 | 2 |
| close | 1 | 0 |
| volume | 133 | 0 |
| quote_volume | 133 | 0 |
| trades | 133 | 0 |
| taker_buy_base_volume | 131 | 0 |
| taker_buy_quote_volume | 131 | 0 |

Hours with a difference, by year: 2019: 2275, 2020: 2233, 2021: 129, 2022: 4

Full list: `reports/compare_1h/DOGEUSDT_1h_mismatches.csv`.

## Derived datasets (built from official 1m)

| Timeframe | Candles | Incomplete buckets | Buckets with off-grid 1m |
|---|---|---|---|
| 5m | 777,998 | 6 | 0 |
| 15m | 259,335 | 8 | 0 |
| 30m | 129,671 | 9 | 0 |
| 1h | 64,841 | 16 | 0 |
| 2h | 32,427 | 21 | 0 |
| 4h | 16,219 | 29 | 0 |
| 6h | 10,814 | 22 | 0 |
| 8h | 8,111 | 24 | 0 |
| 12h | 5,407 | 19 | 0 |
| 1d | 2,704 | 19 | 0 |
| 3d | 902 | 20 | 0 |
| 1w | 387 | 18 | 0 |
| 1M | 89 | 16 | 0 |

## Output files

| File | Rows | Size | SHA-256 |
|---|---|---|---|
| parquet/official/1m/DOGEUSDT.parquet | 3,889,971 | 154.3 MB | `4aeb4d5447c4fb5a691317c093299f52a87069bf547b7d3646b81d70be5390b9` |
| parquet/official/1h/DOGEUSDT.parquet | 64,841 | 4.5 MB | `841745ff31fb2f3bee48e4df233799d4ee10f59ade931f77426209afd10dba09` |
| parquet/derived_from_1m/5m/DOGEUSDT.parquet | 777,998 | 30.6 MB | `ced9b8a77eb0baace938dce877df7401c8100a75b34594354f88c8847671e8cb` |
| parquet/derived_from_1m/15m/DOGEUSDT.parquet | 259,335 | 12.1 MB | `6b06cde189185e846f19089b7014ad35cc9740ee3385c5330b67f877e1d0f172` |
| parquet/derived_from_1m/30m/DOGEUSDT.parquet | 129,671 | 7.3 MB | `5599903e9f80a4632298e31fc89b8d9bc0625bddc8987e251942784705532278` |
| parquet/derived_from_1m/1h/DOGEUSDT.parquet | 64,841 | 3.9 MB | `149828641bf1981f0ba46100030c7ff82a2ec2e39aaea4fad2989ef5046a3741` |
| parquet/derived_from_1m/2h/DOGEUSDT.parquet | 32,427 | 2.0 MB | `9cfe68ab3aa5d906dcf7ba2609304d9f2f62042b2134ae2499ae207813df9433` |
| parquet/derived_from_1m/4h/DOGEUSDT.parquet | 16,219 | 1.1 MB | `72b50c5da70d2a756ce245819d232377f57c8aaa1b8b7ab3dfa1756f2622cf99` |
| parquet/derived_from_1m/6h/DOGEUSDT.parquet | 10,814 | 0.7 MB | `56c95cc016a300fee81d674354f3944675cfeef4f05a1508f02a06a9011e99ab` |
| parquet/derived_from_1m/8h/DOGEUSDT.parquet | 8,111 | 0.6 MB | `a1a049a09172f9231ba774b2ec3654a81a06fcdaffd782f16d6a62dc52f0857e` |
| parquet/derived_from_1m/12h/DOGEUSDT.parquet | 5,407 | 0.4 MB | `ea736b1e50b984f0f4efd233de19ae793d5715ee6dc24f8f49d9b92181f56056` |
| parquet/derived_from_1m/1d/DOGEUSDT.parquet | 2,704 | 0.2 MB | `6f35b3680b55437fc795bf637ec437e6ae746b5dd0744f69e8f1b2d63ae8ddb5` |
| parquet/derived_from_1m/3d/DOGEUSDT.parquet | 902 | 0.1 MB | `b60224714276196e72359b17cc802381c4379e0a4cd196aaef4fcf8142ee2c25` |
| parquet/derived_from_1m/1w/DOGEUSDT.parquet | 387 | 0.0 MB | `bb3307937f396a2ee1f88f181a4de68651ada3d9663a513804bdee08364f6d84` |
| parquet/derived_from_1m/1M/DOGEUSDT.parquet | 89 | 0.0 MB | `ba30f04389b84dfc12e85609bcf11f7f729424e250f032168816bf205f976109` |
