#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cores.py - Mede as cores dominantes de artes reais (para o guia da marca).

Uso:
  python3 cores.py arte1.png arte2.jpg ...      (ou uma pasta)
  python3 cores.py --n 8 pasta/                  (8 cores por imagem)
  python3 cores.py --geral pasta/                (paleta somada de todas as imagens)

Mostra cada cor em hex com a porcentagem da área. Ignora pixels transparentes.
"""
import argparse
import sys
import warnings
from collections import Counter
from pathlib import Path

from PIL import Image

EXT = {".png", ".jpg", ".jpeg", ".webp"}
warnings.filterwarnings("ignore", category=DeprecationWarning)


def arquivos(entradas):
    for e in entradas:
        p = Path(e).expanduser()
        if p.is_dir():
            yield from sorted(x for x in p.rglob("*") if x.suffix.lower() in EXT)
        elif p.suffix.lower() in EXT:
            yield p


def paleta(caminho, n):
    im = Image.open(caminho)
    im.thumbnail((300, 300))
    im = im.convert("RGBA")
    px = [(r, g, b) for r, g, b, a in im.getdata() if a > 200]
    if not px:
        return []
    base = Image.new("RGB", (len(px), 1))
    base.putdata(px)
    q = base.quantize(colors=n, method=Image.Quantize.MEDIANCUT)
    pal = q.getpalette()
    cont = Counter(q.getdata())
    total = sum(cont.values())
    return [("#%02X%02X%02X" % tuple(pal[i * 3:i * 3 + 3]), c / total) for i, c in cont.most_common()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entradas", nargs="+")
    ap.add_argument("--n", type=int, default=6)
    ap.add_argument("--geral", action="store_true")
    a = ap.parse_args()
    soma = Counter()
    for f in arquivos(a.entradas):
        try:
            cores = paleta(f, a.n)
        except Exception as e:
            print(f"{f}: erro {e}", file=sys.stderr)
            continue
        if a.geral:
            for h, pct in cores:
                soma[h] += pct
        else:
            print(f"{f.name}: " + "  ".join(f"{h} {pct:.0%}" for h, pct in cores))
    if a.geral:
        tot = sum(soma.values()) or 1
        print("Paleta geral: " + "  ".join(f"{h} {v / tot:.0%}" for h, v in soma.most_common(12)))


if __name__ == "__main__":
    main()
