# Central Engaja - servidor local (so biblioteca padrao do Python).
# Uso: python server.py            -> abre em http://localhost:5600
# Dados em ./dados/*.json (cada gravacao guarda copia em ./dados/_historico/)
import json, os, sys, shutil, threading, uuid, mimetypes, datetime, urllib.parse
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler

AQUI = os.path.dirname(os.path.abspath(__file__))
DADOS = os.path.join(AQUI, 'dados')
HIST = os.path.join(DADOS, '_historico')
STATIC = os.path.join(AQUI, 'app')
RAIZ = os.environ.get('ENGAJA_RAIZ', os.path.abspath(os.path.join(AQUI, '..')))  # E:\Engaja-Central
PORTA = int(os.environ.get('CENTRAL_PORTA', '5600'))
COLECOES = ('publicacoes', 'contas', 'metricas', 'receitas')
MIDIA = {'.png', '.jpg', '.jpeg', '.webp', '.gif', '.mp4', '.mov', '.webm'}
TRAVA = threading.Lock()


def agora():
    return datetime.datetime.now().isoformat(timespec='seconds')


def ler(nome):
    p = os.path.join(DADOS, nome + '.json')
    if not os.path.exists(p):
        return []
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def gravar(nome, itens):
    os.makedirs(HIST, exist_ok=True)
    p = os.path.join(DADOS, nome + '.json')
    if os.path.exists(p):
        shutil.copy(p, os.path.join(HIST, f"{nome}_{datetime.datetime.now():%Y%m%d-%H%M%S}.json"))
        antigos = sorted(f for f in os.listdir(HIST) if f.startswith(nome + '_'))
        for velho in antigos[:-60]:
            os.remove(os.path.join(HIST, velho))
    tmp = p + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(itens, f, ensure_ascii=False, indent=1)
    os.replace(tmp, p)


