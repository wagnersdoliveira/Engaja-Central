#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
playlist.py - Monta uma playlist do YouTube a partir de uma lista de músicas.

Procura cada música no YouTube (yt-dlp, sem login) e devolve:
  - o link da playlist pronta para tocar e compartilhar
  - o link de cada vídeo encontrado (título, canal, duração)

Uso:
  python3 playlist.py "Demi Lovato - Confident" "Avicii - Hey Brother"
  python3 playlist.py --arquivo musicas.txt          (uma música por linha)
  python3 playlist.py --titulo "Debutante Bia" ...   (salva também um .txt em ~/Engaja-Saidas/playlists)

Para virar uma playlist "não listada" na sua conta: abra o link logado no
YouTube, clique em "Salvar" (ou no ícone de playlist) e escolha "Não listada".
"""
import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

SAIDA = Path.home() / "Engaja-Saidas" / "playlists"


def buscar(consulta, candidatos=5):
    """Retorna o melhor vídeo para a consulta (evita Shorts e vídeos muito longos)."""
    cmd = [sys.executable, "-m", "yt_dlp", "--flat-playlist", "--dump-json",
           "--no-warnings", f"ytsearch{candidatos}:{consulta}"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    videos = [json.loads(l) for l in r.stdout.splitlines() if l.strip()]
    if not videos:
        return None
    def bom(v):
        dur = v.get("duration") or 0
        url = v.get("url") or ""
        return 60 <= dur <= 15 * 60 and "/shorts/" not in url
    escolhido = next((v for v in videos if bom(v)), videos[0])
    return {
        "consulta": consulta,
        "id": escolhido["id"],
        "titulo": escolhido.get("title", ""),
        "canal": escolhido.get("channel") or escolhido.get("uploader") or "",
        "duracao": escolhido.get("duration") or 0,
        "link": f"https://www.youtube.com/watch?v={escolhido['id']}",
    }


def mmss(seg):
    seg = int(seg or 0)
    return f"{seg // 60}:{seg % 60:02d}"


def main():
    ap = argparse.ArgumentParser(description="Monta playlist do YouTube")
    ap.add_argument("musicas", nargs="*", help="músicas (artista - título)")
    ap.add_argument("--arquivo", help="arquivo .txt com uma música por linha")
    ap.add_argument("--titulo", default="", help="nome da playlist (salva um .txt)")
    a = ap.parse_args()

    musicas = list(a.musicas)
    if a.arquivo:
        musicas += [l.strip() for l in Path(a.arquivo).read_text(encoding="utf-8").splitlines() if l.strip()]
    if not musicas:
        ap.error("informe ao menos uma música")

    achados, faltaram = [], []
    for m in musicas:
        print(f"Procurando: {m} ...", file=sys.stderr)
        try:
            v = buscar(m)
        except Exception as e:  # rede, timeout etc.
            v = None
            print(f"  erro: {e}", file=sys.stderr)
        (achados.append(v) if v else faltaram.append(m))

    if not achados:
        print("Nenhuma música encontrada.")
        sys.exit(1)

    link = "https://www.youtube.com/watch_videos?video_ids=" + ",".join(v["id"] for v in achados)
    linhas = []
    if a.titulo:
        linhas.append(f"PLAYLIST: {a.titulo}")
    linhas.append(f"Link da playlist (abre e toca na ordem): {link}")
    linhas.append("")
    for i, v in enumerate(achados, 1):
        linhas.append(f"{i}. {v['titulo']} ({v['canal']}, {mmss(v['duracao'])})")
        linhas.append(f"   pedido: {v['consulta']}")
        linhas.append(f"   {v['link']}")
    if faltaram:
        linhas.append("")
        linhas.append("Não encontrei: " + "; ".join(faltaram))
    linhas.append("")
    linhas.append("Para salvar como 'não listada' na sua conta: abra o link logado no YouTube > Salvar > Não listada.")
    texto = "\n".join(linhas)
    print(texto)

    if a.titulo:
        SAIDA.mkdir(parents=True, exist_ok=True)
        nome = re.sub(r"[^\w\- ]", "", a.titulo).strip().replace(" ", "_") or "playlist"
        arq = SAIDA / f"{nome}_{datetime.now():%Y%m%d_%H%M}.txt"
        arq.write_text(texto + "\n", encoding="utf-8")
        print(f"\nSalvo em: {arq}")


if __name__ == "__main__":
    main()
