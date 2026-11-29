# BTCUSDT data quality report

Source: data.binance.vision spot klines (monthly files to 2026-10, daily files 2026-11-01..28).
Nothing was filled, shifted or corrected. Anomalies are flagged in the Parquet files.

## Raw input files

| Interval | Files | Bytes | Checksum mismatches |
|---|---|---|---|
| 1m | 139 | 239.0 MB | 0 |
| 1h | 139 | 4.8 MB | 0 |

Per-file SHA-256 (local and official) is in `manifest/download_manifest.csv`.

## Coverage and checks (official data)

| Check | 1m | 1h |
|---|---|---|
| Candles | 4,874,239 | 81,253 |
| First open | 2017-08-17T04:00:00.000Z | 2017-08-17T04:00:00.000Z |
| Last open | 2026-11-28T23:59:00.000Z | 2026-11-28T23:00:00.000Z |
| Expected grid slots | 4,882,800 | 81,380 |
| Empty grid slots | 30,163 | 170 |
| Coverage % (on-grid) | 99.38226 | 99.7911 |
| Gap events | 35 | 29 |
| Exact duplicates removed | 0 | 0 |
| Conflicting duplicates | 0 | 0 |
| Off-grid timestamps | 21,602 | 43 |
| Irregular duration | 18 | 15 |
| Invalid OHLCV | 0 | 0 |
| Zero-volume candles (info) | 24,003 | 4 |
| Null cells | 0 | 0 |
| Rows in milliseconds | 3,870,559 | 64,525 |
| Rows in microseconds (2025+) | 1,003,680 | 16,728 |
| Microsecond opens losing precision | 0 | 0 |
| Header rows skipped | 0 | 0 |

### Gaps in official 1h (every gap)

| After | Next | Missing slots | Kind |
|---|---|---|---|
| 2017-09-06T15:00:00.000Z | 2017-09-06T23:00:00.000Z | 7.0 | missing |
| 2018-01-04T03:00:00.000Z | 2018-01-04T05:00:00.000Z | 1.0 | missing |
| 2018-02-08T00:00:00.000Z | 2018-02-09T09:28:14.789Z | 32.4708 | irregular |
| 2018-02-11T03:28:14.789Z | 2018-02-11T04:00:00.000Z | -0.4708 | irregular |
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
| 2017-12-04T06:00:00.000Z | 2017-12-04T06:00:20.799Z | -0.6533 | irregular |
| 2017-12-18T10:00:20.799Z | 2017-12-18T10:14:00.000Z | 12.6533 | irregular |
| 2017-12-18T12:29:00.000Z | 2017-12-18T13:34:00.000Z | 64.0 | missing |
| 2018-01-04T03:00:00.000Z | 2018-01-04T05:06:00.000Z | 125.0 | missing |
| 2018-02-08T00:28:00.000Z | 2018-02-09T09:59:14.789Z | 2010.2465 | irregular |
| 2018-02-10T05:59:14.789Z | 2018-02-10T06:15:00.000Z | 14.7535 | irregular |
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
| 2020-12-21T14:09:00.000Z | 2020-12-21T18:00:00.000Z | 230.0 | missing |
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
| 2017-09-06T15:00:00.000Z | 2017-09-06T16:00:00.000Z | 3,600,001 | monthly/1h/BTCUSDT/BTCUSDT-1h-2017-09.zip |
| 2017-12-18T12:00:00.000Z | 2017-12-18T12:29:13.419Z | 1,753,420 | monthly/1h/BTCUSDT/BTCUSDT-1h-2017-12.zip |
| 2018-01-04T03:00:00.000Z | 2018-01-04T03:00:14.838Z | 14,839 | monthly/1h/BTCUSDT/BTCUSDT-1h-2018-01.zip |
| 2018-02-08T00:00:00.000Z | 2018-02-08T00:28:14.788Z | 1,694,789 | monthly/1h/BTCUSDT/BTCUSDT-1h-2018-02.zip |
| 2018-02-11T03:28:14.789Z | 2018-02-11T04:00:00.999Z | 1,906,211 | monthly/1h/BTCUSDT/BTCUSDT-1h-2018-02.zip |
| 2018-07-04T00:00:00.000Z | 2018-07-04T00:22:25.551Z | 1,345,552 | monthly/1h/BTCUSDT/BTCUSDT-1h-2018-07.zip |
| 2019-06-07T21:00:00.000Z | 2019-06-07T21:13:13.524Z | 793,525 | monthly/1h/BTCUSDT/BTCUSDT-1h-2019-06.zip |
| 2020-02-19T11:00:00.000Z | 2020-02-19T11:35:32.286Z | 2,132,287 | monthly/1h/BTCUSDT/BTCUSDT-1h-2020-02.zip |
| 2020-03-04T09:00:00.000Z | 2020-03-04T09:21:46.694Z | 1,306,695 | monthly/1h/BTCUSDT/BTCUSDT-1h-2020-03.zip |
| 2020-12-21T14:00:00.000Z | 2020-12-21T13:47:20.521Z | -759,478 | monthly/1h/BTCUSDT/BTCUSDT-1h-2020-12.zip |
| 2021-02-11T03:00:00.000Z | 2021-02-11T03:40:54.773Z | 2,454,774 | monthly/1h/BTCUSDT/BTCUSDT-1h-2021-02.zip |
| 2021-04-25T04:00:00.000Z | 2021-04-25T04:00:58.146Z | 58,147 | monthly/1h/BTCUSDT/BTCUSDT-1h-2021-04.zip |
| 2021-08-13T01:00:00.000Z | 2021-08-13T01:59:59.000Z | 3,599,001 | monthly/1h/BTCUSDT/BTCUSDT-1h-2021-08.zip |
| 2021-12-24T04:00:00.000Z | 2021-12-24T04:59:54.362Z | 3,594,363 | monthly/1h/BTCUSDT/BTCUSDT-1h-2021-12.zip |
| 2023-03-24T12:00:00.000Z | 2023-03-24T12:39:41.646Z | 2,381,647 | monthly/1h/BTCUSDT/BTCUSDT-1h-2023-03.zip |

