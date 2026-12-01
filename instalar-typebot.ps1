# ============================================================================
# INSTALAÇÃO TYPEBOT - FASHION STORE
# Execute APÓS a Evolution API estar rodando
# ============================================================================

Write-Host "=== SUBINDO TYPEBOT ===" -ForegroundColor Cyan

$base = "C:\fashion-bot\typebot"
cd $base

docker compose up -d

Write-Host "Aguardando Typebot iniciar (20s)..." -ForegroundColor Yellow
Start-Sleep -Seconds 20

docker ps

Write-Host ""
Write-Host "=== TYPEBOT PRONTO ===" -ForegroundColor Green
Write-Host "Builder: http://localhost:3000" -ForegroundColor Green
Write-Host "Viewer: http://localhost:3001" -ForegroundColor Green
Write-Host ""
Write-Host "PRÓXIMO PASSO:" -ForegroundColor Yellow
Write-Host "1. Acesse http://localhost:3000 e crie o fluxo da Fashion Store"
Write-Host "2. Conecte ao Evolution API (Instance ID + API Key)"
Write-Host "3. Conecte ao OmniRoute: http://192.168.0.22:20128"