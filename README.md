# XAUUSD volatility by GMT hour (2026 data)

How much does gold (XAUUSD) move in each hour of the trading day, and what does the spread cost at that hour? This repository holds the numbers, measured on every five-minute candle of 2026, plus the scripts that pulled them from MetaTrader 5.

- **Period:** 5 January to 18 November 2026
- **Bars:** 62,079 XAUUSD M5 candles
- **Source:** MetaTrader 5 real-account server (Exness-MT5Real32, server time = GMT)
- **Measure:** high minus low of each M5 candle, in US dollars per ounce, grouped by the GMT hour the candle opened in

The write-up with charts and trading notes is here: [XAUUSD volatility by hour (2026 data)](https://goldscalpers.com/blog/xauusd-volatility-by-hour).

## Key findings

1. **The busiest hours are 13:00 and 14:00 GMT.** An average M5 candle moved $9.12 and $9.32. This is the London afternoon running into the New York open, when US data such as CPI and payrolls is released.
2. **The quietest hours are 04:00 and 20:00 GMT** ($4.08 and $4.37 per candle), followed by 10:00 GMT ($4.94).
3. **01:00 GMT is busier than people expect** ($8.57), the third-largest hour of the day.
4. **The spread hardly changes during the day** ($0.173 to $0.177 from 00:00 to 20:00 GMT). So the cost relative to the move doubles in quiet hours: the spread is 1.9% of an average candle at 14:00 GMT and 4.3% at 04:00 GMT.
5. **The widest spread is at 22:00 GMT ($0.193) and 23:00 GMT ($0.181)**, just after the daily break, when candles are also small.
6. **Volatility changed a lot through the year.** The average daily range was $164.73 in March and $61.51 in October, so fixed stops and targets that suited one month did not suit another.

## Files

| File | Contents |
|---|---|
| [`data/xauusd_m5_by_gmt_hour_2026.csv`](data/xauusd_m5_by_gmt_hour_2026.csv) | Average and median M5 range, average spread and bar count for each GMT hour |
| [`data/xauusd_m5_by_weekday_2026.csv`](data/xauusd_m5_by_weekday_2026.csv) | Average M5 range by weekday |
| [`data/xauusd_avg_daily_range_by_month_2026.csv`](data/xauusd_avg_daily_range_by_month_2026.csv) | Average daily (D1) high-low range by month |
| [`data/forex_pairs_2026.csv`](data/forex_pairs_2026.csv) | Daily range, spread, spread as % of daily range and busiest GMT hours for 9 major forex pairs and gold (5 Jan to 20 Nov 2026) |
| [`data/*_raw.json`](data) | The unedited script output the CSVs were built from |
| [`scripts/xau_vol.py`](scripts/xau_vol.py) | Pulls the XAUUSD hourly, weekday and monthly figures |
| [`scripts/pairs.py`](scripts/pairs.py) | Pulls the forex pair comparison |

## By GMT hour

| GMT hour | Avg M5 range ($) | Median M5 range ($) | Avg spread ($) |
|---|---|---|---|
| 00:00 | 6.82 | 5.45 | 0.177 |
| 01:00 | 8.57 | 6.82 | 0.177 |
| 02:00 | 6.42 | 5.16 | 0.176 |
| 03:00 | 4.97 | 3.96 | 0.175 |
| 04:00 | 4.08 | 3.32 | 0.175 |
| 05:00 | 5.91 | 4.77 | 0.175 |
| 06:00 | 6.03 | 4.78 | 0.175 |
| 07:00 | 5.63 | 4.64 | 0.175 |
| 08:00 | 5.75 | 4.64 | 0.174 |
| 09:00 | 5.27 | 4.17 | 0.175 |
| 10:00 | 4.94 | 3.90 | 0.175 |
| 11:00 | 5.55 | 4.21 | 0.174 |
| 12:00 | 7.15 | 5.66 | 0.175 |
| 13:00 | 9.12 | 7.49 | 0.175 |
| 14:00 | 9.32 | 7.64 | 0.175 |
| 15:00 | 8.21 | 6.28 | 0.175 |
| 16:00 | 6.42 | 4.78 | 0.174 |
| 17:00 | 5.67 | 4.24 | 0.174 |
| 18:00 | 5.77 | 3.98 | 0.173 |
| 19:00 | 5.27 | 3.84 | 0.174 |
| 20:00 | 4.37 | 2.98 | 0.175 |
| 21:00 | 5.37 | 3.59 | 0.156 |
| 22:00 | 4.63 | 3.25 | 0.193 |
| 23:00 | 5.46 | 3.82 | 0.181 |

Most brokers show MT5 server time as GMT+2 (winter) or GMT+3 (summer). Add two or three hours to read these on such a chart.

## Method and limits

- One broker's price feed and spread. Other brokers' spreads differ, but the shape of the day (which hours are busy) is the same market for everyone.
- The 21:00 and 22:00 GMT rows have fewer bars (660 and 2,023 against about 2,700 for other hours) because the daily trading break falls in them and moves with US daylight saving time.
- The Sunday weekday row covers only the few hours after the weekly open.
- November 2026 is a partial month (1 to 17 November, 18 trading days).
- The MT5 bar spread is the spread recorded for that bar, not the widest spread inside it, so news spikes are understated.
- Past volatility does not predict future returns. This is a description of 2026, not trading advice.

## Reproduce it

You need Python 3, the `MetaTrader5` package (`pip install MetaTrader5`) and a running, logged-in MT5 terminal on Windows.

```
python scripts/xau_vol.py data/xauusd_2026_raw.json 2026-01-05
python scripts/pairs.py data/forex_pairs_2026_raw.json 2026-01-05
```

An optional third argument sets the end date (default: today). `xau_vol.py` assumes a broker whose server time is GMT; change the hour grouping if yours is not.

## Licence and citation

- **Data** (`data/`): [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). You may reuse it anywhere, including commercially, if you credit "Gold Scalpers, goldscalpers.com" with a link to the [original study](https://goldscalpers.com/blog/xauusd-volatility-by-hour).
- **Code** (`scripts/`): MIT, see [LICENSE](LICENSE).

Maintained by the team behind [Gold Scalpers](https://goldscalpers.com/). The figures here match the published study and are refreshed with it; open an issue if you spot an error.
