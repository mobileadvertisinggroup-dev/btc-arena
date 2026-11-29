# TRXUSDT data quality report

Source: data.binance.vision spot klines (monthly files to 2026-10, daily files 2026-11-01..28).
Nothing was filled, shifted or corrected. Anomalies are flagged in the Parquet files.

## Raw input files

| Interval | Files | Bytes | Checksum mismatches |
|---|---|---|---|
| 1m | 129 | 168.3 MB | 0 |
| 1h | 129 | 3.6 MB | 0 |

Per-file SHA-256 (local and official) is in `manifest/download_manifest.csv`.

## Coverage and checks (official data)

| Check | 1m | 1h |
|---|---|---|
| Candles | 4,447,348 | 74,134 |
| First open | 2018-06-11T11:30:00.000Z | 2018-06-11T11:00:00.000Z |
| Last open | 2026-11-28T23:59:00.000Z | 2026-11-28T23:00:00.000Z |
| Expected grid slots | 4,453,230 | 74,221 |
| Empty grid slots | 5,882 | 87 |
| Coverage % (on-grid) | 99.86792 | 99.88278 |
| Gap events | 27 | 25 |
| Exact duplicates removed | 0 | 0 |
| Conflicting duplicates | 0 | 0 |
| Off-grid timestamps | 0 | 0 |
| Irregular duration | 10 | 10 |
| Invalid OHLCV | 0 | 0 |
| Zero-volume candles (info) | 13,359 | 4 |
| Null cells | 0 | 0 |
| Rows in milliseconds | 3,443,668 | 57,406 |
| Rows in microseconds (2025+) | 1,003,680 | 16,728 |
| Microsecond opens losing precision | 0 | 0 |
| Header rows skipped | 0 | 0 |

### Gaps in official 1h (every gap)

| After | Next | Missing slots | Kind |
|---|---|---|---|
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
| 2018-07-04T00:00:00.000Z | 2018-07-04T00:22:29.105Z | 1,349,106 | monthly/1h/TRXUSDT/TRXUSDT-1h-2018-07.zip |
| 2019-06-07T21:00:00.000Z | 2019-06-07T21:13:17.842Z | 797,843 | monthly/1h/TRXUSDT/TRXUSDT-1h-2019-06.zip |
| 2020-02-19T11:00:00.000Z | 2020-02-19T11:35:35.470Z | 2,135,471 | monthly/1h/TRXUSDT/TRXUSDT-1h-2020-02.zip |
| 2020-03-04T09:00:00.000Z | 2020-03-04T09:21:48.426Z | 1,308,427 | monthly/1h/TRXUSDT/TRXUSDT-1h-2020-03.zip |
| 2020-12-21T14:00:00.000Z | 2020-12-21T13:47:21.838Z | -758,161 | monthly/1h/TRXUSDT/TRXUSDT-1h-2020-12.zip |
| 2021-02-11T03:00:00.000Z | 2021-02-11T03:40:58.431Z | 2,458,432 | monthly/1h/TRXUSDT/TRXUSDT-1h-2021-02.zip |
| 2021-04-25T04:00:00.000Z | 2021-04-25T04:01:02.102Z | 62,103 | monthly/1h/TRXUSDT/TRXUSDT-1h-2021-04.zip |
| 2021-08-13T01:00:00.000Z | 2021-08-13T01:59:59.000Z | 3,599,001 | monthly/1h/TRXUSDT/TRXUSDT-1h-2021-08.zip |
| 2021-12-24T04:00:00.000Z | 2021-12-24T05:00:01.217Z | 3,601,218 | monthly/1h/TRXUSDT/TRXUSDT-1h-2021-12.zip |
| 2023-03-24T12:00:00.000Z | 2023-03-24T12:39:47.479Z | 2,387,480 | monthly/1h/TRXUSDT/TRXUSDT-1h-2023-03.zip |

## 1h rebuilt from 1m vs official 1h

- Official 1h candles: 74,134; rebuilt: 74,134; same timestamp: 74,134
- Only in official: 0; only in rebuilt: 0 (off-grid Feb 2018 candles cannot share a timestamp)
- **Exact match on all 9 fields: 74,040 hours**; any difference: 94 (of which in complete hours: 93)
- Compared exactly as decimals (8 dp), no tolerance.

| Field | Differences (complete hours) | Differences (incomplete hours) |
|---|---|---|
| open | 45 | 1 |
| high | 1 | 0 |
| low | 3 | 0 |
| close | 2 | 0 |
| volume | 48 | 0 |
| quote_volume | 48 | 0 |
| trades | 48 | 0 |
| taker_buy_base_volume | 43 | 0 |
| taker_buy_quote_volume | 43 | 0 |

