# SOLUSDT data quality report

Source: data.binance.vision spot klines (monthly files to 2026-10, daily files 2026-11-01..28).
Nothing was filled, shifted or corrected. Anomalies are flagged in the Parquet files.

## Raw input files

| Interval | Files | Bytes | Checksum mismatches |
|---|---|---|---|
| 1m | 103 | 131.9 MB | 0 |
| 1h | 103 | 2.7 MB | 0 |

Per-file SHA-256 (local and official) is in `manifest/download_manifest.csv`.

## Coverage and checks (official data)

| Check | 1m | 1h |
|---|---|---|
| Candles | 3,311,655 | 55,199 |
| First open | 2020-08-11T06:00:00.000Z | 2020-08-11T06:00:00.000Z |
| Last open | 2026-11-28T23:59:00.000Z | 2026-11-28T23:00:00.000Z |
| Expected grid slots | 3,313,080 | 55,218 |
| Empty grid slots | 1,425 | 19 |
| Coverage % (on-grid) | 99.95699 | 99.96559 |
| Gap events | 11 | 10 |
| Exact duplicates removed | 0 | 0 |
| Conflicting duplicates | 0 | 0 |
| Off-grid timestamps | 0 | 0 |
| Irregular duration | 6 | 6 |
| Invalid OHLCV | 0 | 0 |
| Zero-volume candles (info) | 22,380 | 3 |
| Null cells | 0 | 0 |
| Rows in milliseconds | 2,307,975 | 38,471 |
| Rows in microseconds (2025+) | 1,003,680 | 16,728 |
| Microsecond opens losing precision | 0 | 0 |
| Header rows skipped | 0 | 0 |

### Gaps in official 1h (every gap)

| After | Next | Missing slots | Kind |
|---|---|---|---|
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
| 2020-11-30T05:59:00.000Z | 2020-11-30T07:00:00.000Z | 60.0 | missing |
| 2020-12-21T14:08:00.000Z | 2020-12-21T18:00:00.000Z | 231.0 | missing |
| 2020-12-25T01:59:00.000Z | 2020-12-25T03:00:00.000Z | 60.0 | missing |
| 2021-02-11T03:40:00.000Z | 2021-02-11T05:00:00.000Z | 79.0 | missing |
| 2021-03-06T01:59:00.000Z | 2021-03-06T03:30:00.000Z | 90.0 | missing |
| 2021-04-20T01:59:00.000Z | 2021-04-20T04:30:00.000Z | 150.0 | missing |
| 2021-04-25T04:00:00.000Z | 2021-04-25T08:45:00.000Z | 284.0 | missing |
| 2021-08-13T01:59:00.000Z | 2021-08-13T06:30:00.000Z | 270.0 | missing |
| 2021-09-29T06:59:00.000Z | 2021-09-29T09:00:00.000Z | 120.0 | missing |
| 2023-02-14T16:38:00.000Z | 2023-02-14T16:40:00.000Z | 1.0 | missing |
| 2023-03-24T12:39:00.000Z | 2023-03-24T14:00:00.000Z | 80.0 | missing |

### Irregular-duration candles (1h)

| Open | Close | Duration ms | File |
|---|---|---|---|
| 2020-12-21T14:00:00.000Z | 2020-12-21T13:47:23.498Z | -756,501 | monthly/1h/SOLUSDT/SOLUSDT-1h-2020-12.zip |
| 2021-02-11T03:00:00.000Z | 2021-02-11T03:40:57.968Z | 2,457,969 | monthly/1h/SOLUSDT/SOLUSDT-1h-2021-02.zip |
| 2021-04-25T04:00:00.000Z | 2021-04-25T04:01:01.539Z | 61,540 | monthly/1h/SOLUSDT/SOLUSDT-1h-2021-04.zip |
| 2021-08-13T01:00:00.000Z | 2021-08-13T01:59:59.000Z | 3,599,001 | monthly/1h/SOLUSDT/SOLUSDT-1h-2021-08.zip |
| 2021-12-24T04:00:00.000Z | 2021-12-24T05:00:00.475Z | 3,600,476 | monthly/1h/SOLUSDT/SOLUSDT-1h-2021-12.zip |
| 2023-03-24T12:00:00.000Z | 2023-03-24T12:39:46.948Z | 2,386,949 | monthly/1h/SOLUSDT/SOLUSDT-1h-2023-03.zip |

## 1h rebuilt from 1m vs official 1h

- Official 1h candles: 55,199; rebuilt: 55,199; same timestamp: 55,199
- Only in official: 0; only in rebuilt: 0 (off-grid Feb 2018 candles cannot share a timestamp)
- **Exact match on all 9 fields: 54,956 hours**; any difference: 243 (of which in complete hours: 242)
- Compared exactly as decimals (8 dp), no tolerance.

