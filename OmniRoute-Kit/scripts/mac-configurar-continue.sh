#!/bin/bash
# ============================================================
#  Configura a extensão Continue (VS Code) num Mac CLIENTE
#  Uso:  bash mac-configurar-continue.sh                 (usa o IP padrão 192.168.0.22)
#        bash mac-configurar-continue.sh 192.168.0.50    (outro IP de servidor)
#  Usa o modelo em ../continue/config.template.yaml
# ============================================================
set -e
IP="${1:-192.168.0.22}"
CHAVE="${2:-sk-8832d526e9ee2d05-8b9813-58d9f0d7}"
KIT="$(cd "$(dirname "$0")/.." && pwd)"
TPL="$KIT/continue/config.template.yaml"
BASE="http://$IP:20128/v1"
TOOLS="http://$IP:20129/mcp?key=$CHAVE"
DIR="$HOME/.continue"; F="$DIR/config.yaml"; RC="$DIR/.continuerc.json"
STAMP="$(date +%Y%m%d_%H%M%S)"

[ -f "$TPL" ] || { echo "Modelo não encontrado: $TPL"; exit 1; }
mkdir -p "$DIR/_backups"
if [ -f "$F" ]; then cp "$F" "$DIR/_backups/config_$STAMP.yaml"; echo "Backup do config anterior: $DIR/_backups/config_$STAMP.yaml"; fi
SKILLS="python3 \"$KIT/skills/engaja.py\""
sed -e "s|{{BASE}}|$BASE|g" -e "s|{{KEY}}|$CHAVE|g" -e "s|{{TOOLS_URL}}|$TOOLS|g" -e "s|{{SKILLS}}|$SKILLS|g" -e "s|{{CENTRAL}}|$HOME/Documents/Engaja-Central|g" -e "s|{{PLAYLIST}}|python3 \"$KIT/skills/playlist.py\"|g" "$TPL" > "$F"
SAIDA=""
if [ -f "$KIT/skills/config.json" ]; then
  SAIDA="$(sed -n 's/.*"saida"[^"]*"\([^"]*\)".*/\1/p' "$KIT/skills/config.json" | head -n1)"
fi
case "$SAIDA" in /*) ;; *) SAIDA="" ;; esac   # caminho do Windows nao serve no Mac
printf '{\n  "base": "%s",\n  "key": "%s",\n  "saida": "%s"\n}\n' "$BASE" "$CHAVE" "$SAIDA" > "$KIT/skills/config.json"
if ! /usr/bin/ruby -ryaml -e 'YAML.load_file(ARGV[0])' "$F" 2>/dev/null; then
  echo "ERRO: o config gerado tem erro de formato (YAML). Voltando o anterior."
  /usr/bin/ruby -ryaml -e 'YAML.load_file(ARGV[0])' "$F" 2>&1 | grep -v warning | head -2
  [ -f "$DIR/_backups/config_$STAMP.yaml" ] && cp "$DIR/_backups/config_$STAMP.yaml" "$F"
  exit 1
fi
echo "Continue configurado: $F  (servidor $BASE)"
python3 "$KIT/scripts/mac-ligar-navegador-continue.py" || true   # navegador (Playwright) para o Agent

[ -f "$RC" ] && cp "$RC" "$DIR/_backups/.continuerc_$STAMP.json"
printf '{\n  "disableIndexing": true\n}\n' > "$RC"
echo "Indexação do projeto desligada (mais leve no Mac de 4 GB)."

if curl -s -m 10 -o /dev/null -w "%{http_code}" -H "Authorization: Bearer $CHAVE" "$BASE/models" | grep -q 200; then
  echo "OmniRoute OK."
else
  echo "Não consegui falar com $BASE (servidor ligado? mesma rede? firewall?)."
fi
if curl -s -m 10 "http://$IP:20129/saude" | grep -q ok; then
  echo "Ferramentas (busca web/memória) OK."
else
  echo "Ferramentas na porta 20129 não responderam (busca web/memória ficam indisponíveis)."
fi

echo ""
echo "Faltam 2 passos manuais no VS Code:"
echo " 1) Extensões (Cmd+Shift+X) > buscar 'Continue' > Instalar"
echo " 2) Cmd+Shift+P > 'Abrir Configurações do Usuário (JSON)' > colar logo após a primeira { :"
echo '    "continue.telemetryEnabled": false,'
echo '    "continue.enableQuickActions": true,'
echo '    "continue.enableNextEdit": false,'
echo '    "continue.enableTabAutocomplete": true,'
echo '    "continue.pauseTabAutocompleteOnBattery": true,'
echo "    Salve (Cmd+S) e reinicie o VS Code."
