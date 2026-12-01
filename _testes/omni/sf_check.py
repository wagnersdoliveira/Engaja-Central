import re,glob,os,sys
root=sys.argv[1]
loc=open(os.path.join(root,'src/locales/pt-BR.js'),encoding='utf-8').read()
keys=set()
for m in re.finditer(r"^\s*(['\"])(.*?)(?<!\\)\1\s*:", loc, re.M): keys.add(m.group(2).replace("\\'","'"))
miss=[]
for p in glob.glob(os.path.join(root,'src','**','*.js*'),recursive=True):
    if '.test.' in p or '/locales/' in p.replace('\\','/'): continue
    s=open(p,encoding='utf-8').read()
    for m in re.finditer(r"\bt\((['\"])(.*?)(?<!\\)\1", s):
        k=m.group(2).replace("\\'","'")
        if 'Smart Fitness' in k and k not in keys: miss.append((os.path.relpath(p,root),k[:90]))
print('chaves com Smart Fitness sem traducao pt-BR:',len(miss))
for x in miss[:15]: print(' ',x)
