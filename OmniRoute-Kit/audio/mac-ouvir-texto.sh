#!/bin/bash
# ============================================================
#  Lê em voz alta o texto copiado (voz Luciana, português do Brasil) - Mac
#  Uso: copie a resposta do Continue e rode:  bash mac-ouvir-texto.sh
#  Para parar: Ctrl+C
#  Alternativa sem script: selecione o texto e use Option+Esc
#  (ative em Ajustes do Sistema > Acessibilidade > Conteúdo Falado > Falar seleção)
# ============================================================
TEXTO="$(pbpaste)"
[ -n "$TEXTO" ] || { echo "Nada copiado. Copie um texto e tente de novo."; exit 0; }
TEXTO="$(printf '%s' "$TEXTO" | sed -E 's/[#*_`>|]//g; s/\[([^]]+)\]\([^)]+\)/\1/g')"
VOZ="Luciana"
say -v '?' | grep -q "^Luciana" || VOZ=""
if [ -n "$VOZ" ]; then printf '%s' "$TEXTO" | say -v "$VOZ"; else printf '%s' "$TEXTO" | say; fi
