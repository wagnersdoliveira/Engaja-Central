import sqlite3
c = sqlite3.connect('file:C:/Users/wagne/.omniroute/storage.sqlite?mode=ro', uri=True)
for ns,k,v in c.execute("select namespace,key,substr(value,1,300) from key_value where namespace in ('compression','settings','contextEngineering','cache','semanticCache') or key like '%cache%' or key like '%ompress%' or key like '%caveman%' or key like '%rtk%' order by namespace,key"):
    if any(s in (k+ns).lower() for s in ['compress','cache','caveman','rtk','context','dedup']):
        print(ns,'|',k,'|',v)
