import json, shutil, re, datetime
m = 'C:/Users/wagne/.vscode-server/data/Machine/settings.json'
shutil.copy(m, m + '.bak-' + datetime.datetime.now().strftime('%Y%m%d-%H%M'))
raw = open(m, encoding='utf-8-sig').read()
try: s = json.loads(raw) if raw.strip() else {}
except Exception:
    s = json.loads(re.sub(r'(?m)^\s*//.*$', '', raw))
env = json.load(open('E:/Engaja-Central/.claude/settings.local.json', encoding='utf-8-sig'))['env']
s['claudeCode.environmentVariables'] = [{'name': k, 'value': v} for k, v in env.items()]
s['claudeCode.disableLoginPrompt'] = True
s['claudeCode.initialPermissionMode'] = 'acceptEdits'
json.dump(s, open(m, 'w', encoding='utf-8'), indent=2, ensure_ascii=False)
print('ok | variaveis:', [k for k in env], '| outras chaves preservadas:', [k for k in s if not k.startswith('claudeCode.')])
