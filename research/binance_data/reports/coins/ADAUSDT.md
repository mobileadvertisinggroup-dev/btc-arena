# ADAUSDT data quality report

Source: data.binance.vision spot klines (monthly files to 2026-10, daily files 2026-11-01..28).
Nothing was filled, shifted or corrected. Anomalies are flagged in the Parquet files.

## Raw input files

| Interval | Files | Bytes | Checksum mismatches |
|---|---|---|---|
| 1m | 131 | 171.1 MB | 0 |
| 1h | 131 | 3.7 MB | 0 |

Per-file SHA-256 (local and official) is in `manifest/download_manifest.csv`.

## Coverage and checks (official data)

| Check | 1m | 1h |
|---|---|---|
| Candles | 4,526,996 | 75,461 |
| First open | 2018-04-17T04:02:00.000Z | 2018-04-17T04:00:00.000Z |
| Last open | 2026-11-28T23:59:00.000Z | 2026-11-28T23:00:00.000Z |
| Expected grid slots | 4,532,878 | 75,548 |
| Empty grid slots | 5,882 | 87 |
| Coverage % (on-grid) | 99.87024 | 99.88484 |
| Gap events | 27 | 25 |
| Exact duplicates removed | 0 | 0 |
| Conflicting duplicates | 0 | 0 |
| Off-grid timestamps | 0 | 0 |
| Irregular duration | 10 | 10 |
| Invalid OHLCV | 0 | 0 |
| Zero-volume candles (info) | 56,723 | 4 |
| Null cells | 0 | 0 |
| Rows in milliseconds | 3,523,316 | 58,733 |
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
| 2018-07-04T00:00:00.000Z | 2018-07-04T00:22:28.561Z | 1,348,562 | monthly/1h/ADAUSDT/ADAUSDT-1h-2018-07.zip |
| 2019-06-07T21:00:00.000Z | 2019-06-07T21:13:17.225Z | 797,226 | monthly/1h/ADAUSDT/ADAUSDT-1h-2019-06.zip |
| 2020-02-19T11:00:00.000Z | 2020-02-19T11:35:34.985Z | 2,134,986 | monthly/1h/ADAUSDT/ADAUSDT-1h-2020-02.zip |
| 2020-03-04T09:00:00.000Z | 2020-03-04T09:21:48.160Z | 1,308,161 | monthly/1h/ADAUSDT/ADAUSDT-1h-2020-03.zip |
| 2020-12-21T14:00:00.000Z | 2020-12-21T13:47:21.633Z | -758,366 | monthly/1h/ADAUSDT/ADAUSDT-1h-2020-12.zip |
| 2021-02-11T03:00:00.000Z | 2021-02-11T03:40:53.902Z | 2,453,903 | monthly/1h/ADAUSDT/ADAUSDT-1h-2021-02.zip |
| 2021-04-25T04:00:00.000Z | 2021-04-25T04:00:57.224Z | 57,225 | monthly/1h/ADAUSDT/ADAUSDT-1h-2021-04.zip |
| 2021-08-13T01:00:00.000Z | 2021-08-13T01:59:59.000Z | 3,599,001 | monthly/1h/ADAUSDT/ADAUSDT-1h-2021-08.zip |
| 2021-12-24T04:00:00.000Z | 2021-12-24T04:59:52.654Z | 3,592,655 | monthly/1h/ADAUSDT/ADAUSDT-1h-2021-12.zip |
| 2023-03-24T12:00:00.000Z | 2023-03-24T12:39:40.151Z | 2,380,152 | monthly/1h/ADAUSDT/ADAUSDT-1h-2023-03.zip |

## 1h rebuilt from 1m vs official 1h

- Official 1h candles: 75,461; rebuilt: 75,461; same timestamp: 75,461
- Only in official: 0; only in rebuilt: 0 (off-grid Feb 2018 candles cannot share a timestamp)
- **Exact match on all 9 fields: 75,095 hours**; any difference: 366 (of which in complete hours: 365)
- Compared exactly as decimals (8 dp), no tolerance.

| Field | Differences (complete hours) | Differences (incomplete hours) |
|---|---|---|
| open | 320 | 1 |
| high | 24 | 0 |
| low | 27 | 0 |
| close | 0 | 0 |
| volume | 45 | 0 |
| quote_volume | 45 | 0 |
| trades | 45 | 0 |
| taker_buy_base_volume | 43 | 0 |
| taker_buy_quote_volume | 43 | 0 |

