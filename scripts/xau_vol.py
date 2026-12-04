import MetaTrader5 as mt5, datetime as dt, json, statistics, collections, sys
import datetime as _dt, sys as _sys
_FROM = _dt.datetime.strptime(_sys.argv[2], '%Y-%m-%d') if len(_sys.argv) > 2 else _dt.datetime(_dt.datetime.utcnow().year, 1, 1)
_TO = _dt.datetime.strptime(_sys.argv[3], '%Y-%m-%d') if len(_sys.argv) > 3 else _dt.datetime.utcnow().replace(hour=0, minute=0, second=0, microsecond=0)
ok = mt5.initialize()
if not ok:
    print('init failed', mt5.last_error()); sys.exit(1)
ai = mt5.account_info(); ti = mt5.terminal_info()
print('server', ai.server if ai else None, '| company', ti.company if ti else None)
cands = [s.name for s in (mt5.symbols_get('*XAU*') or [])]
print('symbols', cands[:10])
sym = next((s for s in cands if s.upper().startswith('XAUUSD')), None)
print('using', sym)
mt5.symbol_select(sym, True)
frm = _FROM; to = _TO
rates = mt5.copy_rates_range(sym, mt5.TIMEFRAME_M5, frm, to)
print('bars', 0 if rates is None else len(rates), mt5.last_error())
if rates is None or len(rates) == 0: sys.exit(1)
# server time offset: Exness server = GMT+0
info = mt5.symbol_info(sym)
print('digits', info.digits, 'point', info.point)
H = collections.defaultdict(list); W = collections.defaultdict(list); HS = collections.defaultdict(list)
for r in rates:
    t = dt.datetime.utcfromtimestamp(int(r['time']))
    rng = float(r['high']) - float(r['low'])
    H[t.hour].append(rng); W[t.weekday()].append(rng)
    HS[t.hour].append(int(r['spread']) * info.point)
first = dt.datetime.utcfromtimestamp(int(rates[0]['time'])); last = dt.datetime.utcfromtimestamp(int(rates[-1]['time']))
out = {'symbol': sym, 'server': ai.server if ai else '', 'from': str(first), 'to': str(last), 'bars': int(len(rates)),
       'hour_avg_range_usd': {h: round(statistics.mean(v), 3) for h, v in sorted(H.items())},
       'hour_median_range_usd': {h: round(statistics.median(v), 3) for h, v in sorted(H.items())},
       'hour_avg_spread_usd': {h: round(statistics.mean(v), 3) for h, v in sorted(HS.items())},
       'hour_bars': {h: len(v) for h, v in sorted(H.items())},
       'weekday_avg_range_usd': {d: round(statistics.mean(v), 3) for d, v in sorted(W.items())}}
# monthly average daily range (D1)
d1 = mt5.copy_rates_range(sym, mt5.TIMEFRAME_D1, frm, to)
M = collections.defaultdict(list)
for r in d1:
    t = dt.datetime.utcfromtimestamp(int(r['time'])); M[t.strftime('%Y-%m')].append(float(r['high']) - float(r['low']))
out['month_avg_daily_range_usd'] = {m: round(statistics.mean(v), 2) for m, v in sorted(M.items())}
out['month_days'] = {m: len(v) for m, v in sorted(M.items())}
json.dump(out, open(sys.argv[1], 'w'), indent=1)
print(json.dumps({k: out[k] for k in ('symbol', 'server', 'from', 'to', 'bars')}))
print('hour avg range', out['hour_avg_range_usd'])
print('month ADR', out['month_avg_daily_range_usd'])
mt5.shutdown()
