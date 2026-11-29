# BNBUSDT data quality report

Source: data.binance.vision spot klines (monthly files to 2026-10, daily files 2026-11-01..28).
Nothing was filled, shifted or corrected. Anomalies are flagged in the Parquet files.

## Raw input files

| Interval | Files | Bytes | Checksum mismatches |
|---|---|---|---|
| 1m | 136 | 189.0 MB | 0 |
| 1h | 136 | 4.0 MB | 0 |

Per-file SHA-256 (local and official) is in `manifest/download_manifest.csv`.

## Coverage and checks (official data)

| Check | 1m | 1h |
|---|---|---|
| Candles | 4,758,024 | 79,317 |
| First open | 2017-11-06T03:54:00.000Z | 2017-11-06T03:00:00.000Z |
| Last open | 2026-11-28T23:59:00.000Z | 2026-11-28T23:00:00.000Z |
| Expected grid slots | 4,766,166 | 79,437 |
| Empty grid slots | 29,744 | 163 |
| Coverage % (on-grid) | 99.37593 | 99.79481 |
| Gap events | 34 | 28 |
| Exact duplicates removed | 0 | 0 |
| Conflicting duplicates | 0 | 0 |
| Off-grid timestamps | 21,602 | 43 |
| Irregular duration | 17 | 14 |
| Invalid OHLCV | 0 | 0 |
| Zero-volume candles (info) | 39,840 | 5 |
| Null cells | 0 | 0 |
| Rows in milliseconds | 3,754,344 | 62,589 |
| Rows in microseconds (2025+) | 1,003,680 | 16,728 |
| Microsecond opens losing precision | 0 | 0 |
| Header rows skipped | 0 | 0 |

### Gaps in official 1h (every gap)

| After | Next | Missing slots | Kind |
|---|---|---|---|
| 2018-01-04T03:00:00.000Z | 2018-01-04T05:00:00.000Z | 1.0 | missing |
| 2018-02-08T00:00:00.000Z | 2018-02-09T09:28:15.787Z | 32.4711 | irregular |
| 2018-02-11T03:28:15.787Z | 2018-02-11T04:00:00.000Z | -0.4711 | irregular |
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
| 2017-12-04T06:00:00.000Z | 2017-12-04T06:00:21.820Z | -0.6363 | irregular |
| 2017-12-18T10:00:21.820Z | 2017-12-18T10:14:00.000Z | 12.6363 | irregular |
| 2017-12-18T12:29:00.000Z | 2017-12-18T13:34:00.000Z | 64.0 | missing |
| 2018-01-04T03:00:00.000Z | 2018-01-04T05:06:00.000Z | 125.0 | missing |
| 2018-02-08T00:28:00.000Z | 2018-02-09T09:59:15.787Z | 2010.2631 | irregular |
| 2018-02-10T05:59:15.787Z | 2018-02-10T06:15:00.000Z | 14.7369 | irregular |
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
| 2017-12-18T12:00:00.000Z | 2017-12-18T12:29:14.401Z | 1,754,402 | monthly/1h/BNBUSDT/BNBUSDT-1h-2017-12.zip |
| 2018-01-04T03:00:00.000Z | 2018-01-04T03:00:15.836Z | 15,837 | monthly/1h/BNBUSDT/BNBUSDT-1h-2018-01.zip |
| 2018-02-08T00:00:00.000Z | 2018-02-08T00:28:15.786Z | 1,695,787 | monthly/1h/BNBUSDT/BNBUSDT-1h-2018-02.zip |
| 2018-02-11T03:28:15.787Z | 2018-02-11T04:00:00.999Z | 1,905,213 | monthly/1h/BNBUSDT/BNBUSDT-1h-2018-02.zip |
| 2018-07-04T00:00:00.000Z | 2018-07-04T00:22:26.472Z | 1,346,473 | monthly/1h/BNBUSDT/BNBUSDT-1h-2018-07.zip |
| 2019-06-07T21:00:00.000Z | 2019-06-07T21:13:14.658Z | 794,659 | monthly/1h/BNBUSDT/BNBUSDT-1h-2019-06.zip |
| 2020-02-19T11:00:00.000Z | 2020-02-19T11:35:33.099Z | 2,133,100 | monthly/1h/BNBUSDT/BNBUSDT-1h-2020-02.zip |
| 2020-03-04T09:00:00.000Z | 2020-03-04T09:21:47.141Z | 1,307,142 | monthly/1h/BNBUSDT/BNBUSDT-1h-2020-03.zip |
| 2020-12-21T14:00:00.000Z | 2020-12-21T13:47:20.924Z | -759,075 | monthly/1h/BNBUSDT/BNBUSDT-1h-2020-12.zip |
| 2021-02-11T03:00:00.000Z | 2021-02-11T03:40:54.577Z | 2,454,578 | monthly/1h/BNBUSDT/BNBUSDT-1h-2021-02.zip |
| 2021-04-25T04:00:00.000Z | 2021-04-25T04:00:57.981Z | 57,982 | monthly/1h/BNBUSDT/BNBUSDT-1h-2021-04.zip |
| 2021-08-13T01:00:00.000Z | 2021-08-13T01:59:59.000Z | 3,599,001 | monthly/1h/BNBUSDT/BNBUSDT-1h-2021-08.zip |
| 2021-12-24T04:00:00.000Z | 2021-12-24T04:59:54.118Z | 3,594,119 | monthly/1h/BNBUSDT/BNBUSDT-1h-2021-12.zip |
| 2023-03-24T12:00:00.000Z | 2023-03-24T12:39:41.451Z | 2,381,452 | monthly/1h/BNBUSDT/BNBUSDT-1h-2023-03.zip |