Hours with a difference, by year: 2018: 21, 2019: 258, 2020: 49, 2021: 31, 2022: 6, 2026: 1

Full list: `reports/compare_1h/ADAUSDT_1h_mismatches.csv`.

## Derived datasets (built from official 1m)

| Timeframe | Candles | Incomplete buckets | Buckets with off-grid 1m |
|---|---|---|---|
| 5m | 905,404 | 9 | 0 |
| 15m | 301,804 | 11 | 0 |
| 30m | 150,907 | 14 | 0 |
| 1h | 75,461 | 22 | 0 |
| 2h | 37,740 | 31 | 0 |
| 4h | 18,878 | 41 | 0 |
| 6h | 12,590 | 35 | 0 |
| 8h | 9,444 | 36 | 0 |
| 12h | 6,296 | 29 | 0 |
| 1d | 3,148 | 27 | 0 |
| 3d | 1,050 | 27 | 0 |
| 1w | 450 | 25 | 0 |
| 1M | 104 | 23 | 0 |

## Output files

| File | Rows | Size | SHA-256 |
|---|---|---|---|
| parquet/official/1m/ADAUSDT.parquet | 4,526,996 | 183.9 MB | `29bd43165bdc13c9feedb0e0303e058d3ecc1a6f57822034a3bcc7f6a9fa0878` |
| parquet/official/1h/ADAUSDT.parquet | 75,461 | 5.0 MB | `5a331d21636bf1f020ac7437b69f646df195f4676ac5db6ff7e41e4c96a902ee` |
| parquet/derived_from_1m/5m/ADAUSDT.parquet | 905,404 | 33.5 MB | `70c9eafe4d7bcb5e4dddb0911f59731d49f8bbf748cf506516244a5f796d652e` |
| parquet/derived_from_1m/15m/ADAUSDT.parquet | 301,804 | 13.1 MB | `c7faa0d02761941ced8ff67e608b7d91c05e625a4b936298afa02bdb23e91d23` |
| parquet/derived_from_1m/30m/ADAUSDT.parquet | 150,907 | 7.8 MB | `2b5faaf824c28ac0ecfa9945d2c4d1865ba1fd8ab01b3cf1a01b81205c758a39` |
| parquet/derived_from_1m/1h/ADAUSDT.parquet | 75,461 | 4.2 MB | `28268b4378a02e0dcb7a83d0189a29a50ac55b0e40ae8b10f42c6b334c79cad3` |
| parquet/derived_from_1m/2h/ADAUSDT.parquet | 37,740 | 2.2 MB | `38771f2561dd855f9afb0e8c598c8f3db752d4891d1c9649e4bf79958b66afb6` |
| parquet/derived_from_1m/4h/ADAUSDT.parquet | 18,878 | 1.2 MB | `eccd3591df4f043fd2bda5e2197d56ca3fe93969053cafbbe58326331df635d1` |
| parquet/derived_from_1m/6h/ADAUSDT.parquet | 12,590 | 0.8 MB | `4de20b841900b14ab0cece404bae36bee1c1c1064d46d34a5d505ca5ac62caae` |
| parquet/derived_from_1m/8h/ADAUSDT.parquet | 9,444 | 0.6 MB | `ab7f42b004c67ee50fe7f8615fc3aed24e490c24ae4d56d20019388a76066dd9` |
| parquet/derived_from_1m/12h/ADAUSDT.parquet | 6,296 | 0.4 MB | `fda823457f068a6c92690fac4aca2696f4e09eeeee7fe04235101d5d939c60d1` |
| parquet/derived_from_1m/1d/ADAUSDT.parquet | 3,148 | 0.2 MB | `c4357d9b714cc75fe94d1a0f94c27b6eba3fbb00660bb5da1ad23cb9b90e8d0b` |
| parquet/derived_from_1m/3d/ADAUSDT.parquet | 1,050 | 0.1 MB | `8b8ceae70504930102afdcbda3904aa006f2260be34b939101a55ceb4f7a47b4` |
| parquet/derived_from_1m/1w/ADAUSDT.parquet | 450 | 0.0 MB | `45b5a4a6aee789f6dfdbcc3c78d9a6cda868e945e4859056bf98bafbb482616c` |
| parquet/derived_from_1m/1M/ADAUSDT.parquet | 104 | 0.0 MB | `dbe3af2023c2c11f116cb9e7a297126a14b5c0e76d24851ed86851cd0ec2a55f` |
