import re, os, sys, glob
root = sys.argv[1]
skip_line = re.compile(r'DuarteSantos8/openGym|Documents/openGym|AUTO_BACKUP_DIR|openGym-|openGym/|\.test\.')
skip_files = {'src/lib/import-csv.js', 'src/lib/update.js', 'src/lib/mobile.js', 'src/components/BackupFolderRow.jsx'}
word = re.compile(r'(?<![\w$])openGym(?![\w$])')
files = [os.path.join(root,'index.html')] + [p for p in glob.glob(os.path.join(root,'src','**','*.*'), recursive=True)
         if p.endswith(('.js','.jsx','.css','.ts','.tsx')) and '.test.' not in p]
total = 0; changed = []
for p in files:
    rel = os.path.relpath(p, root).replace('\\','/')
    if rel in skip_files: continue
    b = open(p,'rb').read()
    try: s = b.decode('utf-8')
    except: continue
    out=[]; n=0
    for line in s.splitlines(keepends=True):
        if 'openGym' in line and not skip_line.search(line):
            line, k = word.subn('Smart Fitness', line); n += k
        out.append(line)
    if n:
        open(p,'wb').write(''.join(out).encode('utf-8')); total += n; changed.append((rel,n))
for r,n in changed: print(n, r)
print('TOTAL', total, 'em', len(changed), 'arquivos')
