import sqlite3
c = sqlite3.connect('file:C:/Users/wagne/.omniroute/storage.sqlite?mode=ro', uri=True)
print("=== ultimas 15 chamadas (combos)")
for r in c.execute("select timestamp, combo_name, provider, model, status, substr(coalesce(error_summary,''),1,110) from call_logs where model!='connection-test' order by timestamp desc limit 15"):
    print(r)
print("=== conexoes com erro / limite")
for r in c.execute("select provider,name,is_active,test_status,rate_limited_until,substr(coalesce(last_error,''),1,90),last_error_at from provider_connections where is_active=1 and (last_error is not null or rate_limited_until is not null) order by last_error_at desc"):
    print(r)
