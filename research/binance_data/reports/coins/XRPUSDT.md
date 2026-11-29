# XRPUSDT data quality report

Source: data.binance.vision spot klines (monthly files to 2026-10, daily files 2026-11-01..28).
Nothing was filled, shifted or corrected. Anomalies are flagged in the Parquet files.

## Raw input files

| Interval | Files | Bytes | Checksum mismatches |
|---|---|---|---|
| 1m | 130 | 177.9 MB | 0 |
| 1h | 130 | 3.7 MB | 0 |

Per-file SHA-256 (local and official) is in `manifest/download_manifest.csv`.

## Coverage and checks (official data)

| Check | 1m | 1h |
|---|---|---|
| Candles | 4,502,268 | 75,049 |
| First open | 2018-05-04T08:11:00.000Z | 2018-05-04T08:00:00.000Z |
| Last open | 2026-11-28T23:59:00.000Z | 2026-11-28T23:00:00.000Z |
| Expected grid slots | 4,508,149 | 75,136 |
| Empty grid slots | 5,881 | 87 |
| Coverage % (on-grid) | 99.86955 | 99.88421 |
| Gap events | 27 | 25 |
| Exact duplicates removed | 0 | 0 |
| Conflicting duplicates | 0 | 0 |
| Off-grid timestamps | 0 | 0 |
| Irregular duration | 9 | 9 |
| Invalid OHLCV | 0 | 0 |
| Zero-volume candles (info) | 5,272 | 4 |
| Null cells | 0 | 0 |
| Rows in milliseconds | 3,498,588 | 58,321 |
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
| 2021-04-25T04:01:00.000Z | 2021-04-25T08:45:00.000Z | 283.0 | missing |
| 2021-08-13T01:59:00.000Z | 2021-08-13T06:30:00.000Z | 270.0 | missing |
| 2021-09-29T06:59:00.000Z | 2021-09-29T09:00:00.000Z | 120.0 | missing |
| 2023-03-24T12:39:00.000Z | 2023-03-24T14:00:00.000Z | 80.0 | missing |

### Irregular-duration candles (1h)

| Open | Close | Duration ms | File |
|---|---|---|---|
| 2018-07-04T00:00:00.000Z | 2018-07-04T00:22:28.667Z | 1,348,668 | monthly/1h/XRPUSDT/XRPUSDT-1h-2018-07.zip |
| 2019-06-07T21:00:00.000Z | 2019-06-07T21:13:17.331Z | 797,332 | monthly/1h/XRPUSDT/XRPUSDT-1h-2019-06.zip |
| 2020-02-19T11:00:00.000Z | 2020-02-19T11:35:35.062Z | 2,135,063 | monthly/1h/XRPUSDT/XRPUSDT-1h-2020-02.zip |
| 2020-03-04T09:00:00.000Z | 2020-03-04T09:21:48.203Z | 1,308,204 | monthly/1h/XRPUSDT/XRPUSDT-1h-2020-03.zip |
| 2020-12-21T14:00:00.000Z | 2020-12-21T13:47:21.656Z | -758,343 | monthly/1h/XRPUSDT/XRPUSDT-1h-2020-12.zip |
| 2021-02-11T03:00:00.000Z | 2021-02-11T03:40:59.081Z | 2,459,082 | monthly/1h/XRPUSDT/XRPUSDT-1h-2021-02.zip |
| 2021-04-25T04:00:00.000Z | 2021-04-25T04:01:02.802Z | 62,803 | monthly/1h/XRPUSDT/XRPUSDT-1h-2021-04.zip |
| 2021-08-13T01:00:00.000Z | 2021-08-13T01:59:59.000Z | 3,599,001 | monthly/1h/XRPUSDT/XRPUSDT-1h-2021-08.zip |
| 2023-03-24T12:00:00.000Z | 2023-03-24T12:39:48.301Z | 2,388,302 | monthly/1h/XRPUSDT/XRPUSDT-1h-2023-03.zip |

## 1h rebuilt from 1m vs official 1h

- Official 1h candles: 75,049; rebuilt: 75,049; same timestamp: 75,049
- Only in official: 0; only in rebuilt: 0 (off-grid Feb 2018 candles cannot share a timestamp)
- **Exact match on all 9 fields: 74,980 hours**; any difference: 69 (of which in complete hours: 68)
- Compared exactly as decimals (8 dp), no tolerance.

