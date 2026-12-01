# Agenda os posts do Smart Care no Meta Scheduler (conta id 2 = @smartcare.campinas).
# 1) sobe cada arte para catbox.moe (URL pública que o Instagram consegue baixar)
# 2) confere se a URL abre como imagem
# 3) cria o post na API local (http://127.0.0.1:8000/api/posts)
import json, os, sys, time, uuid, urllib.request
sys.stdout.reconfigure(encoding='utf-8')
AQUI = os.path.dirname(os.path.abspath(__file__))
API = 'http://127.0.0.1:8000/api'
CONTA_SMARTCARE = 2

def upload_catbox(path):
    b = uuid.uuid4().hex
    data = open(path, 'rb').read()
    body = (f'--{b}\r\nContent-Disposition: form-data; name="reqtype"\r\n\r\nfileupload\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="fileToUpload"; filename="{os.path.basename(path)}"\r\nContent-Type: image/jpeg\r\n\r\n').encode() + data + f'\r\n--{b}--\r\n'.encode()
    req = urllib.request.Request('https://catbox.moe/user/api.php', data=body, headers={'Content-Type': f'multipart/form-data; boundary={b}', 'User-Agent': 'engaja-scheduler'})
    url = urllib.request.urlopen(req, timeout=60).read().decode().strip()
    if not url.startswith('https://'): raise RuntimeError('catbox: ' + url)
    return url

def confere(url):
    r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'engaja-scheduler'}), timeout=30)
    ct = r.headers.get('Content-Type', ''); n = len(r.read())
    if not ct.startswith('image/') or n < 10000: raise RuntimeError(f'URL não é imagem: {ct} {n}')
    return n

contas = json.load(urllib.request.urlopen(API + '/accounts', timeout=10))
assert any(c['id'] == CONTA_SMARTCARE and c['username'] == 'smartcare.campinas' for c in contas), 'conta Smart Care não encontrada'
existentes = {(p.get('title'), (p.get('scheduled_at') or '')[:16]) for p in json.load(urllib.request.urlopen(API + '/posts', timeout=10))}

for p in json.load(open(os.path.join(AQUI, 'agenda-smartcare.json'), encoding='utf-8')):
    quando = f"{p['data']}T{p['hora']}:00"
    if (p['titulo'], quando[:16]) in existentes:
        print('já existe, pulando:', p['titulo']); continue
    url = upload_catbox(os.path.join(AQUI, p['arte'])); n = confere(url)
    payload = {'title': p['titulo'], 'caption': p['legenda'], 'image_url': url, 'accounts': [CONTA_SMARTCARE], 'scheduled_at': quando}
    req = urllib.request.Request(API + '/posts', data=json.dumps(payload).encode(), headers={'Content-Type': 'application/json'})
    r = json.load(urllib.request.urlopen(req, timeout=20))
    print(f"OK id={r.get('id')} {quando} {p['titulo']} | {url} ({n//1024} KB)")
    time.sleep(1)
