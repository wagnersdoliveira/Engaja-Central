#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
engaja.py - Skills do Engaja (Windows e Mac)
==============================================
Ferramenta de linha de comando usada pelo Continue (VS Code) e direto no terminal.

Comandos:
  pesquisar      busca na internet (via OmniRoute)
  transcrever    video/audio (arquivo ou link proprio) -> .txt + .srt
  reels          corta video, deixa vertical 9:16, tarja da marca, legenda queimada
  slides         reels a partir de fotos/cards (+ musica)
  card           card PNG da marca (feed 4:5 ou story 9:16)
  restaurar-foto restaura foto antiga (IA de imagem)
  montagem-foto  nova cena a partir de foto de referencia (IA de imagem)
  imagem         gera imagem a partir de texto (IA de imagem)
  video-ia       video gerado por IA (experimental)
  nuvem          localiza Google Drive / iCloud e copia arquivos entre eles
  diagnostico    confere dependencias e conexao

Uso:  python engaja.py <comando> --help
"""
import argparse
import base64
import json
import math
import mimetypes
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
import uuid
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FONTES = AQUI / "fontes" if (AQUI / "fontes").exists() else AQUI / "fonts"
MARCAS = json.loads((AQUI / "marcas.json").read_text(encoding="utf-8-sig"))
SAIDA_PADRAO = Path.home() / "Engaja-Saidas"

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    except Exception:
        pass


# ---------------------------------------------------------------- configuracao
def carregar_config():
    cfg = {"base": "http://192.168.0.21:20128/v1", "key": "", "saida": str(SAIDA_PADRAO)}
    arq = AQUI / "config.json"
    if arq.exists():
        cfg.update(json.loads(arq.read_text(encoding="utf-8-sig")))
    cfg["base"] = os.environ.get("ENGAJA_BASE", cfg["base"]).rstrip("/")
    cfg["key"] = os.environ.get("ENGAJA_KEY", cfg["key"])
    return cfg


CFG = carregar_config()


def pasta_saida(sub):
    p = Path(CFG.get("saida") or SAIDA_PADRAO) / sub
    p.mkdir(parents=True, exist_ok=True)
    return p


def nome_livre(pasta, base, ext):
    import unicodedata
    base = unicodedata.normalize("NFKD", base).encode("ascii", "ignore").decode("ascii")
    base = re.sub(r"[^A-Za-z0-9\-]+", "_", base).strip("_")[:60] or "arquivo"
    p = Path(pasta) / f"{base}{ext}"
    i = 2
    while p.exists():
        p = Path(pasta) / f"{base}_{i}{ext}"
        i += 1
    return p


def falha(msg, code=1):
    print(f"ERRO: {msg}", file=sys.stderr)
    sys.exit(code)


# ---------------------------------------------------------------- http (OmniRoute)
def _req(caminho, dados=None, cabecalhos=None, metodo=None, timeout=300):
    url = CFG["base"] + caminho
    h = {"Authorization": f"Bearer {CFG['key']}"}
    h.update(cabecalhos or {})
    req = urllib.request.Request(url, data=dados, headers=h, method=metodo)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            corpo = r.read()
            tipo = r.headers.get("Content-Type", "")
            return r.status, tipo, corpo
    except urllib.error.HTTPError as e:
        return e.code, e.headers.get("Content-Type", ""), e.read()
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        falha(f"Nao consegui falar com o OmniRoute em {CFG['base']} ({e}). O servidor esta ligado e na mesma rede?")


def post_json(caminho, payload, timeout=300):
    st, tipo, corpo = _req(caminho, json.dumps(payload).encode("utf-8"), {"Content-Type": "application/json"}, "POST", timeout)
    try:
        return st, json.loads(corpo.decode("utf-8"))
    except Exception:
        return st, {"_bruto": corpo[:500].decode("utf-8", "replace")}


def post_multipart(caminho, campos, arquivos, timeout=600):
    limite = "----engaja" + uuid.uuid4().hex
    partes = []
    for k, v in campos.items():
        partes.append(f"--{limite}\r\nContent-Disposition: form-data; name=\"{k}\"\r\n\r\n{v}\r\n".encode("utf-8"))
    for k, (nome, conteudo, mime) in arquivos:
        partes.append(f"--{limite}\r\nContent-Disposition: form-data; name=\"{k}\"; filename=\"{nome}\"\r\nContent-Type: {mime}\r\n\r\n".encode("utf-8"))
        partes.append(conteudo)
        partes.append(b"\r\n")
    partes.append(f"--{limite}--\r\n".encode("utf-8"))
    st, tipo, corpo = _req(caminho, b"".join(partes), {"Content-Type": f"multipart/form-data; boundary={limite}"}, "POST", timeout)
    texto = corpo.decode("utf-8", "replace")
    try:
        return st, json.loads(texto)
    except Exception:
        return st, {"_texto": texto}


def chat(modelo, mensagens, max_tokens=4000, timeout=300):
    st, d = post_json("/chat/completions", {"model": modelo, "messages": mensagens, "max_tokens": max_tokens}, timeout)
    if st != 200:
        return None, d
    return d, None


# ---------------------------------------------------------------- utilidades de midia
def exigir_ffmpeg():
    if not shutil.which("ffmpeg"):
        dica = "winget install Gyan.FFmpeg" if os.name == "nt" else "brew install ffmpeg"
        falha(f"ffmpeg nao encontrado. Instale com: {dica}")


def rodar(cmd, cwd=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        falha("ffmpeg falhou:\n" + (r.stderr or "")[-1500:])
    return r


def duracao(arquivo):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(arquivo)],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except Exception:
        return 0.0


def tamanho_video(arquivo):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", str(arquivo)], capture_output=True, text=True)
    try:
        w, h = r.stdout.strip().split(",")[:2]
        return int(w), int(h)
    except Exception:
        return 0, 0


def tem_audio(arquivo):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", str(arquivo)],
                       capture_output=True, text=True)
    return bool(r.stdout.strip())


def baixar_link(url, pasta):
    """Baixa video/audio de link (YouTube, Instagram, TikTok, Kwai...) com yt-dlp.
    Use somente com conteudo proprio ou autorizado."""
    try:
        import yt_dlp  # noqa
    except ImportError:
        falha("yt-dlp nao instalado. Rode: python -m pip install --user yt-dlp")
    print("Aviso: baixe somente conteudo seu ou com autorizacao do dono (termos das plataformas).")
    saida = str(Path(pasta) / "%(title).60s.%(ext)s")
    cmd = [sys.executable, "-m", "yt_dlp", "-f", "bv*[height<=1080]+ba/b", "--merge-output-format", "mp4",
           "--no-playlist", "-o", saida, "--print", "after_move:filepath", url]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        falha("Nao consegui baixar o link:\n" + r.stderr[-800:])
    caminho = [l for l in r.stdout.strip().splitlines() if l.strip()][-1]
    return Path(caminho)


def resolver_entrada(entrada, pasta_tmp):
    if re.match(r"^https?://", entrada or ""):
        return baixar_link(entrada, pasta_tmp)
    p = Path(entrada).expanduser()
    if not p.exists():
        falha(f"Arquivo nao encontrado: {p}")
    return p


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def ff_cor(h):
    return "0x" + h.lstrip("#")


def ff_caminho(p):
    """Escapa caminho para filtros do ffmpeg (Windows: C\\:/...)."""
    s = str(Path(p).resolve()).replace("\\", "/")
    return s.replace(":", "\\:").replace("'", "\\'")


def ff_texto(t):
    return t.replace("\\", "\\\\").replace("'", "’").replace(":", "\\:").replace("%", "\\%")


def marca(nome):
    if nome not in MARCAS or nome.startswith("_"):
        falha(f"Marca desconhecida: {nome}. Opcoes: {', '.join(k for k in MARCAS if not k.startswith('_'))}")
    m = dict(MARCAS[nome])
    if m.get("provisorio"):
        print(f"(Atencao: identidade da marca '{m['nome']}' ainda e PROVISORIA - confirme cores/fontes em marcas.json)")
    return m


def cores(m, estilo=None, unidade=None):
    est = estilo or m.get("estilo_padrao")
    c = dict(m["estilos"].get(est) or next(iter(m["estilos"].values())))
    if unidade and "unidades" in m:
        cor = m["unidades"].get(unidade)
        if not cor:
            falha(f"Unidade desconhecida: {unidade}. Opcoes: {', '.join(m['unidades'])}")
        c["destaque"] = c["detalhe"] = cor
    return c


# ================================================================ PESQUISAR
def cmd_pesquisar(a):
    st, d = post_json("/search", {"query": a.consulta, "max_results": a.quantidade}, 60)
    if st != 200:
        falha(f"Busca falhou (HTTP {st}): {d}")
    res = d.get("results", [])
    if not res:
        print("Nenhum resultado.")
        return
    for i, x in enumerate(res, 1):
        print(f"{i}. {x.get('title') or '(sem titulo)'}\n   {x.get('url')}\n   {(x.get('snippet') or '')[:300]}\n")


# ================================================================ TRANSCREVER
MODELOS_WHISPER = ["groq/whisper-large-v3-turbo", "groq/whisper-large-v3",
                   "openrouter/openai/whisper-large-v3-turbo", "nvidia/openai/whisper-large-v3"]


def _whisper(arquivo_audio, idioma, com_tempo):
    dados = Path(arquivo_audio).read_bytes()
    ultimo = None
    for modelo in MODELOS_WHISPER:
        campos = {"model": modelo, "response_format": "verbose_json" if com_tempo else "json"}
        if idioma:
            campos["language"] = idioma
        st, d = post_multipart("/audio/transcriptions", campos, [("file", (Path(arquivo_audio).name, dados, "audio/mpeg"))])
        if st == 200 and ("text" in d or "segments" in d):
            return d, modelo
        ultimo = f"{modelo}: HTTP {st} {str(d)[:200]}"
        print(f"  {modelo} falhou (HTTP {st}), tentando o proximo...")
    falha("Nenhum modelo de transcricao respondeu. " + (ultimo or ""))


def _ts(seg):
    ms = int(round(seg * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def _quebrar_legenda(texto, max_chars=42):
    palavras, linhas, atual = texto.split(), [], ""
    for p in palavras:
        if len(atual) + len(p) + 1 > max_chars and atual:
            linhas.append(atual)
            atual = p
        else:
            atual = (atual + " " + p).strip()
    if atual:
        linhas.append(atual)
    return linhas


def segmentos_para_srt(segs, max_chars=42, max_linhas=2):
    blocos, n = [], 1
    for s in segs:
        txt = (s.get("text") or "").strip()
        if not txt:
            continue
        linhas = _quebrar_legenda(txt, max_chars)
        grupos = [linhas[i:i + max_linhas] for i in range(0, len(linhas), max_linhas)]
        ini, fim = float(s["start"]), float(s["end"])
        passo = (fim - ini) / max(1, len(grupos))
        for g in grupos:
            blocos.append(f"{n}\n{_ts(ini)} --> {_ts(ini + passo)}\n" + "\n".join(g) + "\n")
            n += 1
            ini += passo
    return "\n".join(blocos)


def transcrever_arquivo(midia, idioma="pt", com_tempo=True, pasta_tmp=None, inicio=None, dur=None):
    """Extrai audio (mono 16 kHz, 32 kbps), divide em partes de 20 min e transcreve.
    Retorna (texto, segmentos[{start,end,text}], modelo)."""
    exigir_ffmpeg()
    pasta_tmp = Path(pasta_tmp or tempfile.mkdtemp(prefix="engaja_"))
    total = duracao(midia)
    if inicio is not None:
        total = min(dur or total, max(0.0, total - inicio)) if total else (dur or 0)
    parte = 1200.0
    n_partes = max(1, math.ceil((total or parte) / parte))
    texto_total, segs_total, modelo_usado = [], [], None
    for i in range(n_partes):
        off = i * parte
        mp3 = pasta_tmp / f"parte_{i:02d}.mp3"
        cmd = ["ffmpeg", "-y", "-v", "error"]
        cmd += ["-ss", str((inicio or 0) + off)]
        cmd += ["-i", str(midia), "-t", str(min(parte, (total - off) if total else parte)),
                "-vn", "-ac", "1", "-ar", "16000", "-b:a", "32k", str(mp3)]
        rodar(cmd)
        if not mp3.exists() or mp3.stat().st_size < 1000:
            continue
        print(f"Transcrevendo parte {i + 1}/{n_partes}...")
        d, modelo_usado = _whisper(mp3, idioma, com_tempo)
        texto_total.append((d.get("text") or "").strip())
        for s in d.get("segments") or []:
            segs_total.append({"start": float(s.get("start", 0)) + off, "end": float(s.get("end", 0)) + off, "text": s.get("text", "")})
    return "\n".join(t for t in texto_total if t), segs_total, modelo_usado


def cmd_transcrever(a):
    tmp = Path(tempfile.mkdtemp(prefix="engaja_"))
    midia = resolver_entrada(a.entrada, tmp)
    texto, segs, modelo = transcrever_arquivo(midia, a.idioma, True, tmp)
    destino = Path(a.saida) if a.saida else (midia.parent if not re.match(r"^https?://", a.entrada) else pasta_saida("transcricoes"))
    destino.mkdir(parents=True, exist_ok=True)
    base = midia.stem
    txt = nome_livre(destino, base + "_transcricao", ".txt")
    txt.write_text(texto + "\n", encoding="utf-8-sig")
    print(f"\nModelo: {modelo}\nTexto salvo em: {txt}")
    if segs:
        srt = nome_livre(destino, base + "_legenda", ".srt")
        srt.write_text(segmentos_para_srt(segs, a.max_chars), encoding="utf-8-sig")
        print(f"Legenda SRT salva em: {srt}")
    else:
        print("(O modelo nao devolveu tempos - sem arquivo .srt)")
    print("\n----- TRANSCRICAO -----\n" + texto[:6000] + ("\n[...]" if len(texto) > 6000 else ""))


# ================================================================ CARD
def fonte(arquivo, tamanho, peso=None):
    from PIL import ImageFont
    caminho = FONTES / arquivo
    if not caminho.exists():
        falha(f"Fonte nao encontrada: {caminho}")
    f = ImageFont.truetype(str(caminho), tamanho)
    if peso:
        try:
            f.set_variation_by_name(peso)
        except Exception:
            try:
                eixos = f.get_variation_axes()
                if eixos:
                    alvo = {"Regular": 400, "Medium": 500, "SemiBold": 600, "Bold": 700, "ExtraBold": 800, "Black": 900}.get(peso, 700)
                    f.set_variation_by_axes([min(max(alvo, e["minimum"]), e["maximum"]) if i == 0 else e["default"] for i, e in enumerate(eixos)])
            except Exception:
                pass
    return f


def quebrar(draw, texto, f, largura):
    linhas = []
    for par in texto.split("\n"):
        atual = ""
        for p in par.split():
            teste = (atual + " " + p).strip()
            if draw.textlength(teste, font=f) <= largura:
                atual = teste
            else:
                if atual:
                    linhas.append(atual)
                atual = p
        linhas.append(atual)
    return linhas


def ajustar_texto(draw, texto, arq_fonte, peso, largura, alt_max, tam_max, tam_min=28, entrelinha=1.18):
    for tam in range(tam_max, tam_min - 1, -2):
        f = fonte(arq_fonte, tam, peso)
        linhas = quebrar(draw, texto, f, largura)
        alt = len(linhas) * tam * entrelinha
        if alt <= alt_max:
            return f, linhas, tam
    f = fonte(arq_fonte, tam_min, peso)
    return f, quebrar(draw, texto, f, largura), tam_min


def desenhar_destaque(draw, x, y, linhas, f, tam, cor, cor_dest, palavras_dest, entrelinha):
    """Escreve linhas; palavras entre *asteriscos* ou em palavras_dest ficam na cor de destaque."""
    for linha in linhas:
        cx = x
        for i, palavra in enumerate(linha.split(" ")):
            limpa = palavra.strip("*")
            destacada = palavra.startswith("*") or palavra.endswith("*") or limpa.lower().strip(".,!?:;") in palavras_dest
            draw.text((cx, y), limpa, font=f, fill=cor_dest if destacada else cor)
            cx += draw.textlength(limpa + " ", font=f)
        y += tam * entrelinha
    return y


def cmd_card(a):
    from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
    m = marca(a.marca)
    c = cores(m, a.estilo, a.unidade)
    W, H = (1080, 1920) if a.formato == "story" else (1080, 1080) if a.formato == "quadrado" else (1080, 1350)
    fundo = hex_rgb(c["fundo"])
    img = Image.new("RGB", (W, H), fundo)

    if a.foto:
        foto = Image.open(Path(a.foto).expanduser())
        foto = ImageOps.exif_transpose(foto).convert("RGB")
        foto = ImageOps.fit(foto, (W, H), Image.LANCZOS)
        foto = ImageEnhance.Brightness(foto).enhance(0.55)
        img.paste(foto)
        grad = Image.new("L", (1, H))
        for yy in range(H):
            grad.putpixel((0, yy), int(255 * min(1.0, max(0.0, (yy - H * 0.30) / (H * 0.32)))))
        sombra = Image.new("RGB", (W, H), fundo)
        img = Image.composite(sombra, img, grad.resize((W, H)))
    elif "fundo2" in c:
        grad = Image.new("RGB", (W, H))
        a1, a2 = hex_rgb(c["fundo"]), hex_rgb(c["fundo2"])
        dd = ImageDraw.Draw(grad)
        for yy in range(H):
            t = yy / H
            dd.line([(0, yy), (W, yy)], fill=tuple(int(a1[k] + (a2[k] - a1[k]) * t) for k in range(3)))
        img = grad

    d = ImageDraw.Draw(img)
    margem = int(W * 0.11)
    largura = W - 2 * margem
    topo_seguro = int(H * 0.08)
    base_segura = H - int(H * (0.20 if a.formato == "story" else 0.10))
    detalhe, dest = hex_rgb(c["detalhe"]), hex_rgb(c["destaque"])

    # elemento grafico + selo
    y = topo_seguro
    elem = m.get("elemento")
    if elem == "colchete":
        d.line([(margem, y + 40), (margem, y)], fill=detalhe, width=3)
        d.line([(margem, y), (margem + 44, y)], fill=detalhe, width=3)
        y += 56
    elif elem == "pontos":
        for i in range(6):
            for j in range(3):
                d.ellipse([W - margem - i * 18 - 5, y + j * 18, W - margem - i * 18 + 1, y + j * 18 + 6], fill=detalhe)
    selo = a.selo or m.get("selo", "")
    if a.unidade and m.get("selo", "").startswith("pmg"):
        selo = f"pmg {a.unidade.upper()}"
    # logo oficial (marcas.json: logo_escuro / logo_claro); sem logo, escreve o selo
    est = a.estilo or m.get("estilo_padrao", "escuro")
    logo = m.get("logo_escuro" if est == "escuro" else "logo_claro") or m.get("logo_escuro") or m.get("logo_claro")
    logo = Path(logo).expanduser() if logo and not getattr(a, "sem_logo", False) else None
    if logo and logo.exists():
        lg = Image.open(logo).convert("RGBA")
        lg = lg.crop(lg.getbbox() or (0, 0, lg.width, lg.height))
        alt_logo = int(H * 0.075)
        larg_logo = min(int(lg.width * alt_logo / lg.height), int(largura * 0.6))
        lg = lg.resize((larg_logo, int(lg.height * larg_logo / lg.width)), Image.LANCZOS)
        img.paste(lg, (margem, y), lg)
        y += lg.height + 6
    else:
        fs = fonte("Poppins-SemiBold.ttf", 26)
        d.text((margem, y), selo, font=fs, fill=detalhe)
        y += 50
    if elem in ("barra", "colchete", "pontos"):
        d.rectangle([margem, y, margem + 120, y + 5], fill=dest)
    elif elem == "linha":
        d.line([(margem, y + 2), (W - margem, y + 2)], fill=detalhe, width=1)
    y += 60

    # area de texto: com foto, o texto vai para a parte de baixo
    area_ini = int(H * 0.50) if a.foto else y + 20
    area_fim = base_segura - 90
    alt_disp = area_fim - area_ini
    anton = m["fonte_titulo"].startswith("Anton")
    tam_max = 140 if anton else 112
    tit = a.titulo.upper() if anton else a.titulo
    ent_t = 1.2 if anton else 1.15
    ft, linhas_t, tt = ajustar_texto(d, tit.replace("*", ""), m["fonte_titulo"], m.get("fonte_titulo_peso"), largura,
                                     alt_disp * (0.58 if a.texto else 0.9), tam_max, 44, ent_t)
    linhas_t = quebrar(d, tit, ft, largura) if "*" in tit else linhas_t
    alt_tit = len(linhas_t) * tt * ent_t
    fx = linhas_x = None
    alt_txt, gap, tx = 0, 0, 0
    if a.texto:
        gap = max(36, int(tt * 0.45))
        fx, linhas_x, tx = ajustar_texto(d, a.texto, m["fonte_texto"], "Regular", largura,
                                         alt_disp - alt_tit - gap, 60 if H > 1500 else 50, 28, 1.35)
        alt_txt = len(linhas_x) * tx * 1.35
    bloco = alt_tit + gap + alt_txt
    # sem foto: centraliza o bloco no espaco livre; com foto: ancora na parte de baixo
    yy = (area_fim - bloco) if a.foto else area_ini + max(0, (alt_disp - bloco) / 2 - alt_disp * 0.06)
    yy = desenhar_destaque(d, margem, yy, linhas_t, ft, tt, hex_rgb(c["titulo"]), dest, [], ent_t)
    if a.texto:
        yy += gap - tt * (ent_t - 1)
        for linha in linhas_x:
            d.text((margem, yy), linha, font=fx, fill=hex_rgb(c["texto"]))
            yy += tx * 1.35

    # rodape: nome + @
    fr = fonte("Poppins-SemiBold.ttf", 24)
    yr = base_segura - 30
    d.line([(margem, yr - 24), (W - margem, yr - 24)], fill=detalhe, width=1)
    d.text((margem, yr), m["nome"].upper(), font=fr, fill=hex_rgb(c["texto"]))
    hw = d.textlength(m["handle"], font=fr)
    d.text((W - margem - hw, yr), m["handle"], font=fr, fill=detalhe)
    if a.ia:
        fi = fonte("Poppins-Regular.ttf", 20)
        d.text((margem, yr + 34), "Imagem criada com IA", font=fi, fill=hex_rgb(c["texto"]))

    destino = Path(a.saida) if a.saida else pasta_saida("cards")
    destino.mkdir(parents=True, exist_ok=True)
    arq = nome_livre(destino, f"{a.marca}_{a.titulo[:40]}", ".png")
    img.save(arq, "PNG")
    print(f"Card salvo em: {arq}  ({W}x{H})")


# ================================================================ REELS (video gravado)
def _filtro_vertical(w, h):
    if w and h and w / h > 9 / 16:
        return "crop=ih*9/16:ih:(iw-ih*9/16)/2:0,scale=1080:1920"
    return "crop=iw:min(ih\\,iw*16/9):0:(ih-min(ih\\,iw*16/9))/2,scale=1080:1920"


def _familia_fonte(arq):
    nome = Path(arq).stem.split("-")[0]
    return {"PlayfairDisplay": "Playfair Display", "DMSans": "DM Sans", "CormorantGaramond": "Cormorant Garamond"}.get(nome, nome)


def cmd_reels(a):
    exigir_ffmpeg()
    m = marca(a.marca)
    c = cores(m, a.estilo, a.unidade)
    tmp = Path(tempfile.mkdtemp(prefix="engaja_reels_"))
    src = resolver_entrada(a.entrada, tmp)
    w, h = tamanho_video(src)
    total = duracao(src)
    ini = a.inicio or 0.0
    dur = a.duracao or max(0.1, total - ini)
    fonte_video = m.get("fonte_video", "Poppins-Bold.ttf")
    shutil.copy(FONTES / fonte_video, tmp / "f.ttf")
    shutil.copy(FONTES / "Poppins-SemiBold.ttf", tmp / "selo.ttf")

    filtros = [_filtro_vertical(w, h)]
    if a.realcar:
        filtros.append("eq=brightness=0.05:contrast=1.12:saturation=1.08")
    if not a.sem_tarja:
        selo = ff_texto(a.selo or m.get("selo", ""))
        filtros.append(f"drawbox=x=80:y=150:w=4:h=44:color={ff_cor(c['detalhe'])}:t=fill")
        filtros.append(f"drawtext=fontfile=selo.ttf:text='{selo}':x=100:y=156:fontsize=30:fontcolor={ff_cor(c['detalhe'])}:"
                       f"shadowcolor=black@0.6:shadowx=2:shadowy=2")
    if a.gancho:
        linhas = [l.strip() for l in a.gancho.split("|") if l.strip()][:3]
        y0, alt = 1280, 320
        filtros.append(f"drawbox=x=0:y={y0}:w=1080:h={alt}:color={ff_cor(c['fundo'])}@0.82:t=fill")
        filtros.append(f"drawbox=x=80:y={y0 + 34}:w=110:h=5:color={ff_cor(c['destaque'])}:t=fill")
        tam = 58 if max(len(l) for l in linhas) <= 26 else 48
        for i, l in enumerate(linhas):
            filtros.append(f"drawtext=fontfile=f.ttf:text='{ff_texto(l)}':x=80:y={y0 + 70 + i * int(tam * 1.25)}:"
                           f"fontsize={tam}:fontcolor={ff_cor(c['titulo'])}")
        filtros.append(f"drawtext=fontfile=selo.ttf:text='{ff_texto(m['handle'])}':x=80:y={y0 + alt - 52}:fontsize=26:"
                       f"fontcolor={ff_cor(c['detalhe'])}")

    srt = None
    if a.srt:
        srt = Path(a.srt).expanduser()
    elif a.legendas:
        print("Gerando legenda automatica do trecho...")
        _, segs, _ = transcrever_arquivo(src, a.idioma, True, tmp, ini, dur)
        if segs:
            srt = tmp / "leg.srt"
            srt.write_text(segmentos_para_srt(segs, 32, 2), encoding="utf-8")
        else:
            print("(sem tempos da transcricao - video sai sem legenda queimada)")
    if srt:
        if srt.parent != tmp:
            shutil.copy(srt, tmp / "leg.srt")
        margem_v = 100 if a.gancho else 95
        estilo = (f"FontName={_familia_fonte(fonte_video)},Fontsize=11,Bold=1,PrimaryColour=&H00FFFFFF,"
                  f"OutlineColour=&H00000000,BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV={margem_v}")
        filtros.append(f"subtitles=leg.srt:fontsdir=.:force_style='{estilo}'")

    destino = Path(a.saida) if a.saida else pasta_saida("reels")
    destino.mkdir(parents=True, exist_ok=True)
    arq = nome_livre(destino, f"{a.marca}_reels_{src.stem}", ".mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", str(ini), "-i", str(src), "-t", str(dur),
           "-vf", ",".join(filtros), "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-r", "30", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(arq)]
    print("Renderizando o Reels...")
    rodar(cmd, cwd=str(tmp))
    print(f"Reels salvo em: {arq}  (1080x1920, {dur:.1f}s)")


# ================================================================ SLIDES (fotos/cards -> video)
def cmd_slides(a):
    exigir_ffmpeg()
    m = marca(a.marca)
    c = cores(m, a.estilo, a.unidade)
    imgs = []
    for padrao in a.imagens:
        p = Path(padrao).expanduser()
        if p.is_dir():
            imgs += sorted(x for x in p.iterdir() if x.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"))
        elif p.exists():
            imgs.append(p)
    if not imgs:
        falha("Nenhuma imagem encontrada.")
    tmp = Path(tempfile.mkdtemp(prefix="engaja_slides_"))
    shutil.copy(FONTES / "Poppins-SemiBold.ttf", tmp / "selo.ttf")
    d, tr = a.segundos, min(0.6, a.segundos / 3)
    cmd = ["ffmpeg", "-y", "-v", "error"]
    for im in imgs:
        cmd += ["-loop", "1", "-t", str(d), "-i", str(im)]
    if a.musica:
        cmd += ["-i", str(Path(a.musica).expanduser())]
    partes = []
    for i in range(len(imgs)):
        partes.append(f"[{i}:v]split[b{i}][f{i}];"
                      f"[b{i}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:2,eq=brightness=-0.12[bg{i}];"
                      f"[f{i}]scale=1080:1920:force_original_aspect_ratio=decrease[fg{i}];"
                      f"[bg{i}][fg{i}]overlay=(W-w)/2:(H-h)/2,setsar=1,fps=30,format=yuv420p[v{i}]")
    atual, deslocamento = "v0", d - tr
    for i in range(1, len(imgs)):
        saida = f"x{i}"
        partes.append(f"[{atual}][v{i}]xfade=transition={a.transicao}:duration={tr}:offset={deslocamento:.2f}[{saida}]")
        atual, deslocamento = saida, deslocamento + d - tr
    total = d * len(imgs) - tr * (len(imgs) - 1)
    marca_dagua = (f"drawtext=fontfile=selo.ttf:text='{ff_texto(m['handle'])}':x=w-tw-70:y=150:fontsize=28:"
                   f"fontcolor={ff_cor(c['detalhe'])}:shadowcolor=black@0.6:shadowx=2:shadowy=2")
    partes.append(f"[{atual}]{marca_dagua}[vout]" if not a.sem_assinatura else f"[{atual}]null[vout]")
    cmd += ["-filter_complex", ";".join(partes), "-map", "[vout]"]
    if a.musica:
        ai = len(imgs)
        cmd += ["-map", f"{ai}:a", "-af", f"afade=t=in:d=0.8,afade=t=out:st={max(0, total - 1.5):.2f}:d=1.5", "-c:a", "aac", "-b:a", "160k"]
    destino = Path(a.saida) if a.saida else pasta_saida("reels")
    destino.mkdir(parents=True, exist_ok=True)
    arq = nome_livre(destino, f"{a.marca}_slides", ".mp4")
    cmd += ["-t", f"{total:.2f}", "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(arq)]
    print(f"Montando {len(imgs)} imagens ({total:.1f}s)...")
    rodar(cmd, cwd=str(tmp))
    print(f"Video salvo em: {arq}")


# ================================================================ IMAGEM (restaurar / montagem / gerar)
# Geracao por texto: /images/generations (FLUX na NVIDIA funciona no plano gratuito).
# Edicao com foto de referencia: /images/edits - no OmniRoute so funciona com provedores de
# edicao (Codex/ChatGPT, Adobe Firefly ou um provedor compativel OpenAI). Se nenhum estiver
# conectado, a restauracao usa o modo local (sem IA) e a montagem avisa o que falta.
MODELOS_GERAR = ["nvidia/black-forest-labs/flux.1-dev", "nvidia/black-forest-labs/flux.1-schnell",
                 "cloudflare-ai/@cf/black-forest-labs/flux-1-schnell", "gemini/gemini-3.1-flash-image-preview",
                 "openrouter/google/gemini-3.1-flash-image-preview"]
MODELOS_EDITAR = ["cxa/gpt-image-1", "codex/gpt-image-1", "adobe-firefly/firefly-image-4",
                  "gemini/gemini-3.1-flash-image-preview"]


def _png_bytes(caminho, lado=1536):
    from PIL import Image, ImageOps
    import io
    im = ImageOps.exif_transpose(Image.open(Path(caminho).expanduser())).convert("RGB")
    im.thumbnail((lado, lado))
    buf = io.BytesIO()
    im.save(buf, "PNG")
    return buf.getvalue()


def _extrair_imagens(resp):
    achadas = []
    if isinstance(resp, dict):
        for x in resp.get("data") or []:
            if isinstance(x, dict) and x.get("b64_json"):
                achadas.append(("b64", x["b64_json"]))
            elif isinstance(x, dict) and x.get("url"):
                achadas.append(("url", x["url"]))
    return achadas


def _salvar_imagem(item, destino):
    tipo, valor = item
    if tipo == "b64":
        destino.write_bytes(base64.b64decode(valor))
    elif valor.startswith("data:image"):
        destino.write_bytes(base64.b64decode(valor.split(",", 1)[1]))
    else:
        with urllib.request.urlopen(valor, timeout=120) as r:
            destino.write_bytes(r.read())
    return destino


def _tamanho(formato):
    return {"feed": "896x1120", "story": "768x1344", "quadrado": "1024x1024", "paisagem": "1344x768"}.get(formato, "1024x1024")


def gerar_por_texto(prompt, nome_base, sub, modelo=None, formato="quadrado"):
    erros = []
    for mod in ([modelo] if modelo else MODELOS_GERAR):
        print(f"Tentando {mod} ...")
        st, d = post_json("/images/generations", {"model": mod, "prompt": prompt, "n": 1, "size": _tamanho(formato),
                                                   "response_format": "b64_json"}, 240)
        imgs = _extrair_imagens(d) if st == 200 else []
        if imgs:
            arq = _salvar_imagem(imgs[0], nome_livre(pasta_saida(sub), nome_base, ".png"))
            print(f"Imagem salva em: {arq}  (modelo {mod})")
            return arq
        erros.append(f"{mod}: HTTP {st} {str(d)[:140]}")
    falha("Nenhum gerador de imagem respondeu agora.\n  " + "\n  ".join(erros))


def editar_com_referencia(prompt, referencias, nome_base, sub, modelo=None):
    """Tenta provedores de edicao. Retorna o arquivo salvo ou None (sem provedor disponivel)."""
    arquivos = [("image[]" if len(referencias) > 1 else "image", (f"ref{i}.png", _png_bytes(r), "image/png"))
                for i, r in enumerate(referencias)]
    for mod in ([modelo] if modelo else MODELOS_EDITAR):
        st, d = post_multipart("/images/edits", {"model": mod, "prompt": prompt, "n": "1", "response_format": "b64_json"}, arquivos, 300)
        imgs = _extrair_imagens(d) if st == 200 else []
        if imgs:
            arq = _salvar_imagem(imgs[0], nome_livre(pasta_saida(sub), nome_base, ".png"))
            print(f"Imagem salva em: {arq}  (modelo {mod})")
            return arq
        print(f"  {mod}: indisponivel (HTTP {st})")
    return None


def restauracao_local(foto, colorir=False):
    """Restauracao basica SEM IA: reduz ruido/poeira, corrige contraste, nitidez leve, amplia 2x."""
    from PIL import Image, ImageOps, ImageFilter, ImageEnhance, ImageStat
    im = ImageOps.exif_transpose(Image.open(Path(foto).expanduser()))
    rgb = im.convert("RGB")
    r, g, b = ImageStat.Stat(rgb).mean
    pb = im.mode in ("L", "LA") or (abs(r - g) < 8 and abs(g - b) < 8)
    im = rgb
    if max(im.size) < 2000:
        im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    im = im.filter(ImageFilter.MedianFilter(3))
    im = ImageOps.autocontrast(im, cutoff=1)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=90, threshold=3))
    if pb and not colorir:
        im = ImageOps.grayscale(im).convert("RGB")
    arq = nome_livre(pasta_saida("fotos"), Path(foto).stem + "_restaurada_basica", ".png")
    im.save(arq, "PNG")
    return arq


AVISO_EDICAO = ("Para restauracao com IA e montagem mantendo o rosto, falta um provedor de EDICAO de imagem no OmniRoute.\n"
                "Opcoes: (1) conectar 'OpenAI Codex' com uma conta ChatGPT (Plus) em Provedores; (2) Adobe Firefly;\n"
                "(3) fazer manualmente no app Gemini (gemini.google.com) ou no Google AI Studio, no navegador.")


def cmd_restaurar(a):
    extra = ("Colorize com cores naturais e realistas, coerentes com a epoca." if a.colorir
             else "Mantenha o esquema de cores original (preto e branco ou sepia continua assim).")
    prompt = ("Restaure esta fotografia antiga com qualidade profissional: remova riscos, poeira, manchas, rasgos, dobras e ruido; "
              "recupere nitidez e detalhes; corrija desbotamento, contraste e exposicao. PRESERVE EXATAMENTE a identidade de cada "
              "pessoa (rosto, tracos, expressao, rugas, marcas, idade aparente, cabelo, roupas, pose, enquadramento). Nao embeleze, "
              "nao rejuvenesca, nao adicione nem remova nada. " + extra + (" " + a.instrucoes if a.instrucoes else ""))
    arq = None if a.local else editar_com_referencia(prompt, [a.foto], Path(a.foto).stem + "_restaurada_ia", "fotos", a.modelo)
    if not arq:
        arq = restauracao_local(a.foto, a.colorir)
        print(f"Restauracao BASICA (sem IA) salva em: {arq}")
        print("Ela limpa ruido/poeira, corrige contraste e amplia 2x. Riscos grandes, rasgos e colorizacao precisam de IA.")
        if not a.local:
            print("\n" + AVISO_EDICAO)
    print("Compare com a original antes de usar.")


def cmd_montagem(a):
    formato = {"feed": "vertical 4:5", "story": "vertical 9:16", "quadrado": "quadrado 1:1", "paisagem": "horizontal 16:9"}[a.formato]
    prompt = (f"As fotos anexadas sao REFERENCIA DE IDENTIDADE de uma pessoa real. Crie uma fotografia nova e realista, formato {formato}: "
              f"{a.cena}. Mantenha a pessoa reconhecivel com fidelidade maxima: formato do rosto, olhos, sobrancelhas, nariz, boca, "
              "sorriso, dentes, tom de pele, sinais, cabelo, idade aparente, biotipo e trejeitos/expressoes caracteristicos. "
              "Nao idealize, nao mude etnia, idade ou tracos, sem filtro de beleza. Luz e perspectiva coerentes; maos e proporcoes "
              "naturais. Sem texto, logotipos ou marca d'agua.")
    arq = editar_com_referencia(prompt, a.referencias, "montagem", "fotos", a.modelo)
    if not arq:
        falha("Nenhum provedor de edicao com referencia disponivel agora - a montagem nao pode manter o rosto sem ele.\n" + AVISO_EDICAO)
    print("Lembrete: use so com fotos suas ou de quem autorizou; em perfis comerciais, identifique como imagem criada com IA.")


def cmd_imagem(a):
    gerar_por_texto(a.descricao + ". No text, no watermark.", "imagem", "imagens", a.modelo, a.formato)


# ================================================================ VIDEO IA (experimental)
def cmd_video_ia(a):
    _, _, corpo = _req("/models")
    try:
        ids = [x["id"] for x in json.loads(corpo)["data"]]
    except Exception:
        ids = []
    candidatos = [a.modelo] if a.modelo else [i for i in ids if re.search(r"veo|seedance|kling|wan|video", i, re.I)]
    if not candidatos:
        falha("Nenhum modelo de video disponivel no OmniRoute.")
    erros = []
    for mod in candidatos:
        print(f"Tentando {mod} (pode levar alguns minutos)...")
        st, d = post_json("/videos/generations", {"model": mod, "prompt": a.descricao, "aspect_ratio": "9:16",
                                                   "duration": a.segundos}, 900)
        if st not in (200, 201, 202):
            erros.append(f"{mod}: HTTP {st} {str(d)[:160]}")
            continue
        # pode vir pronto ou como tarefa assincrona
        job = d.get("id") or d.get("task_id")
        for _ in range(60):
            urls = [v for t, v in _extrair_imagens(d)] + re.findall(r"https?://[^\s\"']+\.(?:mp4|webm|mov)[^\s\"']*", json.dumps(d))
            b64 = d.get("data", [{}])[0].get("b64_json") if isinstance(d.get("data"), list) and d["data"] else None
            if b64 or urls:
                destino = nome_livre(pasta_saida("videos-ia"), "video_ia", ".mp4")
                if b64:
                    destino.write_bytes(base64.b64decode(b64))
                else:
                    with urllib.request.urlopen(urls[0], timeout=300) as r:
                        destino.write_bytes(r.read())
                print(f"Video salvo em: {destino}\nLembrete: identifique como conteudo criado com IA.")
                return
            if not job:
                break
            time.sleep(10)
            for rota in (f"/videos/generations/{job}", f"/videos/{job}"):
                st2, _, c2 = _req(rota)
                if st2 == 200:
                    d = json.loads(c2)
                    break
            if str(d.get("status", "")).lower() in ("failed", "error"):
                erros.append(f"{mod}: falhou ({d.get('error')})")
                break
        else:
            erros.append(f"{mod}: tempo esgotado")
    falha("Nenhum gerador de video respondeu (os gratuitos sao instaveis).\n  " + "\n  ".join(erros))


# ================================================================ NUVEM (Google Drive / iCloud)
def pastas_nuvem():
    casa = Path.home()
    achadas = {}
    if platform.system() == "Darwin":
        for g in sorted((casa / "Library" / "CloudStorage").glob("GoogleDrive-*")):
            for sub in ("Meu Drive", "My Drive"):
                if (g / sub).exists():
                    achadas.setdefault("drive", g / sub)
        ic = casa / "Library" / "Mobile Documents" / "com~apple~CloudDocs"
        if ic.exists():
            achadas["icloud"] = ic
    else:
        for letra in "DEFGHIJKLMNOPQRSTUVWXYZ":
            for sub in ("Meu Drive", "My Drive"):
                p = Path(f"{letra}:/") / sub
                try:
                    if p.exists():
                        achadas.setdefault("drive", p)
                except OSError:
                    pass
        for p in (casa / "Google Drive", casa / "Meu Drive", casa / "My Drive"):
            if p.exists():
                achadas.setdefault("drive", p)
        for p in (casa / "iCloudDrive", casa / "iCloud Drive"):
            if p.exists():
                achadas["icloud"] = p
    achadas["local"] = SAIDA_PADRAO
    return achadas


def cmd_nuvem(a):
    pastas = pastas_nuvem()
    if a.acao == "listar":
        print("Pastas encontradas neste computador:")
        for k, v in pastas.items():
            print(f"  {k:7s} -> {v}")
        if "drive" not in pastas:
            print("  drive   -> NAO encontrado (instale o 'Google Drive para computador' e faça login)")
        if "icloud" not in pastas:
            print("  icloud  -> NAO encontrado (" + ("ative o iCloud Drive em Ajustes" if platform.system() == "Darwin"
                                                    else "instale o 'iCloud para Windows' (Microsoft Store)") + ")")
        print(f"\nSaidas das skills vao para: {CFG.get('saida')}")
        return
    if a.acao == "saida":
        alvo = a.destino or "local"
        if alvo not in pastas:
            falha(f"'{alvo}' nao encontrado neste computador. Rode: engaja.py nuvem listar")
        nova = pastas[alvo] / "Engaja-Saidas" if alvo != "local" else SAIDA_PADRAO
        nova.mkdir(parents=True, exist_ok=True)
        arq = AQUI / "config.json"
        cfg = json.loads(arq.read_text(encoding="utf-8-sig")) if arq.exists() else {}
        cfg["saida"] = str(nova)
        arq.write_text(json.dumps(cfg, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"Pronto: cards, reels, fotos e transcricoes passam a ser salvos em {nova}")
        return
    if a.acao == "copiar":
        if not a.origem or not a.destino:
            falha("Uso: engaja.py nuvem copiar <arquivo_ou_pasta> --para drive|icloud|local [--pasta Sub/Pasta]")
        if a.destino not in pastas:
            falha(f"'{a.destino}' nao encontrado neste computador. Rode: engaja.py nuvem listar")
        origem = Path(a.origem).expanduser()
        if not origem.exists():
            falha(f"Origem nao existe: {origem}")
        alvo = pastas[a.destino] / (a.pasta or "Engaja")
        alvo.mkdir(parents=True, exist_ok=True)
        copiados = 0
        itens = [origem] if origem.is_file() else [p for p in origem.rglob("*") if p.is_file()]
        for f in itens:
            rel = f.name if origem.is_file() else f.relative_to(origem)
            dest = alvo / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.exists():
                dest = nome_livre(dest.parent, dest.stem, dest.suffix)
            shutil.copy2(f, dest)
            copiados += 1
        print(f"{copiados} arquivo(s) copiado(s) para {alvo} (a original foi mantida; a sincronizacao e feita pelo app da nuvem).")


# ================================================================ DIAGNOSTICO
def cmd_registrar(a):
    """Acrescenta uma entrega no historico.md da marca (Engaja-Central) e mostra a prova."""
    hist = Path.home() / "Documents" / "Engaja-Central" / "marcas" / a.marca / "historico.md"
    if not hist.exists():
        falha(f"historico.md nao encontrado: {hist}")
    data = a.data or __import__("datetime").date.today().isoformat()
    linha = f"- {data} | {a.formato} | {a.tema} | {a.arquivo}"
    texto = hist.read_text(encoding="utf-8")
    if linha in texto:
        print(f"Ja registrado em {hist}:\n{linha}")
        return
    with hist.open("a", encoding="utf-8") as h:
        h.write(("" if texto.endswith("\n") else "\n") + linha + "\n")
    print(f"Registrado em {hist}:\n{hist.read_text(encoding='utf-8').rstrip().splitlines()[-1]}")


def cmd_diagnostico(a):
    print(f"Python {platform.python_version()} | {platform.system()}")
    for prog in ("ffmpeg", "ffprobe"):
        print(f"{prog:8s}: {'ok' if shutil.which(prog) else 'FALTA'}")
    for mod in ("PIL", "yt_dlp"):
        try:
            __import__(mod)
            print(f"{mod:8s}: ok")
        except ImportError:
            print(f"{mod:8s}: FALTA (python -m pip install --user {'pillow' if mod == 'PIL' else 'yt-dlp'})")
    print(f"fontes  : {len(list(FONTES.glob('*.ttf')))} em {FONTES}")
    print(f"servidor: {CFG['base']}")
    st, _, corpo = _req("/models", timeout=30)
    print(f"OmniRoute: {'ok' if st == 200 else 'HTTP ' + str(st)}")
    print(f"saidas  : {CFG.get('saida')}")


# ================================================================ MENU
def main():
    p = argparse.ArgumentParser(prog="engaja.py", description="Skills do Engaja (Continue/VS Code)")
    s = p.add_subparsers(dest="cmd", required=True)
    nomes_marcas = [k for k in MARCAS if not k.startswith("_")]

    x = s.add_parser("pesquisar", help="busca na internet")
    x.add_argument("consulta"); x.add_argument("-n", "--quantidade", type=int, default=6)
    x.set_defaults(f=cmd_pesquisar)

    x = s.add_parser("transcrever", help="video/audio (arquivo ou link proprio) -> .txt + .srt")
    x.add_argument("entrada"); x.add_argument("--idioma", default="pt"); x.add_argument("--saida")
    x.add_argument("--max-chars", type=int, default=42)
    x.set_defaults(f=cmd_transcrever)

    x = s.add_parser("reels", help="video gravado -> Reels 9:16 com tarja e legenda")
    x.add_argument("entrada"); x.add_argument("--marca", choices=nomes_marcas, required=True)
    x.add_argument("--inicio", type=float); x.add_argument("--duracao", type=float)
    x.add_argument("--gancho", help="texto da tarja; use | para quebrar linha (max 3)")
    x.add_argument("--legendas", action="store_true", help="transcreve e queima legenda automatica")
    x.add_argument("--srt", help="usar este .srt em vez de transcrever"); x.add_argument("--idioma", default="pt")
    x.add_argument("--estilo"); x.add_argument("--unidade"); x.add_argument("--selo")
    x.add_argument("--sem-tarja", action="store_true"); x.add_argument("--realcar", action="store_true")
    x.add_argument("--saida")
    x.set_defaults(f=cmd_reels)

    x = s.add_parser("slides", help="fotos/cards -> video vertical com transicoes e musica")
    x.add_argument("imagens", nargs="+", help="arquivos ou uma pasta"); x.add_argument("--marca", choices=nomes_marcas, required=True)
    x.add_argument("--segundos", type=float, default=3.0); x.add_argument("--musica")
    x.add_argument("--transicao", default="fade", help="fade, slideleft, smoothleft, circleopen, dissolve...")
    x.add_argument("--sem-assinatura", action="store_true", help="nao escreve o @ da marca no topo")
    x.add_argument("--estilo"); x.add_argument("--unidade"); x.add_argument("--saida")
    x.set_defaults(f=cmd_slides)

    x = s.add_parser("card", help="card PNG da marca")
    x.add_argument("--marca", choices=nomes_marcas, required=True); x.add_argument("--titulo", required=True)
    x.add_argument("--texto"); x.add_argument("--foto"); x.add_argument("--formato", choices=["feed", "story", "quadrado"], default="feed")
    x.add_argument("--estilo"); x.add_argument("--unidade"); x.add_argument("--selo")
    x.add_argument("--ia", action="store_true", help="marca 'Imagem criada com IA'"); x.add_argument("--saida")
    x.add_argument("--sem-logo", action="store_true", help="usa o selo em texto em vez do logo")
    x.set_defaults(f=cmd_card)

    x = s.add_parser("restaurar-foto", help="restaura foto antiga")
    x.add_argument("foto"); x.add_argument("--colorir", action="store_true"); x.add_argument("--instrucoes"); x.add_argument("--modelo")
    x.add_argument("--local", action="store_true", help="so restauracao basica, sem IA")
    x.set_defaults(f=cmd_restaurar)

    x = s.add_parser("montagem-foto", help="nova cena a partir de fotos de referencia, mantendo o rosto")
    x.add_argument("referencias", nargs="+"); x.add_argument("--cena", required=True)
    x.add_argument("--formato", choices=["feed", "story", "quadrado", "paisagem"], default="feed"); x.add_argument("--modelo")
    x.set_defaults(f=cmd_montagem)

    x = s.add_parser("imagem", help="gera imagem a partir de texto")
    x.add_argument("descricao"); x.add_argument("--modelo")
    x.add_argument("--formato", choices=["feed", "story", "quadrado", "paisagem"], default="quadrado")
    x.set_defaults(f=cmd_imagem)

    x = s.add_parser("video-ia", help="video gerado por IA (experimental)")
    x.add_argument("descricao"); x.add_argument("--segundos", type=int, default=6); x.add_argument("--modelo")
    x.set_defaults(f=cmd_video_ia)

    x = s.add_parser("nuvem", help="Google Drive / iCloud: listar, copiar, definir pasta de saida")
    x.add_argument("acao", choices=["listar", "copiar", "saida"]); x.add_argument("origem", nargs="?")
    x.add_argument("--para", dest="destino", choices=["drive", "icloud", "local"]); x.add_argument("--pasta")
    x.set_defaults(f=cmd_nuvem)

    x = s.add_parser("registrar", help="registra uma entrega no historico.md da marca (Engaja-Central)")
    x.add_argument("--marca", choices=nomes_marcas, required=True); x.add_argument("--formato", required=True)
    x.add_argument("--tema", required=True); x.add_argument("--arquivo", required=True); x.add_argument("--data")
    x.set_defaults(f=cmd_registrar)

    x = s.add_parser("diagnostico", help="confere dependencias e conexao")
    x.set_defaults(f=cmd_diagnostico)

    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
