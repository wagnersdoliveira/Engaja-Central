@echo off
REM =====================================================================
REM  ENGAJA-CENTRAL — ORQUESTRADOR DE INICIALIZACAO COMPLETO
REM  Sobe os serviços essenciais locais em segundo plano e em ordem.
REM
REM  Serviços iniciados:
REM    1. Central Engaja (porta 5600) — painel de redes, agenda e fila
REM    2. Jarvis Voice Server (porta 5050) — assistente inteligente
REM    3. Engaja Ferramentas MCP (porta 20129) — busca web e memória
REM    4. MoneyPrinterTurbo (porta 8501) — opcional via parametro: start-all.cmd /all
REM
REM  Para parar tudo: rode stop-all.cmd
REM =====================================================================

cd /d "E:\Engaja-Central"
echo ============================================================
echo   INICIANDO ECOSSISTEMA ENGAJA-CENTRAL
echo ============================================================

REM 1. Central Engaja (porta 5600)
echo [1/3] Iniciando Central Engaja (porta 5600)...
start "Central Engaja" /min pythonw "E:\Engaja-Central\central\server.py"
timeout /t 2 /nobreak >nul

REM 2. Jarvis Server (porta 5050)
echo [2/3] Iniciando Jarvis Server (porta 5050)...
start "Jarvis Server" /min pythonw "E:\Engaja-Central\_ferramentas\jarvis\jarvis_server.py"
timeout /t 2 /nobreak >nul

REM 3. Engaja Ferramentas MCP (porta 20129)
echo [3/3] Iniciando Engaja Ferramentas MCP (porta 20129)...
if exist "E:\Engaja-Central\OmniRoute-Kit\ferramentas\servidor-ferramentas.mjs" (
    start "Engaja Ferramentas" /min node "E:\Engaja-Central\OmniRoute-Kit\ferramentas\servidor-ferramentas.mjs"
) else (
    echo AVISO: servidor-ferramentas.mjs nao encontrado.
)
timeout /t 2 /nobreak >nul

REM 4. MoneyPrinterTurbo (porta 8501, opcional com flag /all)
if /i "%1"=="/all" (
    echo [EXTRA] Iniciando MoneyPrinterTurbo WebUI (porta 8501)...
    start "MoneyPrinter WebUI" /min cmd /c "E:\Engaja-Central\_ferramentas\iniciar-moneyprinter.cmd"
)

echo.
echo ============================================================
echo   SERVICOS INICIADOS EM SEGUNDO PLANO
echo   - Central Engaja:    http://localhost:5600
echo   - Jarvis AI:         http://localhost:5050
echo   - Ferramentas MCP:   http://localhost:20129
if /i "%1"=="/all" (
    echo   - MoneyPrinter:      http://localhost:8501
)
echo ============================================================
echo Para verificar portas ativas: netstat -ano ^| findstr "LISTENING"
echo Para encerrar os servicos:    stop-all.cmd
echo ============================================================
