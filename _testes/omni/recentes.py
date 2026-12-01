import sqlite3, datetime
c = sqlite3.connect('file:C:/Users/wagne/.omniroute/storage.sqlite?mode=ro', uri=True)
desde = (datetime.datetime.utcnow() - datetime.timedelta(minutes=30)).strftime('%Y-%m-%dT%H:%M')
rows = list(c.execute("select timestamp, path, combo_name, model, status, tokens_in, api_key_name, substr(coalesce(error_summary,''),1,100) from call_logs where timestamp >= ? and path like '/v1/%' order by timestamp", (desde,)))
print('pedidos nos ultimos 30 min:', len(rows))
for r in rows: print(r)