| Field | Differences (complete hours) | Differences (incomplete hours) |
|---|---|---|
| open | 43 | 1 |
| high | 4 | 0 |
| low | 1 | 1 |
| close | 1 | 0 |
| volume | 25 | 0 |
| quote_volume | 25 | 0 |
| trades | 25 | 0 |
| taker_buy_base_volume | 23 | 0 |
| taker_buy_quote_volume | 23 | 0 |

Hours with a difference, by year: 2018: 38, 2019: 12, 2020: 2, 2021: 12, 2022: 5

Full list: `reports/compare_1h/XRPUSDT_1h_mismatches.csv`.

## Derived datasets (built from official 1m)

| Timeframe | Candles | Incomplete buckets | Buckets with off-grid 1m |
|---|---|---|---|
| 5m | 900,458 | 9 | 0 |
| 15m | 300,156 | 11 | 0 |
| 30m | 150,083 | 14 | 0 |
| 1h | 75,049 | 22 | 0 |
| 2h | 37,534 | 31 | 0 |
| 4h | 18,775 | 41 | 0 |
| 6h | 12,521 | 35 | 0 |
| 8h | 9,392 | 36 | 0 |
| 12h | 6,262 | 29 | 0 |
| 1d | 3,131 | 27 | 0 |
| 3d | 1,045 | 27 | 0 |
| 1w | 448 | 25 | 0 |
| 1M | 103 | 23 | 0 |

## Output files

| File | Rows | Size | SHA-256 |
|---|---|---|---|
| parquet/official/1m/XRPUSDT.parquet | 4,502,268 | 184.7 MB | `7987357aff1cd22790c9aef4221e663e3c97332de1f27f6c9d7db0a5ee8fb765` |
| parquet/official/1h/XRPUSDT.parquet | 75,049 | 5.1 MB | `6e13c744e7ceec9ae3af07f3e2385dc8156e626c95e93370d837bedce0191959` |
| parquet/derived_from_1m/5m/XRPUSDT.parquet | 900,458 | 33.7 MB | `f9d8b23f119b45dad5c0da07206f9db0ae9ee624bb7ce670a7b2a9f7db43a520` |
| parquet/derived_from_1m/15m/XRPUSDT.parquet | 300,156 | 13.2 MB | `e74cc5b7d1facae98e087206a322efbb4fd266064a71e2be57953d10f9f3a137` |
| parquet/derived_from_1m/30m/XRPUSDT.parquet | 150,083 | 7.8 MB | `195303c6b627c045945ba5407f0a99e1eac5403fca3733c9da71889925f72e39` |
| parquet/derived_from_1m/1h/XRPUSDT.parquet | 75,049 | 4.3 MB | `61dd2b05d7de1deae69759fe1fa5f8ca2a3425880cd91610a2819576df59eb8c` |
| parquet/derived_from_1m/2h/XRPUSDT.parquet | 37,534 | 2.2 MB | `47bc73948bd94ecd12cc78b893e018ccb18bf353ecbf9b5b1cdc1ffaf5e1f19e` |
| parquet/derived_from_1m/4h/XRPUSDT.parquet | 18,775 | 1.2 MB | `0ae29fe01f57d7f3b5740bc1f77786852b7012beab744b0ef78893feed0942f8` |
| parquet/derived_from_1m/6h/XRPUSDT.parquet | 12,521 | 0.8 MB | `ceedcfa222f9e95807048b5915eda5011b298f5a48dc56a488e1a7c422c26a31` |
| parquet/derived_from_1m/8h/XRPUSDT.parquet | 9,392 | 0.6 MB | `bb34db04829c24695943227cda6593a4a5258da35d9bc109b0dfcdfc72e1767b` |
| parquet/derived_from_1m/12h/XRPUSDT.parquet | 6,262 | 0.4 MB | `659dce3e59cb2827894b192a93048ffd2f56aecb89bda178b875fe49c612a700` |
| parquet/derived_from_1m/1d/XRPUSDT.parquet | 3,131 | 0.2 MB | `7d39faab000a89c1690b3f9ca8dfec250146f65bd36a5784763680fd1b055a65` |
| parquet/derived_from_1m/3d/XRPUSDT.parquet | 1,045 | 0.1 MB | `aea6ba08aca1176e7ba185847d2d935d5a686395665a048c318acd7ed6d9893f` |
| parquet/derived_from_1m/1w/XRPUSDT.parquet | 448 | 0.0 MB | `09ec17ed9dbb07021fe273a7d5fcea7cad7cc4468c12481eb2d4dcb2faf82d62` |
| parquet/derived_from_1m/1M/XRPUSDT.parquet | 103 | 0.0 MB | `27836487a5e9081a8d16c988c5cb3e75a007e475cd42acbce4e0e982bdb899c9` |
