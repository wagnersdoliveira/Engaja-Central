# ============================================================================
# INSTALAÇÃO AGENTE WHATSAPP FASHION STORE - PC DE CASA
# Execute este script no PowerShell como Administrador
# ============================================================================

Write-Host "=== INICIANDO INSTALAÇÃO FASHION BOT ===" -ForegroundColor Cyan

# 1. Criar estrutura de pastas
Write-Host "Criando pastas..." -ForegroundColor Yellow
$base = "C:\fashion-bot"
New-Item -ItemType Directory -Path "$base\evolution-api\data" -Force | Out-Null
New-Item -ItemType Directory -Path "$base\typebot\data\builder" -Force | Out-Null
New-Item -ItemType Directory -Path "$base\typebot\data\viewer" -Force | Out-Null

# 2. Docker Compose - Evolution API
Write-Host "Criando docker-compose da Evolution API..." -ForegroundColor Yellow
@"
version: '3.8'
services:
  evolution-api:
    image: atendimento/evolution-api:latest
    container_name: evolution-api
    ports:
      - "8080:8080"
    environment:
      - SERVER_PORT=8080
      - AUTHENTICATION_API_KEY=fashion_store_2026
      - DATA_DATABASE_PROVIDER=sqlite
    volumes:
      - ./data:/evolution/api/data
    restart: always
"@ | Set-Content "$base\evolution-api\docker-compose.yml" -Encoding utf8

# 3. Docker Compose - Typebot
Write-Host "Criando docker-compose do Typebot..." -ForegroundColor Yellow
@"
version: '3.8'
services:
  typebot-builder:
    image: baptistearno/typebot.io:latest-builder
    container_name: typebot-builder
    ports:
      - "3000:3000"
    environment:
      - DATABASE_URL=file:./data/db
      - NEXTAUTH_SECRET=typebot_secret_2026
      - NEXTAUTH_URL=http://localhost:3000
      - NEXT_PUBLIC_VIEWER_URL=http://localhost:3000
    volumes:
      - ./data/builder:/app/data
    restart: always

  typebot-viewer:
    image: baptistearno/typebot.io:latest-viewer
    container_name: typebot-viewer
    ports:
      - "3001:3001"
    environment:
      - DATABASE_URL=file:./data/db
      - NEXTAUTH_SECRET=typebot_secret_2026
      - NEXTAUTH_URL=http://localhost:3001
      - NEXT_PUBLIC_VIEWER_URL=http://localhost:3001
    volumes:
      - ./data/viewer:/app/data
    restart: always
"@ | Set-Content "$base\typebot\docker-compose.yml" -Encoding utf8

# 4. Subir Evolution API
Write-Host "Subindo Evolution API..." -ForegroundColor Cyan
cd "$base\evolution-api"
docker compose up -d

Write-Host "Aguardando Evolution API iniciar (15s)..." -ForegroundColor Yellow
Start-Sleep -Seconds 15

# 5. Verificar se Evolution API está rodando
Write-Host "Verificando containers..." -ForegroundColor Cyan
docker ps

Write-Host ""
Write-Host "=== EVOLUTION API PRONTA ===" -ForegroundColor Green
Write-Host "Acesse: http://localhost:8080" -ForegroundColor Green
Write-Host "Crie instância 'fashion-store', escaneie QR Code, anote Instance ID e API Key" -ForegroundColor Green
Write-Host ""
Write-Host "=== PRÓXIMO: Subir Typebot ===" -ForegroundColor Cyan
Write-Host "Rode: cd C:\fashion-bot\typebot && docker compose up -d" -ForegroundColor Yellow
Write-Host "Acesse: http://localhost:3000 (builder) e http://localhost:3001 (viewer)"
Write-Host ""
Write-Host "=== INSTALAÇÃO CONCLUÍDA ===" -ForegroundColor Cyan