Hours with a difference, by year: 2018: 4, 2019: 28, 2020: 19, 2021: 38, 2022: 5

Full list: `reports/compare_1h/TRXUSDT_1h_mismatches.csv`.

## Derived datasets (built from official 1m)

| Timeframe | Candles | Incomplete buckets | Buckets with off-grid 1m |
|---|---|---|---|
| 5m | 889,474 | 8 | 0 |
| 15m | 296,494 | 10 | 0 |
| 30m | 148,252 | 13 | 0 |
| 1h | 74,134 | 22 | 0 |
| 2h | 37,077 | 31 | 0 |
| 4h | 18,547 | 41 | 0 |
| 6h | 12,369 | 35 | 0 |
| 8h | 9,278 | 36 | 0 |
| 12h | 6,186 | 29 | 0 |
| 1d | 3,093 | 27 | 0 |
| 3d | 1,032 | 27 | 0 |
| 1w | 442 | 25 | 0 |
| 1M | 102 | 22 | 0 |

## Output files

| File | Rows | Size | SHA-256 |
|---|---|---|---|
| parquet/official/1m/TRXUSDT.parquet | 4,447,348 | 178.2 MB | `45076896636e0ee9c775034dbe8576d6e01a95eb713341129f8e173c5e788392` |
| parquet/official/1h/TRXUSDT.parquet | 74,134 | 4.7 MB | `b8b1b2e620b71bf88a7979c4c745bb6a7f70e1f9c7e8089c9f94455e8564687e` |
| parquet/derived_from_1m/5m/TRXUSDT.parquet | 889,474 | 33.1 MB | `dc6ce28284bb168ff87e9b00e2be27fb25465d0928aba04004ec6f568938d670` |
| parquet/derived_from_1m/15m/TRXUSDT.parquet | 296,494 | 12.8 MB | `c140e960d1d146cc7e99819c095baa6b68e4e9d58a7b171eff326e22488e814b` |
| parquet/derived_from_1m/30m/TRXUSDT.parquet | 148,252 | 7.5 MB | `f322051b4ab186f5646e20923a069e31c08a4a4c569fd4bbd9a44b98f788f280` |
| parquet/derived_from_1m/1h/TRXUSDT.parquet | 74,134 | 4.0 MB | `14c7965ae6402cd1dd073cf78f3bc67c0879c336baac45d5c649d56cefd05d33` |
| parquet/derived_from_1m/2h/TRXUSDT.parquet | 37,077 | 2.1 MB | `658b1e2f4a443f8389b49dd628edcfd5f6d1921e13db4053c328cd8bf46e68cc` |
| parquet/derived_from_1m/4h/TRXUSDT.parquet | 18,547 | 1.1 MB | `be481f430c6c02853e4ce59d03601dbfecad9d1254ed101d3295df689fccb0dc` |
| parquet/derived_from_1m/6h/TRXUSDT.parquet | 12,369 | 0.8 MB | `7817d80007a535a38345fb489b3dc88cf0f9c637690798b6cb7d63e3c0680f2e` |
| parquet/derived_from_1m/8h/TRXUSDT.parquet | 9,278 | 0.6 MB | `1889049ea8e49aa46ef7e787928cc4213fbb522733b33bb3a786ff4ac70ce61d` |
| parquet/derived_from_1m/12h/TRXUSDT.parquet | 6,186 | 0.4 MB | `6fde0d2e3800eefd68a007429da5f5f171aba6361969ab04cfc370d7e39381aa` |
| parquet/derived_from_1m/1d/TRXUSDT.parquet | 3,093 | 0.2 MB | `0d5c44491980c503fecefa959a2b0a533e902f2e8bc45f9d4f6028ee1122c206` |
| parquet/derived_from_1m/3d/TRXUSDT.parquet | 1,032 | 0.1 MB | `3843426d73adeabe2bf9d02d4d3fe6903d91513b2f466675f24752ef1525a428` |
| parquet/derived_from_1m/1w/TRXUSDT.parquet | 442 | 0.0 MB | `08b2284ad3de47c1ca06ca46f682946701b4be0d45e017d42df9642440e828e3` |
| parquet/derived_from_1m/1M/TRXUSDT.parquet | 102 | 0.0 MB | `d0a7880601f56a84ceada31977fd445cb3391ff620e741974dfe04fe40c18219` |
