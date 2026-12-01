#!/bin/bash
# ============================================================
#  Instala o que as skills do Engaja precisam (Mac)
#  Uso: bash ~/Documents/OmniRoute-Kit/skills/instalar-mac.sh
# ============================================================
AQUI="$(cd "$(dirname "$0")" && pwd)"
echo "== Python 3 =="
if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 não encontrado. Rode: xcode-select --install   (ou instale em python.org) e depois este script de novo."
  exit 1
fi
python3 --version
echo "== Bibliotecas (Pillow, yt-dlp) =="
python3 -m pip install --user --upgrade pillow yt-dlp || python3 -m pip install --user --upgrade --break-system-packages pillow yt-dlp
echo "== ffmpeg =="
if ! command -v ffmpeg >/dev/null 2>&1; then
  if command -v brew >/dev/null 2>&1; then
    brew install ffmpeg
  else
    echo "Homebrew não encontrado. Instale em https://brew.sh e depois rode: brew install ffmpeg"
  fi
else
  echo "ffmpeg ok"
fi
echo "== Diagnóstico =="
python3 "$AQUI/engaja.py" diagnostico