## 1h rebuilt from 1m vs official 1h

- Official 1h candles: 79,317; rebuilt: 79,317; same timestamp: 79,274
- Only in official: 43; only in rebuilt: 43 (off-grid Feb 2018 candles cannot share a timestamp)
- **Exact match on all 9 fields: 78,618 hours**; any difference: 656 (of which in complete hours: 654)
- Compared exactly as decimals (8 dp), no tolerance.

| Field | Differences (complete hours) | Differences (incomplete hours) |
|---|---|---|
| open | 486 | 1 |
| high | 62 | 0 |
| low | 59 | 0 |
| close | 108 | 0 |
| volume | 276 | 1 |
| quote_volume | 276 | 1 |
| trades | 263 | 1 |
| taker_buy_base_volume | 228 | 1 |
| taker_buy_quote_volume | 228 | 1 |

Hours with a difference, by year: 2017: 586, 2018: 43, 2019: 7, 2020: 2, 2021: 13, 2022: 5

Full list: `reports/compare_1h/BNBUSDT_1h_mismatches.csv`.

## February 2018 timestamp anomaly

See `reports/SUMMARY.md` and `reports/feb2018_anomaly.json`.

## Derived datasets (built from official 1m)

| Timeframe | Candles | Incomplete buckets | Buckets with off-grid 1m |
|---|---|---|---|
| 5m | 951,615 | 18 | 4,322 |
| 15m | 317,211 | 20 | 1,442 |
| 30m | 158,613 | 24 | 722 |
| 1h | 79,317 | 32 | 362 |
| 2h | 39,670 | 40 | 182 |
| 4h | 19,844 | 50 | 92 |
| 6h | 13,234 | 43 | 61 |
| 8h | 9,927 | 43 | 47 |
| 12h | 6,619 | 37 | 32 |
| 1d | 3,310 | 34 | 17 |
| 3d | 1,104 | 32 | 8 |
| 1w | 473 | 29 | 4 |
| 1M | 109 | 26 | 2 |

## Output files

| File | Rows | Size | SHA-256 |
|---|---|---|---|
| parquet/official/1m/BNBUSDT.parquet | 4,758,024 | 199.6 MB | `818b059b2a2e965a5c3e6e4ad43c0e142448530902199369b1efea239b5f34d3` |
| parquet/official/1h/BNBUSDT.parquet | 79,317 | 5.5 MB | `167d17d6d99ab763e199dbb504664c511bd7a2686655555b92e41fea7c21c46a` |
| parquet/derived_from_1m/5m/BNBUSDT.parquet | 951,615 | 37.6 MB | `736a75b89410c562b17ec0564cda31d49af52b679795edc745eb6e476d9e277d` |
| parquet/derived_from_1m/15m/BNBUSDT.parquet | 317,211 | 15.0 MB | `13f263615c5de99b044019d93ea78c44b057bcf1e68068a7314f07cffff5a4b0` |
| parquet/derived_from_1m/30m/BNBUSDT.parquet | 158,613 | 8.5 MB | `ed873e9d4389764c568cb3e358e97767dca5db5dff90c1710bfd5aa9ff40ac5b` |
| parquet/derived_from_1m/1h/BNBUSDT.parquet | 79,317 | 4.7 MB | `e25ef9fd5d3b82c1db61e60d6662e64a1f932083a64a8d7199398971fa643495` |
| parquet/derived_from_1m/2h/BNBUSDT.parquet | 39,670 | 2.4 MB | `eeeb685c4ad4217420735a914d19e0f23cb4470638dd22510567a5fa24e9c3d0` |
| parquet/derived_from_1m/4h/BNBUSDT.parquet | 19,844 | 1.2 MB | `1c39ec57e03969ce1627cde3db114975f4d15c8788a1baac0811f27a992cfb4d` |
| parquet/derived_from_1m/6h/BNBUSDT.parquet | 13,234 | 0.8 MB | `267187febeb8000961846e89028e5c907a386b460f6e6d980c7e6a3f069b9abb` |
| parquet/derived_from_1m/8h/BNBUSDT.parquet | 9,927 | 0.6 MB | `7723c5d778e78a899f1518f0981ce00481cf07a838aa4d38aeac46d846ac2506` |
| parquet/derived_from_1m/12h/BNBUSDT.parquet | 6,619 | 0.4 MB | `bfbb42966fdc60540cd29bdb10f045076ee03df380a53a06780a6e1470fe08ef` |
| parquet/derived_from_1m/1d/BNBUSDT.parquet | 3,310 | 0.2 MB | `b55acb247f1796b0a7157731c2d7173154643ebb6201917cb527141958a2a341` |
| parquet/derived_from_1m/3d/BNBUSDT.parquet | 1,104 | 0.1 MB | `692dd1aa24c987e2985123be23e726ff4b5d1381929d9b505ed65c9bc373e13b` |
| parquet/derived_from_1m/1w/BNBUSDT.parquet | 473 | 0.0 MB | `ad760ec6c5138a312d91ed91b1fca4fd543a8d78279d34fe58d79db661e67d6b` |
| parquet/derived_from_1m/1M/BNBUSDT.parquet | 109 | 0.0 MB | `cc18d8b3732efa9bd3f98a8b44a76d161ada799f7f8c52472e23575b87fc9dbe` |