## 1h rebuilt from 1m vs official 1h

- Official 1h candles: 81,253; rebuilt: 81,253; same timestamp: 81,210
- Only in official: 43; only in rebuilt: 43 (off-grid Feb 2018 candles cannot share a timestamp)
- **Exact match on all 9 fields: 80,510 hours**; any difference: 700 (of which in complete hours: 697)
- Compared exactly as decimals (8 dp), no tolerance.

| Field | Differences (complete hours) | Differences (incomplete hours) |
|---|---|---|
| open | 614 | 2 |
| high | 64 | 0 |
| low | 75 | 1 |
| close | 286 | 0 |
| volume | 381 | 3 |
| quote_volume | 381 | 3 |
| trades | 372 | 3 |
| taker_buy_base_volume | 374 | 3 |
| taker_buy_quote_volume | 374 | 3 |

Hours with a difference, by year: 2017: 657, 2018: 20, 2019: 1, 2020: 3, 2021: 13, 2022: 6

Full list: `reports/compare_1h/BTCUSDT_1h_mismatches.csv`.

## February 2018 timestamp anomaly

See `reports/SUMMARY.md` and `reports/feb2018_anomaly.json`.

## Derived datasets (built from official 1m)

| Timeframe | Candles | Incomplete buckets | Buckets with off-grid 1m |
|---|---|---|---|
| 5m | 974,857 | 16 | 4,322 |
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
| parquet/official/1m/BTCUSDT.parquet | 4,874,239 | 257.2 MB | `b5e526b8579c3bc99dd4bbdd5526bdc0669920ce1adf436c6181302008aefc89` |
| parquet/official/1h/BTCUSDT.parquet | 81,253 | 6.4 MB | `3e87e9bf10f88ba5621c54285c2f929b1d7bbdc1d9dbc0025eb41f26137f1976` |
| parquet/derived_from_1m/5m/BTCUSDT.parquet | 974,857 | 46.6 MB | `56215935eba2bdeef17fea1e67014cd2b2e2ed8e5bbdb9762ef6fc82a84f3d67` |
| parquet/derived_from_1m/15m/BTCUSDT.parquet | 324,958 | 17.6 MB | `718c204026324ecb1cc45aaa4c0f8719b5ebba1acc54dd99ea93b4b23b80de0f` |
| parquet/derived_from_1m/30m/BTCUSDT.parquet | 162,486 | 10.3 MB | `5ca35a0f209ca930830746f2f5caba4c8dfc344c6a5d76a7c866a0153dc4d811` |
| parquet/derived_from_1m/1h/BTCUSDT.parquet | 81,253 | 5.5 MB | `83eb6c9415e5f1595e160767947ad392afabd05b8d56b04d1f3513a229c40843` |
| parquet/derived_from_1m/2h/BTCUSDT.parquet | 40,638 | 2.8 MB | `92a44d2f79b295b8c6c0c81202cad524d6b2b4d9dfc06d4343df68082970ea28` |
| parquet/derived_from_1m/4h/BTCUSDT.parquet | 20,328 | 1.4 MB | `2f4a94a1c54e06392bc01ca50a5299f84cfc2263c1029fd001cf36ef4ef951bd` |
| parquet/derived_from_1m/6h/BTCUSDT.parquet | 13,558 | 1.0 MB | `eccd5a198e5f2c77193524046e79d84af2f924a76b4fb43369207817a92a58b4` |
| parquet/derived_from_1m/8h/BTCUSDT.parquet | 10,170 | 0.7 MB | `e8608855cc06aa71ee8ec79c075d8da33305fe7736622eaaf0132dda1d40f17d` |
| parquet/derived_from_1m/12h/BTCUSDT.parquet | 6,781 | 0.5 MB | `f2f792bfada843a3db28314a3eff27b03e6694a2b406c69542679d81896f03c1` |
| parquet/derived_from_1m/1d/BTCUSDT.parquet | 3,391 | 0.2 MB | `5fc55df6d62bb7162034a1d6c95f7e09b4cc982ef33e4109c6b454a6a56694e4` |
| parquet/derived_from_1m/3d/BTCUSDT.parquet | 1,131 | 0.1 MB | `277576f233f43220248dc249c614b7bcbc670e16a3af7c85be8388ca8ff6a4a2` |
| parquet/derived_from_1m/1w/BTCUSDT.parquet | 485 | 0.0 MB | `d2ffb2f33c8e01563455bdd6ec25a5ed34c28be6420b8c0bd8136e3779c3daa5` |
| parquet/derived_from_1m/1M/BTCUSDT.parquet | 112 | 0.0 MB | `0b2ed2dd96ee8ff42e1a02b653039722dbe72ff3fe44aef1603048f3cc82b2c5` |
