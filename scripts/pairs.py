import MetaTrader5 as mt5, datetime as dt, json, statistics, collections, sys
import datetime as _dt, sys as _sys
_FROM = _dt.datetime.strptime(_sys.argv[2], '%Y-%m-%d') if len(_sys.argv) > 2 else _dt.datetime(_dt.datetime.utcnow().year, 1, 1)
_TO = _dt.datetime.strptime(_sys.argv[3], '%Y-%m-%d') if len(_sys.argv) > 3 else _dt.datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
if not mt5.initialize():
    print('init failed', mt5.last_error()); sys.exit(1)
ai = mt5.account_info()
want = ['EURUSD', 'GBPUSD', 'USDJPY', 'GBPJPY', 'AUDUSD', 'USDCAD', 'EURJPY', 'USDCHF', 'NZDUSD', 'XAUUSD']
frm = _FROM; to = _TO
out = {'server': ai.server if ai else '', 'from': frm.strftime('%Y-%m-%d'), 'to': (to - dt.timedelta(days=1)).strftime('%Y-%m-%d'), 'pairs': {}}
for base in want:
    names = [s.name for s in (mt5.symbols_get(base + '*') or []) if s.name.upper().startswith(base)]
    sym = base if base in names else (names[0] if names else None)
    if not sym: print('missing', base); continue
    mt5.symbol_select(sym, True)
    info = mt5.symbol_info(sym)
    pip = 0.1 if base == 'XAUUSD' else (0.01 if base.endswith('JPY') else 0.0001)
    d1 = mt5.copy_rates_range(sym, mt5.TIMEFRAME_D1, frm, to)
    m5 = mt5.copy_rates_range(sym, mt5.TIMEFRAME_M5, frm, to)
    if d1 is None or m5 is None or len(d1) == 0:
        print('no data', sym, mt5.last_error()); continue
    days = [r for r in d1 if dt.datetime.utcfromtimestamp(int(r['time'])).weekday() < 5]
    adr = statistics.mean((float(r['high']) - float(r['low'])) / pip for r in days)
    spread = statistics.mean(int(r['spread']) * info.point / pip for r in m5)
    spread_med = statistics.median(int(r['spread']) * info.point / pip for r in m5)
    H = collections.defaultdict(list)
    for r in m5:
        H[dt.datetime.utcfromtimestamp(int(r['time'])).hour].append((float(r['high']) - float(r['low'])) / pip)
    hours = {h: statistics.mean(v) for h, v in H.items() if len(v) > 500}
    best = sorted(hours, key=hours.get, reverse=True)[:3]
    first = float(d1[0]['open']); last = float(d1[-1]['close'])
    out['pairs'][base] = {'symbol': sym, 'pip': pip, 'days': len(days), 'm5_bars': int(len(m5)),
                          'avg_daily_range_pips': round(adr, 1), 'avg_spread_pips': round(spread, 2), 'median_spread_pips': round(spread_med, 2),
                          'spread_pct_of_adr': round(100 * spread / adr, 2), 'busiest_hours_gmt': sorted(best),
                          'busiest_hour_avg_m5_range_pips': round(hours[best[0]], 1), 'price_change_pct': round(100 * (last - first) / first, 1)}
    print(base, out['pairs'][base])
json.dump(out, open(sys.argv[1], 'w'), indent=1)
mt5.shutdown()