| Field | Differences (complete hours) | Differences (incomplete hours) |
|---|---|---|
| open | 207 | 0 |
| high | 18 | 0 |
| low | 17 | 0 |
| close | 0 | 0 |
| volume | 35 | 1 |
| quote_volume | 35 | 1 |
| trades | 35 | 1 |
| taker_buy_base_volume | 34 | 1 |
| taker_buy_quote_volume | 34 | 1 |

Hours with a difference, by year: 2020: 207, 2021: 30, 2022: 5, 2023: 1

Full list: `reports/compare_1h/SOLUSDT_1h_mismatches.csv`.

## Derived datasets (built from official 1m)

| Timeframe | Candles | Incomplete buckets | Buckets with off-grid 1m |
|---|---|---|---|
| 5m | 662,333 | 4 | 0 |
| 15m | 220,779 | 5 | 0 |
| 30m | 110,392 | 6 | 0 |
| 1h | 55,199 | 9 | 0 |
| 2h | 27,604 | 14 | 0 |
| 4h | 13,805 | 18 | 0 |
| 6h | 9,203 | 13 | 0 |
| 8h | 6,903 | 15 | 0 |
| 12h | 4,602 | 12 | 0 |
| 1d | 2,301 | 12 | 0 |
| 3d | 768 | 13 | 0 |
| 1w | 329 | 11 | 0 |
| 1M | 76 | 11 | 0 |

## Output files

| File | Rows | Size | SHA-256 |
|---|---|---|---|
| parquet/official/1m/SOLUSDT.parquet | 3,311,655 | 137.4 MB | `ec46474fbbc2480121e05dd96800e1468de99d612ff9c2042b612c4aa8de7483` |
| parquet/official/1h/SOLUSDT.parquet | 55,199 | 3.7 MB | `d192feb2b55165b4103cb529ef3e6d0fef9cedef615febadcf6a815a7f29ec3e` |
| parquet/derived_from_1m/5m/SOLUSDT.parquet | 662,333 | 26.4 MB | `188a3f876814436bca0aa526b065ebc5b1047da5c6641ab877967eca613405a0` |
| parquet/derived_from_1m/15m/SOLUSDT.parquet | 220,779 | 10.2 MB | `8bbc9e1772d538571a0f63e8cbd562dadc1580b490171ce03a12ba4fe4975b33` |
| parquet/derived_from_1m/30m/SOLUSDT.parquet | 110,392 | 6.1 MB | `51a9aed7eee1f1bd48c6a5f88578175fbf79227ceb90c9a8ab7bf9efea912415` |
| parquet/derived_from_1m/1h/SOLUSDT.parquet | 55,199 | 3.2 MB | `985a3e7d88a511ad196ce46052cd9c266af934e887ba641ed7d25f24bf242b3c` |
| parquet/derived_from_1m/2h/SOLUSDT.parquet | 27,604 | 1.6 MB | `d9bb04533462bc5c41c97ccbd1d01c129cb7a52a602c08d1b9461e44297084b8` |
| parquet/derived_from_1m/4h/SOLUSDT.parquet | 13,805 | 0.9 MB | `3bc58af50611937a5bb0d1e0e0a46d645836d2f578110977c2b05415e9fff835` |
| parquet/derived_from_1m/6h/SOLUSDT.parquet | 9,203 | 0.6 MB | `f3d193aed818de9dfdd80a20caa73840f17b3d200b35c5de8343c08509a0dc27` |
| parquet/derived_from_1m/8h/SOLUSDT.parquet | 6,903 | 0.4 MB | `1e6bfe9120d24f2e9edaaff2750616cdac16bf6207f628fc7b17d87800da4f23` |
| parquet/derived_from_1m/12h/SOLUSDT.parquet | 4,602 | 0.3 MB | `ad8c7b67dc7b1744d7d4a3137e49508a857b8f3af622b5badcd0746b2da78da4` |
| parquet/derived_from_1m/1d/SOLUSDT.parquet | 2,301 | 0.2 MB | `01aaa66ccfcd11878ad84c3ba7dcdc762b44679fa38bddac7ac54df21228b11e` |
| parquet/derived_from_1m/3d/SOLUSDT.parquet | 768 | 0.1 MB | `3e583ac3c64351bb6f4026f3282abdb027015c9b4bbb930126ae0b976411881b` |
| parquet/derived_from_1m/1w/SOLUSDT.parquet | 329 | 0.0 MB | `89fde5366a8bc3ab5aa5f6ea07afad588f9cbda4ecffa1a16752dbe6c9fa7b95` |
| parquet/derived_from_1m/1M/SOLUSDT.parquet | 76 | 0.0 MB | `f3be92fe5f7e9a2f957994b2de51e9f23465b664352bbed88f65ccec9c942bd1` |
