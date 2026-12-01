import sqlite3
c = sqlite3.connect('file:C:/Users/wagne/.omniroute/storage.sqlite?mode=ro', uri=True)
for r in c.execute("select timestamp, path, requested_model, combo_name, provider, model, status, tokens_in, substr(coalesce(error_summary,''),1,120), api_key_name from call_logs where timestamp between '2026-11-12T18:50' and '2026-11-13T12:00' and model!='connection-test' order by timestamp"):
    print(r)
