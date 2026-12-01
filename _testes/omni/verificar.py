import sqlite3, json
c = sqlite3.connect('file:C:/Users/wagne/.omniroute/storage.sqlite?mode=ro', uri=True)
g = lambda ns,k: c.execute("select value from key_value where namespace=? and key=?",(ns,k)).fetchone()[0]
print("semanticCache:", g('databaseSettings','semanticCacheEnabled'), "| compression:", g('compression','enabled'), "| caveman:", json.loads(g('compression','cavemanConfig'))['enabled'])
d = json.loads(c.execute("select data from combos where name='Engaja-Agente'").fetchone()[0])
print("Engaja-Agente:", [m['model'] for m in d['models']])
print("compressoes ultimos 10 min:", c.execute("select count(*) from compression_analytics where timestamp >= datetime('now','-10 minutes')").fetchone()[0])
for r in c.execute("select timestamp, combo_name, provider, model, status from call_logs where combo_name is not null order by id desc limit 5"): print(r)
