#!/bin/bash
# ============================================================
#  OmniRoute - RESTAURAR o servidor num Mac (versao 2)
#  Para quando o Node.js e o OmniRoute JA estao instalados.
#  Nao instala nada: so restaura os dados do kit, liga e mostra o IP.
#  Uso (Terminal):
#     cd ~/Documents/OmniRoute-Kit/scripts
#     bash mac-restaurar-servidor-v2.sh
# ============================================================
set -e

KIT="$(cd "$(dirname "$0")/.." && pwd)"
BACKUP="$KIT/backup"
DATA="$HOME/.omniroute"
FDIR="$HOME/.omniroute-ferramentas"

echo ""; echo "== 1/5 Conferindo o que ja esta instalado =="
command -v node >/dev/null 2>&1 || { echo "Node.js nao encontrado no Terminal. Instale ou abra um Terminal novo."; exit 1; }
command -v omniroute >/dev/null 2>&1 || { echo "OmniRoute nao encontrado. Rode: npm install -g omniroute  (ou use mac-instalar-servidor.sh)"; exit 1; }
echo "Node $(node --version) | OmniRoute $(omniroute --version 2>/dev/null | tail -n1)"
[ -f "$BACKUP/storage.sqlite" ] || { echo "Nao achei backup/storage.sqlite no kit ($BACKUP)."; exit 1; }
[ -f "$BACKUP/.env" ] || { echo "Nao achei backup/.env no kit. Copie a pasta OmniRoute-Kit inteira (o .env e oculto)."; exit 1; }

echo ""; echo "== 2/5 Parando OmniRoute e Ferramentas (se estiverem rodando) =="
omniroute stop >/dev/null 2>&1 || true
pkill -f "node_modules/omniroute" >/dev/null 2>&1 || true
pkill -f "servidor-ferramentas.mjs" >/dev/null 2>&1 || true
sleep 3

echo ""; echo "== 3/5 Restaurando dados do kit =="
mkdir -p "$DATA" "$FDIR"
STAMP="$(date +%Y%m%d_%H%M%S)"
OLD="$DATA/_backups/antes-da-restauracao-$STAMP"
if ls "$DATA"/storage.sqlite* >/dev/null 2>&1 || [ -f "$DATA/.env" ]; then
  mkdir -p "$OLD"
  mv "$DATA"/storage.sqlite* "$OLD"/ 2>/dev/null || true
  if [ -f "$DATA/.env" ]; then mv "$DATA/.env" "$OLD"/; fi
  echo "Dados que ja existiam neste Mac foram guardados em: $OLD"
fi
cp "$BACKUP/storage.sqlite" "$DATA/"
cp "$BACKUP/.env" "$DATA/"
chmod 600 "$DATA/.env"
cp "$KIT/ferramentas/servidor-ferramentas.mjs" "$FDIR/"
if [ -f "$BACKUP/memoria.json" ]; then
  if [ -f "$FDIR/memoria.json" ]; then cp "$FDIR/memoria.json" "$FDIR/memoria.antes-$STAMP.json"; fi
  cp "$BACKUP/memoria.json" "$FDIR/"
fi
echo "Banco, chave de criptografia e memoria restaurados."

echo ""; echo "== 4/5 Ligando OmniRoute e Ferramentas =="
nohup omniroute serve --no-open > "$DATA/serve.out.log" 2>&1 &
nohup node "$FDIR/servidor-ferramentas.mjs" >> "$FDIR/log.txt" 2>&1 &
OK=0
for i in $(seq 1 45); do
  sleep 2
  if lsof -iTCP:20128 -sTCP:LISTEN >/dev/null 2>&1; then OK=1; break; fi
done
if [ "$OK" = 1 ]; then echo "OmniRoute rodando (porta 20128)."; else echo "OmniRoute nao subiu em 90s. Veja: $DATA/serve.out.log  ou rode: omniroute doctor"; fi
if lsof -iTCP:20129 -sTCP:LISTEN >/dev/null 2>&1; then echo "Ferramentas rodando (porta 20129)."; else echo "Ferramentas nao subiram. Veja: $FDIR/log.txt"; fi

read -r -p "Ligar os dois automaticamente quando voce entrar no Mac? [s/N] " RESP
if [[ "$RESP" =~ ^[sS]$ ]]; then
  LA="$HOME/Library/LaunchAgents"; mkdir -p "$LA"
  NODEBIN="$(command -v node)"; NODEDIR="$(dirname "$NODEBIN")"; OMNI="$(command -v omniroute)"
  cat > "$LA/online.omniroute.server.plist" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>online.omniroute.server</string>
  <key>ProgramArguments</key><array><string>$OMNI</string><string>serve</string><string>--no-open</string></array>
  <key>EnvironmentVariables</key><dict><key>PATH</key><string>$NODEDIR:/usr/local/bin:/opt/homebrew/bin:/usr/bin:/bin</string></dict>
  <key>RunAtLoad</key><true/>
  <key>StandardOutPath</key><string>$DATA/launchd.out.log</string>
  <key>StandardErrorPath</key><string>$DATA/launchd.err.log</string>
</dict></plist>
EOF
  cat > "$LA/online.omniroute.ferramentas.plist" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>online.omniroute.ferramentas</string>
  <key>ProgramArguments</key><array><string>$NODEBIN</string><string>$FDIR/servidor-ferramentas.mjs</string></array>
  <key>RunAtLoad</key><true/>
  <key>StandardOutPath</key><string>$FDIR/log.txt</string>
  <key>StandardErrorPath</key><string>$FDIR/log.txt</string>
</dict></plist>
EOF
  echo "Inicio automatico criado (vale a partir do proximo login)."
  echo "Para desfazer: rm ~/Library/LaunchAgents/online.omniroute.*.plist"
fi

echo ""; echo "== 5/5 Enderecos =="
IP="$(ipconfig getifaddr en0 2>/dev/null || ipconfig getifaddr en1 2>/dev/null || echo 'IP-NAO-ENCONTRADO')"
echo "Painel neste Mac:  http://localhost:20128/dashboard"
echo "API para a rede:   http://$IP:20128/v1"
echo "Ferramentas:       http://$IP:20129/saude"
echo ""
echo "PROXIMOS PASSOS:"
echo " 1) Se o macOS perguntar se o 'node' pode aceitar conexoes de entrada, clique em PERMITIR."
echo " 2) No painel: Provedores > Testar Todos (Antigravity pode pedir login de novo)."
echo " 3) Nos computadores clientes, aponte o Continue para este Mac:"
echo "      Windows: powershell -ExecutionPolicy Bypass -File .\\windows-configurar-continue.ps1 -Ip $IP"
echo "      Mac:     bash mac-configurar-continue.sh $IP"
echo " 4) Deixe o OmniRoute do PC Windows DESLIGADO enquanto este Mac for o servidor."
echo ""
echo "Para desligar este servidor depois:  omniroute stop && pkill -f servidor-ferramentas.mjs"
