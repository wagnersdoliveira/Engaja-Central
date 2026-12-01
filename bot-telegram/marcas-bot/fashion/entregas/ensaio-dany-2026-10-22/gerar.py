#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ensaio da Dany (Fashion Store Campinas): monta os 5 posts 4:5 em HTML e converte em PNG.
Fotos reais da Dany (uso autorizado), cores e fontes do guia da marca. Rodar: python3 gerar.py"""
import subprocess
from pathlib import Path

AQUI = Path(__file__).resolve().parent
MARCA = AQUI.parent.parent  # .../marcas/fashion
FOTOS = MARCA / "fotos-dany" / "tratadas"
LOGO = MARCA / "logo" / "fashion-store-logo-transparente.png"
# o kit pode estar em Documentos ou dentro da Engaja-Central
KIT = next(p for p in (Path.home() / "Documents" / "OmniRoute-Kit",
                       Path.home() / "Documents" / "Engaja-Central" / "OmniRoute-Kit") if (p / "skills").exists())
FONTES = KIT / "skills" / "fonts"
HTML2PNG = KIT / "skills" / "html2png"

# (arquivo de saída, foto, título antes da ênfase, palavra de ênfase, título depois, apoio)
POSTS = [
    ("01-prazer-dany", "dany-02.jpg", "Prazer, eu sou a", "Dany", "",
     "Por trás da Fashion Store Campinas tem gente de verdade cuidando de você."),
    ("02-atendimento", "dany-04.jpg", "Atendimento de", "pertinho", "",
     "Dúvida de perfume ou de tamanho? Me chama que eu te ajudo a escolher."),
    ("03-se-sentir-linda", "dany-03.jpg", "Toda mulher merece se sentir", "linda", "",
     "É isso que me move todos os dias na Fashion Store."),
    ("04-cuidado", "dany-05.jpg", "Cuidado em cada", "detalhe", "",
     "Envio rápido e atendimento humanizado, do jeitinho que você merece."),
    ("05-o-que-procura", "dany-01.jpg", "Me conta: o que você", "procura", "hoje?",
     "Perfumes originais e roupas estilosas. Chama no Direct ou no WhatsApp."),
]

MODELO = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="UTF-8">
<style>
@font-face {{ font-family: Poppins; src: url('file://{fontes}/Poppins-Regular.ttf'); font-weight: 400; }}
@font-face {{ font-family: Poppins; src: url('file://{fontes}/Poppins-SemiBold.ttf'); font-weight: 600; }}
@font-face {{ font-family: Playfair; src: url('file://{fontes}/PlayfairDisplay-Italic.ttf'); font-style: italic; }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ background: #FBE7D7; }}
.card {{ width: 1080px; height: 1350px; background: #FBE7D7; position: relative; overflow: hidden; font-family: Poppins; }}
.foto {{ position: absolute; top: 0; left: 0; width: 1080px; height: 900px;
         background: url('file://{foto}') center 18% / cover no-repeat; }}
.foto::after {{ content: ''; position: absolute; left: 0; right: 0; bottom: 0; height: 140px;
               background: linear-gradient(to bottom, rgba(251,231,215,0), #FBE7D7); }}
.logo {{ position: absolute; top: 56px; right: 64px; width: 128px; height: 128px; }}
.texto {{ position: absolute; left: 96px; right: 96px; top: 860px; }}
h1 {{ font-weight: 600; font-size: 62px; line-height: 1.12; color: #AA4A4A; letter-spacing: -0.5px; }}
h1 em {{ font-family: Playfair; font-style: italic; font-weight: 400; color: #F574AC; font-size: 72px; }}
.barra {{ width: 96px; height: 6px; background: #AA4A4A; border-radius: 3px; margin: 26px 0 22px; }}
p {{ font-size: 30px; line-height: 1.4; color: #552525; max-width: 860px; }}
.rodape {{ position: absolute; left: 96px; right: 96px; bottom: 54px; display: flex; justify-content: space-between;
          font-size: 24px; font-weight: 600; color: #AA4A4A; border-top: 1px solid rgba(170,74,74,.35); padding-top: 18px; }}
</style></head>
<body><div class="card">
  <div class="foto"></div>
  <img class="logo" src="file://{logo}" alt="Fashion Store Campinas">
  <div class="texto">
    <h1>{t1} <em>{enfase}</em>{t2}</h1>
    <div class="barra"></div>
    <p>{apoio}</p>
  </div>
  <div class="rodape"><span>@fashion_store_campinas</span><span>WhatsApp (19) 97129-8930</span></div>
</div></body></html>
"""

for nome, foto, t1, enfase, t2, apoio in POSTS:
    html = AQUI / f"{nome}.html"
    html.write_text(MODELO.format(fontes=FONTES, foto=FOTOS / foto, logo=LOGO, t1=t1, enfase=enfase,
                                  t2=(" " + t2 if t2 else ""), apoio=apoio), encoding="utf-8")
    subprocess.run([str(HTML2PNG), str(html), str(AQUI / f"{nome}.png"), "1080", "1350"], check=True)
