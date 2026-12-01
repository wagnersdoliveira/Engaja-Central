"""Gera posts "Notas" do Wagner Oliveira (1080x1350).
Uso:
  py gerar_notas.py notas.json            (lista de notas)
  py gerar_notas.py --num 05 --tema escuro --texto "Sua frase aqui"
notas.json = [{"num":"05","tema":"claro","texto":"..."}, ...]
Saída: E:\\Engaja-Central\\marcas\\Wagner Oliveira\\notas\\nota-XX.png
"""
import sys, json, argparse, pathlib, urllib.parse
from playwright.sync_api import sync_playwright

AQUI = pathlib.Path(__file__).resolve().parent
TEMPLATE = AQUI / "notas-template.html"
SAIDA = pathlib.Path(r"E:\Engaja-Central\marcas\Wagner Oliveira\notas")

def carregar():
    ap = argparse.ArgumentParser()
    ap.add_argument("arquivo", nargs="?")
    ap.add_argument("--num"); ap.add_argument("--tema", default="claro"); ap.add_argument("--texto")
    a = ap.parse_args()
    if a.arquivo:
        return json.loads(pathlib.Path(a.arquivo).read_text(encoding="utf-8"))
    if not (a.num and a.texto):
        sys.exit("Informe um notas.json ou --num e --texto")
    return [{"num": a.num, "tema": a.tema, "texto": a.texto}]

def main():
    notas = carregar()
    SAIDA.mkdir(parents=True, exist_ok=True)
    url = TEMPLATE.as_uri()
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for n in notas:
            if n.get("tema", "claro") not in ("claro", "escuro"):
                sys.exit("tema deve ser 'claro' ou 'escuro'")
            q = urllib.parse.urlencode({"tema": n.get("tema", "claro"), "num": n["num"], "t": n["texto"]})
            pg.goto(url + "#" + q); pg.reload(); pg.wait_for_timeout(300)
            destino = SAIDA / f"nota-{n['num']}.png"
            if destino.exists():
                print(f"AVISO: {destino.name} já existe — gerando como nota-{n['num']}-novo.png (não sobrescrevo)")
                destino = SAIDA / f"nota-{n['num']}-novo.png"
            pg.screenshot(path=str(destino))
            print("OK", destino)
        b.close()

if __name__ == "__main__":
    main()
