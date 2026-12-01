import sqlite3, json
c = sqlite3.connect('file:C:/Users/wagne/.omniroute/storage.sqlite?mode=ro', uri=True)
c.row_factory = sqlite3.Row
print("=== COMBOS")
for r in c.execute("select name,data,system_message,tool_filter_regex,context_cache_protection from combos order by sort_order"):
    d = json.loads(r['data'] or '{}')
    print("#", r['name'], "| system_message:", (r['system_message'] or '')[:120].replace('\n',' '), "| tool_filter:", r['tool_filter_regex'])
    print(json.dumps(d, ensure_ascii=False)[:1500])
print("\n=== CONEXOES")
for r in c.execute("select provider,name,auth_type,is_active,test_status,priority,default_model,last_error_type,substr(last_error,1,90) le,rate_limited_until from provider_connections order by provider"):
    print(dict(r))
print("\n=== COMPRESSAO")
for r in c.execute("select name,pipeline,output_mode,output_mode_intensity,is_default from compression_combos"):
    print(dict(r))
print("\n=== ULTIMOS 7 DIAS por modelo (call_logs)")
for r in c.execute("""select coalesce(combo_name,'-') combo, provider, model, count(*) n, sum(status>=400) erros, round(avg(tokens_in)) tin, round(avg(tokens_out)) tout
 from call_logs where timestamp >= datetime('now','-7 day') group by 1,2,3 order by n desc limit 25"""):
    print(dict(r))
print("\n=== kv settings (compress/strategy)")
for r in c.execute("select namespace,key,substr(value,1,160) v from key_value where key like '%compress%' or key like '%strategy%' or key like '%caveman%' or namespace like '%setting%' limit 40"):
    print(dict(r))