class H(BaseHTTPRequestHandler):
    server_version = 'CentralEngaja/1.0'

    def log_message(self, fmt, *a):
        pass

    def _json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Content-Length', str(len(b)))
        self.end_headers()
        self.wfile.write(b)

    def _corpo(self):
        n = int(self.headers.get('Content-Length') or 0)
        return json.loads(self.rfile.read(n) or b'{}') if n else {}

    def _arquivo(self, p, tipo=None):
        if not os.path.isfile(p):
            return self._json({'erro': 'arquivo nao encontrado'}, 404)
        tipo = tipo or mimetypes.guess_type(p)[0] or 'application/octet-stream'
        tam = os.path.getsize(p)
        rng = self.headers.get('Range')
        with open(p, 'rb') as f:
            if rng and rng.startswith('bytes='):
                a, _, b = rng[6:].partition('-')
                a = int(a or 0); b = int(b) if b else tam - 1
                f.seek(a); dado = f.read(b - a + 1)
                self.send_response(206)
                self.send_header('Content-Range', f'bytes {a}-{b}/{tam}')
            else:
                dado = f.read()
                self.send_response(200)
            self.send_header('Content-Type', tipo)
            self.send_header('Accept-Ranges', 'bytes')
            self.send_header('Content-Length', str(len(dado)))
            self.send_header('Cache-Control', 'max-age=300')
            self.end_headers()
            self.wfile.write(dado)

    def do_GET(self):
        u = urllib.parse.urlparse(self.path)
        if u.path == '/api/estado':
            return self._json({c: ler(c) for c in COLECOES} | {'agora': agora(), 'raiz': RAIZ})
        if u.path == '/api/vigia':
            # Integracao com o Vigia de Cotas
            pVigia = os.path.join(RAIZ, '_ferramentas', 'vigia-cotas', 'estado.json')
            try:
                with open(pVigia, encoding='utf-8') as f:
                    return self._json(json.load(f))
            except Exception as e:
                return self._json({'erro': f'Vigia nao encontrado: {str(e)}'}, 404)
        if u.path == '/api/entregador':
            # Integracao com o Entregador de Cards (ultimos enviados)
            pEnv = os.path.join(RAIZ, '_ferramentas', 'entregador-cards', 'enviados.txt')
            try:
                with open(pEnv, encoding='utf-8') as f:
                    linhas = [l.strip() for l in f if l.strip()]
                return self._json({'total_enviados': len(linhas), 'ultimos_10': linhas[-10:]})
            except Exception as e:
                return self._json({'erro': f'Entregador nao encontrado: {str(e)}'}, 404)
        if u.path == '/api/ecossistema':
            # Resumo do ecossistema: vigia + entregador
            pVigia = os.path.join(RAIZ, '_ferramentas', 'vigia-cotas', 'estado.json')
            pEnv = os.path.join(RAIZ, '_ferramentas', 'entregador-cards', 'enviados.txt')
            vigia_data = {}
            total_cards = 0
            try:
                with open(pVigia, encoding='utf-8') as f:
                    vigia_data = json.load(f)
            except Exception: pass
            try:
                with open(pEnv, encoding='utf-8') as f:
                    total_cards = len([l for l in f if l.strip()])
            except Exception: pass
            return self._json({
                'central': 'online',
                'vigia_cotas': vigia_data,
                'total_cards_entregues': total_cards,
                'timestamp': agora()
            })
        if u.path == '/midia':
            rel = urllib.parse.parse_qs(u.query).get('c', [''])[0].replace('\\', '/').lstrip('/')
            p = os.path.abspath(os.path.join(RAIZ, rel))
            if not p.startswith(os.path.abspath(RAIZ)) or os.path.splitext(p)[1].lower() not in MIDIA:
                return self._json({'erro': 'caminho nao permitido'}, 403)
            return self._arquivo(p)
        nome = 'index.html' if u.path in ('/', '') else u.path.lstrip('/')
        p = os.path.abspath(os.path.join(STATIC, nome))
        if not p.startswith(STATIC):
            return self._json({'erro': 'proibido'}, 403)
        return self._arquivo(p)

    def _colecao(self):
        partes = urllib.parse.urlparse(self.path).path.strip('/').split('/')
        if len(partes) < 2 or partes[0] != 'api' or partes[1] not in COLECOES:
            return None, None
        return partes[1], (partes[2] if len(partes) > 2 else None)

    def do_POST(self):
        col, _ = self._colecao()
        if not col:
            return self._json({'erro': 'rota invalida'}, 404)
        item = self._corpo()
        with TRAVA:
            itens = ler(col)
            item['id'] = item.get('id') or uuid.uuid4().hex[:10]
            item['criado_em'] = agora(); item['atualizado_em'] = agora()
            itens.append(item)
            gravar(col, itens)
        return self._json(item, 201)

    def do_PUT(self):
        col, iid = self._colecao()
        if not col or not iid:
            return self._json({'erro': 'rota invalida'}, 404)
        novo = self._corpo()
        with TRAVA:
            itens = ler(col)
            for i, it in enumerate(itens):
                if it.get('id') == iid:
                    it.update({k: v for k, v in novo.items() if k not in ('id', 'criado_em')})
                    it['atualizado_em'] = agora()
                    itens[i] = it
                    gravar(col, itens)
                    return self._json(it)
        return self._json({'erro': 'nao encontrado'}, 404)

    def do_DELETE(self):
        col, iid = self._colecao()
        if not col or not iid:
            return self._json({'erro': 'rota invalida'}, 404)
        with TRAVA:
            itens = ler(col)
            resto = [it for it in itens if it.get('id') != iid]
            if len(resto) == len(itens):
                return self._json({'erro': 'nao encontrado'}, 404)
            gravar(col, resto)
        return self._json({'ok': True})


if __name__ == '__main__':
    os.makedirs(DADOS, exist_ok=True)
    srv = ThreadingHTTPServer(('0.0.0.0', PORTA), H)
    print(f'Central Engaja rodando em http://localhost:{PORTA}  (raiz de midia: {RAIZ})', flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
