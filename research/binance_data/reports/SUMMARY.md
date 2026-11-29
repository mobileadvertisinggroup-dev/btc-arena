# Binance spot data: summary report

10 coins, 1m and 1h, from listing to 2026-11-28 23:59 UTC. Raw files verified against official SHA-256 checksums.

## Per coin

| Coin | 1m candles | 1m empty slots | 1h candles | 1h empty slots | Off-grid 1h | Invalid OHLCV | Duplicates | 1h exact-match % |
|---|---|---|---|---|---|---|---|---|
| BTCUSDT | 4,874,239 | 30,163 | 81,253 | 170 | 43 | 0 | 0 | 99.14% |
| ETHUSDT | 4,874,238 | 30,164 | 81,253 | 170 | 43 | 0 | 0 | 98.96% |
| BNBUSDT | 4,758,024 | 29,744 | 79,317 | 163 | 43 | 0 | 0 | 99.17% |
| SOLUSDT | 3,311,655 | 1,425 | 55,199 | 19 | 0 | 0 | 0 | 99.56% |
| XRPUSDT | 4,502,268 | 5,881 | 75,049 | 87 | 0 | 0 | 0 | 99.91% |
| DOGEUSDT | 3,889,971 | 3,069 | 64,841 | 43 | 0 | 0 | 0 | 92.84% |
| ADAUSDT | 4,526,996 | 5,882 | 75,461 | 87 | 0 | 0 | 0 | 99.51% |
| TRXUSDT | 4,447,348 | 5,882 | 74,134 | 87 | 0 | 0 | 0 | 99.87% |
| LINKUSDT | 4,133,870 | 4,090 | 68,907 | 59 | 0 | 0 | 0 | 97.91% |
| LTCUSDT | 4,704,765 | 9,344 | 78,429 | 163 | 43 | 0 | 0 | 99.77% |

## February 2018 anomaly (BTC, ETH, BNB, LTC)

| Coin | Last normal candle closes | Trading resumes (1h) | 1h offset | 1h back on grid | 1m back on grid |
|---|---|---|---|---|---|
| BTCUSDT | 2018-02-08T00:28:14.788Z | 2018-02-09T09:28:14.789Z | +1694.789 s | 2018-02-11T04:00:00.000Z | 2018-02-10T06:15:00.000Z |
| ETHUSDT | 2018-02-08T00:28:14.799Z | 2018-02-09T09:28:14.800Z | +1694.800 s | 2018-02-11T04:00:00.000Z | 2018-02-10T06:15:00.000Z |
| BNBUSDT | 2018-02-08T00:28:15.786Z | 2018-02-09T09:28:15.787Z | +1695.787 s | 2018-02-11T04:00:00.000Z | 2018-02-10T06:15:00.000Z |
| LTCUSDT | 2018-02-08T00:28:16.811Z | 2018-02-09T09:28:16.812Z | +1696.812 s | 2018-02-11T04:00:00.000Z | 2018-02-10T06:15:00.000Z |

**The 172 anomalous hourly candles = 43 off-grid 1h candles x 4 coins (BTC, ETH, BNB, LTC).**
Each coin has 43 hourly candles opening at HH:28:1x.xxx from 2018-02-09 09:28 to 2018-02-11 03:28 UTC,
all in the official `<SYM>-1h-2018-02.zip`. They are kept as published and flagged `is_misaligned`.

Related: Dec 4-18 2017, 20,401 one-minute candles per coin (BTC, ETH, BNB) open about 20.8 s off the minute grid.

Every irregular candle (timestamps only): `reports/feb2018_anomaly_timestamps.json`.
1m vs 1h discrepancy statistics: `reports/discrepancy_1m_vs_1h.md`.

