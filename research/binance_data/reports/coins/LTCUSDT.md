# LTCUSDT data quality report

Source: data.binance.vision spot klines (monthly files to 2026-10, daily files 2026-11-01..28).
Nothing was filled, shifted or corrected. Anomalies are flagged in the Parquet files.

## Raw input files

| Interval | Files | Bytes | Checksum mismatches |
|---|---|---|---|
| 1m | 135 | 184.9 MB | 0 |
| 1h | 135 | 3.9 MB | 0 |

Per-file SHA-256 (local and official) is in `manifest/download_manifest.csv`.

## Coverage and checks (official data)

| Check | 1m | 1h |
|---|---|---|
| Candles | 4,704,765 | 78,429 |
| First open | 2017-12-13T03:32:00.000Z | 2017-12-13T03:00:00.000Z |
| Last open | 2026-11-28T23:59:00.000Z | 2026-11-28T23:00:00.000Z |
| Expected grid slots | 4,712,908 | 78,549 |
| Empty grid slots | 9,344 | 163 |
| Coverage % (on-grid) | 99.80174 | 99.79249 |
| Gap events | 33 | 28 |
| Exact duplicates removed | 0 | 0 |
| Conflicting duplicates | 0 | 0 |
| Off-grid timestamps | 1,201 | 43 |
| Irregular duration | 16 | 14 |
| Invalid OHLCV | 0 | 0 |
| Zero-volume candles (info) | 18,249 | 4 |
| Null cells | 0 | 0 |
| Rows in milliseconds | 3,701,085 | 61,701 |
| Rows in microseconds (2025+) | 1,003,680 | 16,728 |
| Microsecond opens losing precision | 0 | 0 |
| Header rows skipped | 0 | 0 |

### Gaps in official 1h (every gap)

| After | Next | Missing slots | Kind |
|---|---|---|---|
| 2018-01-04T03:00:00.000Z | 2018-01-04T05:00:00.000Z | 1.0 | missing |
| 2018-02-08T00:00:00.000Z | 2018-02-09T09:28:16.812Z | 32.4713 | irregular |
| 2018-02-11T03:28:16.812Z | 2018-02-11T04:00:00.000Z | -0.4713 | irregular |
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
| 2017-12-18T10:00:00.000Z | 2017-12-18T10:14:00.000Z | 13.0 | missing |
| 2017-12-18T12:29:00.000Z | 2017-12-18T13:34:00.000Z | 64.0 | missing |
| 2018-01-04T03:00:00.000Z | 2018-01-04T05:06:00.000Z | 125.0 | missing |
| 2018-02-08T00:28:00.000Z | 2018-02-09T09:59:16.812Z | 2010.2802 | irregular |
| 2018-02-10T05:59:16.812Z | 2018-02-10T06:15:00.000Z | 14.7198 | irregular |
| 2018-02-11T03:59:00.000Z | 2018-02-11T04:35:00.000Z | 35.0 | missing |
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
| 2017-12-18T12:00:00.000Z | 2017-12-18T12:29:15.395Z | 1,755,396 | monthly/1h/LTCUSDT/LTCUSDT-1h-2017-12.zip |
| 2018-01-04T03:00:00.000Z | 2018-01-04T03:00:16.865Z | 16,866 | monthly/1h/LTCUSDT/LTCUSDT-1h-2018-01.zip |
| 2018-02-08T00:00:00.000Z | 2018-02-08T00:28:16.811Z | 1,696,812 | monthly/1h/LTCUSDT/LTCUSDT-1h-2018-02.zip |
| 2018-02-11T03:28:16.812Z | 2018-02-11T04:00:00.999Z | 1,904,188 | monthly/1h/LTCUSDT/LTCUSDT-1h-2018-02.zip |
| 2018-07-04T00:00:00.000Z | 2018-07-04T00:22:27.434Z | 1,347,435 | monthly/1h/LTCUSDT/LTCUSDT-1h-2018-07.zip |
| 2019-06-07T21:00:00.000Z | 2019-06-07T21:13:15.908Z | 795,909 | monthly/1h/LTCUSDT/LTCUSDT-1h-2019-06.zip |
| 2020-02-19T11:00:00.000Z | 2020-02-19T11:35:33.982Z | 2,133,983 | monthly/1h/LTCUSDT/LTCUSDT-1h-2020-02.zip |
| 2020-03-04T09:00:00.000Z | 2020-03-04T09:21:47.641Z | 1,307,642 | monthly/1h/LTCUSDT/LTCUSDT-1h-2020-03.zip |
| 2020-12-21T14:00:00.000Z | 2020-12-21T13:47:21.253Z | -758,746 | monthly/1h/LTCUSDT/LTCUSDT-1h-2020-12.zip |
| 2021-02-11T03:00:00.000Z | 2021-02-11T03:40:56.799Z | 2,456,800 | monthly/1h/LTCUSDT/LTCUSDT-1h-2021-02.zip |
| 2021-04-25T04:00:00.000Z | 2021-04-25T04:01:00.278Z | 60,279 | monthly/1h/LTCUSDT/LTCUSDT-1h-2021-04.zip |
| 2021-08-13T01:00:00.000Z | 2021-08-13T01:59:59.000Z | 3,599,001 | monthly/1h/LTCUSDT/LTCUSDT-1h-2021-08.zip |
| 2021-12-24T04:00:00.000Z | 2021-12-24T04:59:58.040Z | 3,598,041 | monthly/1h/LTCUSDT/LTCUSDT-1h-2021-12.zip |
| 2023-03-24T12:00:00.000Z | 2023-03-24T12:39:44.908Z | 2,384,909 | monthly/1h/LTCUSDT/LTCUSDT-1h-2023-03.zip |

