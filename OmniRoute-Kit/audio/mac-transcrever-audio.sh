#!/bin/bash
# ============================================================
#  Transcreve um arquivo de áudio para texto (Whisper via OmniRoute) - Mac
#  Uso:  bash mac-transcrever-audio.sh "/caminho/audio.ogg"
#        bash mac-transcrever-audio.sh            (abre janela para escolher o arquivo)
#  Resultado: texto copiado (Cmd+V no Continue) + arquivo .txt ao lado do áudio.
#  Formatos: mp3, m4a, wav, ogg/opus (WhatsApp), webm, mp4, flac. Limite: 25 MB.
# ============================================================
IP="${IP:-192.168.0.22}"
CHAVE="${CHAVE:-sk-8832d526e9ee2d05-8b9813-58d9f0d7}"
ARQ="$1"
if [ -z "$ARQ" ]; then
  ARQ="$(osascript -e 'POSIX path of (choose file with prompt "Escolha o áudio para transcrever")' 2>/dev/null)" || exit 0
fi
[ -f "$ARQ" ] || { echo "Arquivo não encontrado: $ARQ"; exit 1; }
TAM=$(stat -f%z "$ARQ")
[ "$TAM" -le 26214400 ] || { echo "Arquivo maior que 25 MB. Corte ou comprima o áudio antes."; exit 1; }
NOME="$(basename "$ARQ")"; case "$NOME" in *.opus) NOME="${NOME%.opus}.ogg";; esac

echo "Transcrevendo $(basename "$ARQ") ..."
TEXTO=""
for MODELO in groq/whisper-large-v3-turbo groq/whisper-large-v3 openrouter/openai/whisper-large-v3-turbo nvidia/openai/whisper-large-v3; do
  RESP="$(curl -s -m 300 -w '\n%{http_code}' "http://$IP:20128/v1/audio/transcriptions" \
    -H "Authorization: Bearer $CHAVE" -F "file=@$ARQ;filename=$NOME" -F "model=$MODELO" -F "language=pt")"
  CODE="$(echo "$RESP" | tail -n1)"; CORPO="$(echo "$RESP" | sed '$d')"
  if [ "$CODE" = "200" ]; then
    TEXTO="$(printf '%s' "$CORPO" | /usr/bin/osascript -l JavaScript -e 'function run(a){return JSON.parse(a[0]).text.trim()}' "$CORPO")"
    echo "Modelo: $MODELO"; break
  fi
  echo "  $MODELO falhou (HTTP $CODE), tentando o próximo..."
done
[ -n "$TEXTO" ] || { echo "Não consegui transcrever. Confira se o OmniRoute está ligado."; exit 1; }

TXT="${ARQ%.*}.txt"; [ -e "$TXT" ] && TXT="${ARQ%.*}_transcricao_$(date +%H%M%S).txt"
printf '%s\n' "$TEXTO" > "$TXT"
printf '%s' "$TEXTO" | pbcopy
echo ""; echo "$TEXTO"; echo ""
echo "Texto copiado (Cmd+V no Continue) e salvo em: $TXT"
