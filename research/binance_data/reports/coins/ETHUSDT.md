# ETHUSDT data quality report

Source: data.binance.vision spot klines (monthly files to 2026-10, daily files 2026-11-01..28).
Nothing was filled, shifted or corrected. Anomalies are flagged in the Parquet files.

## Raw input files

| Interval | Files | Bytes | Checksum mismatches |
|---|---|---|---|
| 1m | 139 | 222.8 MB | 0 |
| 1h | 139 | 4.5 MB | 0 |

Per-file SHA-256 (local and official) is in `manifest/download_manifest.csv`.

## Coverage and checks (official data)

| Check | 1m | 1h |
|---|---|---|
| Candles | 4,874,238 | 81,253 |
| First open | 2017-08-17T04:00:00.000Z | 2017-08-17T04:00:00.000Z |
| Last open | 2026-11-28T23:59:00.000Z | 2026-11-28T23:00:00.000Z |
| Expected grid slots | 4,882,800 | 81,380 |
| Empty grid slots | 30,164 | 170 |
| Coverage % (on-grid) | 99.38224 | 99.7911 |
| Gap events | 35 | 29 |
| Exact duplicates removed | 0 | 0 |
| Conflicting duplicates | 0 | 0 |
| Off-grid timestamps | 21,602 | 43 |
| Irregular duration | 18 | 15 |
| Invalid OHLCV | 0 | 0 |
| Zero-volume candles (info) | 32,237 | 6 |
| Null cells | 0 | 0 |
| Rows in milliseconds | 3,870,558 | 64,525 |
| Rows in microseconds (2025+) | 1,003,680 | 16,728 |
| Microsecond opens losing precision | 0 | 0 |
| Header rows skipped | 0 | 0 |

### Gaps in official 1h (every gap)

