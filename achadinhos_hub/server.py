import os
import json
from http.server import HTTPServer, SimpleHTTPRequestHandler
import socketserver
import urllib.parse
import subprocess

PORT = 8090
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class AchadinhosHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def do_POST(self):
        parsed_path = urllib.parse.urlparse(self.path)
        if parsed_path.path == '/api/gerar-video':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)

            try:
                produto = json.loads(post_data.decode('utf-8'))
            except Exception as e:
                self.send_response(400)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.end_headers()
                self.wfile.write(json.dumps({"sucesso": False, "erro": str(e)}, ensure_ascii=False).encode('utf-8'))
                return

            titulo = produto.get("titulo", "Produto")
            preco = produto.get("preco", "Confira")
            marketplace = produto.get("marketplace", "Oferta")
            desconto = produto.get("desconto", "Imperdível")

            pasta_saida = os.path.join(BASE_DIR, "output", "videos")
            os.makedirs(pasta_saida, exist_ok=True)

            nome_base = f"produto_{abs(hash(titulo))}"
            caminho_roteiro = os.path.join(pasta_saida, f"{nome_base}_roteiro.txt")

            # Roteiro otimizado de alta conversão
            roteiro_texto = f"""🔥 Olha esse achadinho imperdível na {marketplace}!
{titulo} por apenas {preco}, com {desconto}!
Corra para garantir o seu antes que acabe o estoque. O link com desconto e frete grátis está na bio ou na descrição!
"""

            with open(caminho_roteiro, "w", encoding="utf-8") as f:
                f.write(roteiro_texto)

            print(f"[Servidor] Roteiro comercial criado: {caminho_roteiro}")

            # Dispara renderização real do vídeo usando o script oficial MoneyPrinterTurbo do ecossistema
            try:
                script_video = "E:\\Engaja-Central\\_ferramentas\\gerar-video.ps1"
                if os.path.exists(script_video):
                    cmd = [
                        "powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
                        "-File", script_video,
                        "-Tema", f"{titulo} promocao {marketplace}",
                        "-Termos", "shopping,gadget,ecommerce,product",
                        "-RoteiroArquivo", caminho_roteiro,
                        "-Marca", "engaja"
                    ]
                    subprocess.Popen(cmd)
                    print(f"[Servidor] Motor MoneyPrinterTurbo acionado para renderizar o MP4 em background!")
            except Exception as ex:
                print(f"[Aviso renderização] {ex}")

            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()

            resposta = {
                "sucesso": True,
                "mensagem": "Roteiro gerado e renderização de vídeo .mp4 iniciada com sucesso na fila do ecossistema!",
                "arquivo": caminho_roteiro
            }
            self.wfile.write(json.dumps(resposta, ensure_ascii=False).encode('utf-8'))
        else:
            self.send_response(404)
            self.end_headers()

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        if parsed_path.path == '/api/produtos':
            caminho = os.path.join(BASE_DIR, 'produtos.json')
            if os.path.exists(caminho):
                with open(caminho, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                self.send_response(200)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps(data, ensure_ascii=False).encode('utf-8'))
                return
            else:
                self.send_response(404)
                self.send_header('Content-Type', 'application/json; charset=utf-8')
                self.end_headers()
                self.wfile.write(json.dumps([], ensure_ascii=False).encode('utf-8'))
                return
        return super().do_GET()

if __name__ == '__main__':
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("0.0.0.0", PORT), AchadinhosHandler) as httpd:
        print(f"==================================================")
        print(f" ACHADINHOS HUB — MÁQUINA SUPREMA DE VÍDEO ({PORT})")
        print(f"==================================================")
        httpd.serve_forever()
