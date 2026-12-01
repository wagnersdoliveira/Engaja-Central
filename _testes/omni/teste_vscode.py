import json, urllib.request, time
cfg = json.load(open('E:/Engaja-Central/.claude/settings.local.json', encoding='utf-8-sig'))
env = cfg.get('env', {})
print('base:', env.get('ANTHROPIC_BASE_URL'), '| modelo:', env.get('ANTHROPIC_MODEL'), '| token presente:', bool(env.get('ANTHROPIC_AUTH_TOKEN')))
body = json.dumps({"model": env.get('ANTHROPIC_MODEL','Engaja-Agente'), "max_tokens": 50, "messages": [{"role":"user","content":"Responda apenas: ok"}]}).encode()
req = urllib.request.Request(env['ANTHROPIC_BASE_URL'].rstrip('/') + '/v1/messages', data=body, method='POST',
      headers={'content-type':'application/json','anthropic-version':'2023-06-01','authorization':'Bearer '+env.get('ANTHROPIC_AUTH_TOKEN',''),'x-api-key':env.get('ANTHROPIC_AUTH_TOKEN','')})
t=time.time()
try:
    r = urllib.request.urlopen(req, timeout=90); d = json.loads(r.read())
    print('HTTP', r.status, f'{time.time()-t:.1f}s', '| resposta:', [c.get('text') for c in d.get('content',[]) if c.get('type')=='text'])
except urllib.error.HTTPError as e:
    print('HTTP', e.code, e.read()[:300])
except Exception as e:
    print('ERRO', e)