| After | Next | Missing slots | Kind |
|---|---|---|---|
| 2017-09-06T15:00:00.000Z | 2017-09-06T23:00:00.000Z | 7.0 | missing |
| 2018-01-04T03:00:00.000Z | 2018-01-04T05:00:00.000Z | 1.0 | missing |
| 2018-02-08T00:00:00.000Z | 2018-02-09T09:28:14.800Z | 32.4708 | irregular |
| 2018-02-11T03:28:14.800Z | 2018-02-11T04:00:00.000Z | -0.4708 | irregular |
| 2018-06-26T01:00:00.000Z | 2018-06-26T12:00:00.000Z | 10.0 | missing |
| 2018-06-27T12:00:00.000Z | 2018-06-27T14:00:00.000Z | 1.0 | missing |
| 2018-07-04T00:00:00.000Z | 2018-07-04T08:00:00.000Z | 7.0 | missing |
| 2018-10-19T05:00:00.000Z | 2018-10-19T09:00:00.000Z | 3.0 | missing |
| 2018-11-14T01:00:00.000Z | 2018-11-14T09:00:00.000Z | 7.0 | missing |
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
| 2017-09-06T15:59:00.000Z | 2017-09-06T23:00:00.000Z | 420.0 | missing |
| 2017-12-04T06:00:00.000Z | 2017-12-04T06:00:20.810Z | -0.6532 | irregular |
| 2017-12-18T10:00:20.810Z | 2017-12-18T10:14:00.000Z | 12.6532 | irregular |
| 2017-12-18T12:29:00.000Z | 2017-12-18T13:34:00.000Z | 64.0 | missing |
| 2018-01-04T03:00:00.000Z | 2018-01-04T05:06:00.000Z | 125.0 | missing |
| 2018-02-08T00:28:00.000Z | 2018-02-09T09:59:14.800Z | 2010.2467 | irregular |
| 2018-02-10T05:59:14.800Z | 2018-02-10T06:15:00.000Z | 14.7533 | irregular |
| 2018-02-11T04:00:00.000Z | 2018-02-11T04:35:00.000Z | 34.0 | missing |
| 2018-06-26T01:59:00.000Z | 2018-06-26T12:00:00.000Z | 600.0 | missing |
| 2018-06-27T12:59:00.000Z | 2018-06-27T14:45:00.000Z | 105.0 | missing |
| 2018-07-04T00:22:00.000Z | 2018-07-04T08:00:00.000Z | 457.0 | missing |
| 2018-10-19T05:59:00.000Z | 2018-10-19T09:30:00.000Z | 210.0 | missing |
| 2018-11-14T01:59:00.000Z | 2018-11-14T09:00:00.000Z | 420.0 | missing |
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
| 2017-09-06T15:00:00.000Z | 2017-09-06T16:00:00.000Z | 3,600,001 | monthly/1h/ETHUSDT/ETHUSDT-1h-2017-09.zip |
| 2017-12-18T12:00:00.000Z | 2017-12-18T12:29:13.429Z | 1,753,430 | monthly/1h/ETHUSDT/ETHUSDT-1h-2017-12.zip |
| 2018-01-04T03:00:00.000Z | 2018-01-04T03:00:14.849Z | 14,850 | monthly/1h/ETHUSDT/ETHUSDT-1h-2018-01.zip |
| 2018-02-08T00:00:00.000Z | 2018-02-08T00:28:14.799Z | 1,694,800 | monthly/1h/ETHUSDT/ETHUSDT-1h-2018-02.zip |
| 2018-02-11T03:28:14.800Z | 2018-02-11T04:00:00.999Z | 1,906,200 | monthly/1h/ETHUSDT/ETHUSDT-1h-2018-02.zip |
| 2018-07-04T00:00:00.000Z | 2018-07-04T00:22:25.562Z | 1,345,563 | monthly/1h/ETHUSDT/ETHUSDT-1h-2018-07.zip |
| 2019-06-07T21:00:00.000Z | 2019-06-07T21:13:13.540Z | 793,541 | monthly/1h/ETHUSDT/ETHUSDT-1h-2019-06.zip |
| 2020-02-19T11:00:00.000Z | 2020-02-19T11:35:32.298Z | 2,132,299 | monthly/1h/ETHUSDT/ETHUSDT-1h-2020-02.zip |
| 2020-03-04T09:00:00.000Z | 2020-03-04T09:21:46.700Z | 1,306,701 | monthly/1h/ETHUSDT/ETHUSDT-1h-2020-03.zip |
| 2020-12-21T14:00:00.000Z | 2020-12-21T13:47:20.528Z | -759,471 | monthly/1h/ETHUSDT/ETHUSDT-1h-2020-12.zip |
| 2021-02-11T03:00:00.000Z | 2021-02-11T03:40:55.829Z | 2,455,830 | monthly/1h/ETHUSDT/ETHUSDT-1h-2021-02.zip |
| 2021-04-25T04:00:00.000Z | 2021-04-25T04:00:59.271Z | 59,272 | monthly/1h/ETHUSDT/ETHUSDT-1h-2021-04.zip |
| 2021-08-13T01:00:00.000Z | 2021-08-13T01:59:59.000Z | 3,599,001 | monthly/1h/ETHUSDT/ETHUSDT-1h-2021-08.zip |
| 2021-12-24T04:00:00.000Z | 2021-12-24T04:59:56.158Z | 3,596,159 | monthly/1h/ETHUSDT/ETHUSDT-1h-2021-12.zip |
| 2023-03-24T12:00:00.000Z | 2023-03-24T12:39:43.061Z | 2,383,062 | monthly/1h/ETHUSDT/ETHUSDT-1h-2023-03.zip |

## 1h rebuilt from 1m vs official 1h

- Official 1h candles: 81,253; rebuilt: 81,253; same timestamp: 81,210
- Only in official: 43; only in rebuilt: 43 (off-grid Feb 2018 candles cannot share a timestamp)
- **Exact match on all 9 fields: 80,367 hours**; any difference: 843 (of which in complete hours: 839)
- Compared exactly as decimals (8 dp), no tolerance.

| Field | Differences (complete hours) | Differences (incomplete hours) |
|---|---|---|
| open | 737 | 3 |
| high | 61 | 0 |
| low | 101 | 0 |
| close | 266 | 0 |
| volume | 377 | 3 |
| quote_volume | 377 | 3 |
| trades | 361 | 3 |
| taker_buy_base_volume | 355 | 1 |
| taker_buy_quote_volume | 355 | 1 |

Hours with a difference, by year: 2017: 799, 2018: 18, 2019: 2, 2020: 3, 2021: 14, 2022: 7

Full list: `reports/compare_1h/ETHUSDT_1h_mismatches.csv`.

