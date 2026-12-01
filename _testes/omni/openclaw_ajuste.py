import json, shutil
p = 'C:/Users/wagne/.openclaw/openclaw.json'
shutil.copy(p, p + '.bak-claude-20261110')
d = json.load(open(p, encoding='utf-8'))
d['agents']['defaults']['model']['primary'] = 'engaja/Engaja-Agente'
for m in d['models']['providers']['engaja']['models']:
    m['maxTokens'] = 16384
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('primary:', d['agents']['defaults']['model']['primary'], '| maxTokens:', [m['maxTokens'] for m in d['models']['providers']['engaja']['models']])
