import sqlite3, json
c = sqlite3.connect('C:/Users/wagne/.omniroute/storage.sqlite', timeout=30)
def kv(ns, k, v):
    n = c.execute("update key_value set value=? where namespace=? and key=?", (v, ns, k)).rowcount
    print(f"{ns}.{k} -> {v} ({n})")
kv('databaseSettings','semanticCacheEnabled','false')
kv('compression','enabled','false')
cav = json.loads(c.execute("select value from key_value where namespace='compression' and key='cavemanConfig'").fetchone()[0]); cav['enabled']=False
kv('compression','cavemanConfig',json.dumps(cav))
eng = json.loads(c.execute("select value from key_value where namespace='compression' and key='engines'").fetchone()[0])
for e in ('session-dedup','lite','caveman','rtk','ccr'):
    if e in eng: eng[e]['enabled']=False
kv('compression','engines',json.dumps(eng))
c.execute("update compression_combos set is_default=0")
bons = {'agy/gemini-3-flash','gemini/gemini-3-flash-preview','agy/gemini-3.8-flash-medium','groq/openai/gpt-oss-120b'}
row = c.execute("select id,data from combos where name='Engaja-Agente'").fetchone()
d = json.loads(row[1]); antes=[m['model'] for m in d['models']]
d['models'] = [m for m in d['models'] if m['model'] in bons]
d['config']['maxRetries'] = 3
c.execute("update combos set data=?, updated_at=datetime('now') where id=?", (json.dumps(d), row[0]))
print("Engaja-Agente antes:", antes); print("Engaja-Agente agora:", [m['model'] for m in d['models']])
c.commit(); c.close(); print("ok")
