"""Coloca a VOZ CLONADA do Wagner em um video (ex.: videos do TikTok Shop).
Uso:
  py voz_wagner.py <video.mp4>              -> transcreve, abre o texto pra revisar, depois dubla (tudo num comando)
  py voz_wagner.py <video.mp4> --transcrever -> so transcreve (gera falas.json pra revisar)
  py voz_wagner.py <video.mp4> --dublar      -> so dubla, usando o falas.json ja revisado
  opcoes: --sem-pausa (nao espera revisao)  --modelo small|medium
Pasta de trabalho: E:\\Engaja-Central\\producao\\videos\\voz-wagner\\<nome-do-video>\\
Nunca apaga nem sobrescreve: o video original e copiado; se a saida ja existir, cria -v2, -v3..."""
import os, sys, json, shutil, subprocess, argparse

BASE = r"E:\Engaja-Central\producao\videos\voz-wagner"
CHAT = r"E:\Engaja-Central\_ferramentas\chatterbox"
PY_CHAT = os.path.join(CHAT, ".venv", "Scripts", "python.exe")
DUBLAR = os.path.join(CHAT, "dublar_video.py")

ap = argparse.ArgumentParser()
ap.add_argument("video")
ap.add_argument("--transcrever", action="store_true")
ap.add_argument("--dublar", action="store_true")
ap.add_argument("--sem-pausa", action="store_true")
ap.add_argument("--modelo", default="small")
a = ap.parse_args()
fazer_t = a.transcrever or not a.dublar
fazer_d = a.dublar or not a.transcrever

src = os.path.abspath(a.video)
if not os.path.exists(src): sys.exit("video nao encontrado: " + src)
if os.path.basename(src).lower() == "original.mp4":
    pasta = os.path.dirname(src); nome = os.path.basename(pasta)
else:
    nome = os.path.splitext(os.path.basename(src))[0].replace(" ", "-").lower()
    pasta = os.path.join(BASE, nome)
os.makedirs(pasta, exist_ok=True)
orig = os.path.join(pasta, "original.mp4")
if not os.path.exists(orig): shutil.copy2(src, orig)
falas_p = os.path.join(pasta, "falas.json")

if fazer_t:
    if os.path.exists(falas_p):
        print("falas.json ja existe (revisado?) - mantendo:", falas_p)
    else:
        print(f"transcrevendo com faster-whisper ({a.modelo})...", flush=True)
        from faster_whisper import WhisperModel
        m = WhisperModel(a.modelo, device="cpu", compute_type="int8")
        segs, _ = m.transcribe(orig, language="pt", vad_filter=True)
        falas = [[round(s.start, 2), round(s.end, 2), s.text.strip()] for s in segs if s.text.strip()]
        with open(falas_p, "w", encoding="utf-8") as f:
            f.write("[\n" + ",\n".join(" " + json.dumps(x, ensure_ascii=False) for x in falas) + "\n]\n")
        print(f"{len(falas)} falas -> {falas_p}")
    if fazer_d and not a.sem_pausa:
        try: os.startfile(falas_p)
        except Exception: pass
        input("Revise o texto no falas.json (corrija palavras, encurte frases longas), SALVE e aperte Enter para dublar...")

if fazer_d:
    if not os.path.exists(falas_p): sys.exit("falta o falas.json - rode antes com --transcrever")
    json.load(open(falas_p, encoding="utf-8-sig"))  # valida o JSON antes de gastar 20 min
    saida = os.path.join(pasta, f"{nome}-voz-wagner.mp4"); n = 2
    while os.path.exists(saida):
        saida = os.path.join(pasta, f"{nome}-voz-wagner-v{n}.mp4"); n += 1
    print("dublando com a voz do Wagner (CPU, ~2 min por frase)...", flush=True)
    r = subprocess.run([PY_CHAT, DUBLAR, orig, falas_p, saida], cwd=CHAT)
    if r.returncode != 0: sys.exit("erro na dublagem")
    print("\nPRONTO:", saida)
    print("Lembrete: marcar o post como conteudo gerado/alterado por IA.")