## February 2018 timestamp anomaly

See `reports/SUMMARY.md` and `reports/feb2018_anomaly.json`.

## Derived datasets (built from official 1m)

| Timeframe | Candles | Incomplete buckets | Buckets with off-grid 1m |
|---|---|---|---|
| 5m | 974,857 | 17 | 4,322 |
| 15m | 324,958 | 19 | 1,442 |
| 30m | 162,486 | 23 | 722 |
| 1h | 81,253 | 31 | 362 |
| 2h | 40,638 | 40 | 182 |
| 4h | 20,328 | 50 | 92 |
| 6h | 13,558 | 45 | 61 |
| 8h | 10,170 | 44 | 47 |
| 12h | 6,781 | 38 | 32 |
| 1d | 3,391 | 35 | 17 |
| 3d | 1,131 | 33 | 8 |
| 1w | 485 | 30 | 4 |
| 1M | 112 | 27 | 2 |

## Output files

| File | Rows | Size | SHA-256 |
|---|---|---|---|
| parquet/official/1m/ETHUSDT.parquet | 4,874,238 | 234.0 MB | `083038487e6d13e66eb7a04d41d2c3e144c48b60ace506a6f66964f27453d252` |
| parquet/official/1h/ETHUSDT.parquet | 81,253 | 5.9 MB | `82704c637e86c91f8d95b46efafb06e80a9b331ae79c766e755f4596f784cc5a` |
| parquet/derived_from_1m/5m/ETHUSDT.parquet | 974,857 | 42.4 MB | `dea722b90906be0a8b23337c4f418847d8ddcd75baf4c240d84ebed42c0f31c1` |
| parquet/derived_from_1m/15m/ETHUSDT.parquet | 324,958 | 16.3 MB | `9e49890a13218e97acac10a5e94a667ca081cee7ce2b0671e63d427621bdbd7f` |
| parquet/derived_from_1m/30m/ETHUSDT.parquet | 162,486 | 9.5 MB | `8cc966b2627875960b34620c89c4aa250fb99bcdcea0104f8de0246145de710d` |
| parquet/derived_from_1m/1h/ETHUSDT.parquet | 81,253 | 5.1 MB | `0ea9e821d8f3af1710580bd942fcf6575dba20c48d385523c7104100ce12eb9d` |
| parquet/derived_from_1m/2h/ETHUSDT.parquet | 40,638 | 2.6 MB | `953a22b05fabeb03a77091c22d7d5109d1de725552d7b22f2b78370b5b9bef85` |
| parquet/derived_from_1m/4h/ETHUSDT.parquet | 20,328 | 1.4 MB | `4c20527c6370f3c1ae4df54e3b96204c2b10211213a0f6064c4c59e463defc6a` |
| parquet/derived_from_1m/6h/ETHUSDT.parquet | 13,558 | 0.9 MB | `7f79817c5697d0e04a09d17d664252c49d80603c9dde781fca50aa8019bbe5c0` |
| parquet/derived_from_1m/8h/ETHUSDT.parquet | 10,170 | 0.7 MB | `a15f75cb85d56b7eb5fb8d7c414a4819a165b06fcbd86f154db5c81dd142df4e` |
| parquet/derived_from_1m/12h/ETHUSDT.parquet | 6,781 | 0.5 MB | `b93c2eb0e439cb2ca9c59337e13486e516a89fc4172b31d1f1a579014561d4ab` |
| parquet/derived_from_1m/1d/ETHUSDT.parquet | 3,391 | 0.2 MB | `c49d13465556369e369bdf6e36282ec2adb4498d80f352ed0bdca4fb3849ed20` |
| parquet/derived_from_1m/3d/ETHUSDT.parquet | 1,131 | 0.1 MB | `7575d8a2b754d928ed1361c80864d95089a87537ff6a0d120b33d507feae478c` |
| parquet/derived_from_1m/1w/ETHUSDT.parquet | 485 | 0.0 MB | `15f341ad008bfa67981dd0da959c7a770d6e93db0275d95d2a59ebaa18065985` |
| parquet/derived_from_1m/1M/ETHUSDT.parquet | 112 | 0.0 MB | `3a4651cd3aaeb1e4699638d5867e66882f15606ad9efce427b97a3f46ee37f7a` |