## 1h rebuilt from 1m vs official 1h

- Official 1h candles: 78,429; rebuilt: 78,429; same timestamp: 78,386
- Only in official: 43; only in rebuilt: 43 (off-grid Feb 2018 candles cannot share a timestamp)
- **Exact match on all 9 fields: 78,206 hours**; any difference: 180 (of which in complete hours: 179)
- Compared exactly as decimals (8 dp), no tolerance.

| Field | Differences (complete hours) | Differences (incomplete hours) |
|---|---|---|
| open | 73 | 1 |
| high | 5 | 0 |
| low | 11 | 0 |
| close | 1 | 0 |
| volume | 106 | 0 |
| quote_volume | 106 | 0 |
| trades | 106 | 0 |
| taker_buy_base_volume | 98 | 0 |
| taker_buy_quote_volume | 98 | 0 |

Hours with a difference, by year: 2017: 18, 2018: 29, 2019: 33, 2020: 10, 2021: 86, 2022: 4

Full list: `reports/compare_1h/LTCUSDT_1h_mismatches.csv`.

## February 2018 timestamp anomaly

See `reports/SUMMARY.md` and `reports/feb2018_anomaly.json`.

## Derived datasets (built from official 1m)

| Timeframe | Candles | Incomplete buckets | Buckets with off-grid 1m |
|---|---|---|---|
| 5m | 940,962 | 16 | 241 |
| 15m | 313,659 | 18 | 81 |
| 30m | 156,836 | 22 | 41 |
| 1h | 78,429 | 31 | 21 |
| 2h | 39,226 | 39 | 11 |
| 4h | 19,622 | 49 | 6 |
| 6h | 13,086 | 42 | 4 |
| 8h | 9,816 | 42 | 3 |
| 12h | 6,545 | 36 | 3 |
| 1d | 3,273 | 33 | 2 |
| 3d | 1,092 | 31 | 2 |
| 1w | 468 | 28 | 1 |
| 1M | 108 | 25 | 1 |

## Output files

| File | Rows | Size | SHA-256 |
|---|---|---|---|
| parquet/official/1m/LTCUSDT.parquet | 4,704,765 | 194.8 MB | `9c473e9bde75890cb891994a104e7c59f05bb44f973315ce084129f1f694e044` |
| parquet/official/1h/LTCUSDT.parquet | 78,429 | 5.0 MB | `3175d348dbaef5376000ecb757a3dfce94f36356d5909c74d01d14abaf6b33a7` |
| parquet/derived_from_1m/5m/LTCUSDT.parquet | 940,962 | 36.2 MB | `2a978c1dda166d5fba965a453bae8956133eaf4f0c4c1dd280b3fe6a0424843c` |
| parquet/derived_from_1m/15m/LTCUSDT.parquet | 313,659 | 13.7 MB | `5125fc6bcf180ef9a1d4c8344a62e2deb89745be26496d90d4cf98af8ff90725` |
| parquet/derived_from_1m/30m/LTCUSDT.parquet | 156,836 | 7.9 MB | `29f89057ddb47e60c88d5b27ffbdcef0f990b035f531652bae8537e0309f25a4` |
| parquet/derived_from_1m/1h/LTCUSDT.parquet | 78,429 | 4.2 MB | `36c2400a22b04669aabda7bfcf6260a4140bf2ae2a655aa95d939e40035d0c37` |
| parquet/derived_from_1m/2h/LTCUSDT.parquet | 39,226 | 2.2 MB | `1b91ecf6ca464f2f809c7dc5d517b98a2dd2b3fc11e5e0d07bf890a364967fec` |
| parquet/derived_from_1m/4h/LTCUSDT.parquet | 19,622 | 1.2 MB | `e755b85d57d7d17a4f53338a26a74e5aa3fe15705d86ccf438938e5986dc796a` |
| parquet/derived_from_1m/6h/LTCUSDT.parquet | 13,086 | 0.8 MB | `941e9c90a0e6222b4a11ec7dd3c1eae1fb219218106998374697197026eb1f7b` |
| parquet/derived_from_1m/8h/LTCUSDT.parquet | 9,816 | 0.6 MB | `6caa2b6f07e2e53f732779ae28495dfcc1495222a54ca70f2fe847e4325c1f84` |
| parquet/derived_from_1m/12h/LTCUSDT.parquet | 6,545 | 0.4 MB | `116eac568c7619fa96af55ab16ccf21891646f0b8ba2c92ca3ad8245e6b4e097` |
| parquet/derived_from_1m/1d/LTCUSDT.parquet | 3,273 | 0.2 MB | `a873c25340a8ea8cef3e5a079f781dc231cb0c35ebb77f30274ad07752e56619` |
| parquet/derived_from_1m/3d/LTCUSDT.parquet | 1,092 | 0.1 MB | `8b2ae7059329bfef5584a3268be27ad4db3c1021845d9fb204afb8754bcb317d` |
| parquet/derived_from_1m/1w/LTCUSDT.parquet | 468 | 0.0 MB | `f85f650249a54a22ba1683e878c76fa61f3c4cd299a5e4b915264fb26847a2eb` |
| parquet/derived_from_1m/1M/LTCUSDT.parquet | 108 | 0.0 MB | `1f931871447c84629a84f612327f2a22aa981264d211f562d276490a2aa37607` |
