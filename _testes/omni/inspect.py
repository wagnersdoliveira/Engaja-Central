import sqlite3, json, re, sys
c = sqlite3.connect('file:C:/Users/wagne/.omniroute/storage.sqlite?mode=ro', uri=True)
tabs = [r[0] for r in c.execute("select name from sqlite_master where type='table'")]
print("TABELAS:", tabs)
for t in tabs:
    n = c.execute(f'select count(*) from "{t}"').fetchone()[0]
    cols = [r[1] for r in c.execute(f'pragma table_info("{t}")')]
    print(f"- {t} ({n}): {cols}")
