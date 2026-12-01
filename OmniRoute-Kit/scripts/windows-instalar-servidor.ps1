# ============================================================
#  OmniRoute - instalar/restaurar o SERVIDOR num PC Windows
#  Uso (PowerShell, dentro da pasta OmniRoute-Kit\scripts):
#     powershell -ExecutionPolicy Bypass -File .\windows-instalar-servidor.ps1
#  Opcional: -SemAutostart   (nao cria o atalho de inicializacao)
# ============================================================
param([switch]$SemAutostart)
$ErrorActionPreference = 'Stop'

$Kit    = Split-Path $PSScriptRoot -Parent
$Backup = Join-Path $Kit 'backup'
$Data   = Join-Path $env:USERPROFILE '.omniroute'

Write-Host "`n== 1/6 Verificando Node.js ==" -ForegroundColor Cyan
$node = Get-Command node -ErrorAction SilentlyContinue
if (-not $node) {
    Write-Host "Node.js nao encontrado. Instale a versao LTS 24 em https://nodejs.org e rode este script de novo." -ForegroundColor Red
    Write-Host "Ou pelo winget:  winget install OpenJS.NodeJS.LTS"
    exit 1
}
$v = (node --version).TrimStart('v'); $maj = [int]($v.Split('.')[0])
Write-Host "Node $v encontrado."
if ($maj -lt 22 -or $maj -eq 23) { Write-Host "OmniRoute pede Node 22.22+ ou 24+. Atualize o Node e rode de novo." -ForegroundColor Red; exit 1 }

Write-Host "`n== 2/6 Instalando/atualizando OmniRoute ==" -ForegroundColor Cyan
npm install -g omniroute
if ($LASTEXITCODE -ne 0) { Write-Host "Falha no npm install." -ForegroundColor Red; exit 1 }

Write-Host "`n== 3/6 Parando OmniRoute (se estiver rodando) ==" -ForegroundColor Cyan
cmd /c "omniroute stop 2>nul" | Out-Null
Start-Sleep -Seconds 3

Write-Host "`n== 4/6 Restaurando dados do kit ==" -ForegroundColor Cyan
if (-not (Test-Path (Join-Path $Backup 'storage.sqlite'))) { Write-Host "Nao achei backup\storage.sqlite no kit." -ForegroundColor Red; exit 1 }
New-Item -ItemType Directory -Force $Data | Out-Null
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$old = Join-Path $Data "_backups\antes-da-restauracao-$stamp"
$existing = Get-ChildItem $Data -Force -File -ErrorAction SilentlyContinue | Where-Object { $_.Name -like 'storage.sqlite*' -or $_.Name -eq '.env' }
if ($existing) {
    New-Item -ItemType Directory -Force $old | Out-Null
    $existing | Move-Item -Destination $old
    Write-Host "Dados antigos desta maquina guardados em: $old"
}
Copy-Item (Join-Path $Backup 'storage.sqlite') $Data
Copy-Item (Join-Path $Backup '.env') $Data
Write-Host "Banco e chave de criptografia restaurados em $Data"

Write-Host "`n== 5/6 Iniciando OmniRoute ==" -ForegroundColor Cyan
$cmd = (Get-Command omniroute.cmd -ErrorAction SilentlyContinue).Source
if (-not $cmd) { $cmd = Join-Path (npm prefix -g) 'omniroute.cmd' }
Start-Process -FilePath $cmd -ArgumentList 'serve','--no-open' -WindowStyle Minimized
Write-Host "Aguardando o servidor subir..."
$ok = $false
for ($i = 0; $i -lt 30; $i++) {
    Start-Sleep -Seconds 2
    if (Get-NetTCPConnection -LocalPort 20128 -State Listen -ErrorAction SilentlyContinue) { $ok = $true; break }
}
if ($ok) { Write-Host "OmniRoute rodando na porta 20128." -ForegroundColor Green } else { Write-Host "Nao subiu em 60s. Rode 'omniroute doctor' para diagnosticar." -ForegroundColor Yellow }

if (-not $SemAutostart) {
    $lnk = Join-Path ([Environment]::GetFolderPath('Startup')) 'OmniRoute.lnk'
    if (-not (Test-Path $lnk)) {
        $ws = New-Object -ComObject WScript.Shell; $s = $ws.CreateShortcut($lnk)
        $s.TargetPath = $cmd; $s.Arguments = 'serve --no-open'; $s.WorkingDirectory = $env:USERPROFILE; $s.WindowStyle = 7
        $s.Description = 'Inicia o OmniRoute ao entrar no Windows'; $s.Save()
        Write-Host "Autostart criado: $lnk"
    } else { Write-Host "Autostart ja existia: $lnk" }
}

Write-Host "`n== Extra: Engaja Ferramentas (busca web e memoria, porta 20129) ==" -ForegroundColor Cyan
$fdir = Join-Path $env:USERPROFILE '.omniroute-ferramentas'
New-Item -ItemType Directory -Force $fdir | Out-Null
Copy-Item (Join-Path $Kit 'ferramentas\servidor-ferramentas.mjs') $fdir -Force
$memKit = Join-Path $Backup 'memoria.json'
if ((Test-Path $memKit) -and -not (Test-Path (Join-Path $fdir 'memoria.json'))) { Copy-Item $memKit $fdir }
$launcher = Join-Path $fdir 'iniciar-ferramentas.cmd'
Set-Content -Path $launcher -Encoding ASCII -Value "@echo off`r`ntitle Engaja Ferramentas`r`nnode `"%USERPROFILE%\.omniroute-ferramentas\servidor-ferramentas.mjs`" >> `"%USERPROFILE%\.omniroute-ferramentas\log.txt`" 2>&1"
if (-not (Get-NetTCPConnection -LocalPort 20129 -State Listen -ErrorAction SilentlyContinue)) { Start-Process -FilePath $launcher -WindowStyle Minimized }
if (-not $SemAutostart) {
    $lnk2 = Join-Path ([Environment]::GetFolderPath('Startup')) 'Engaja Ferramentas.lnk'
    $ws = New-Object -ComObject WScript.Shell; $s2 = $ws.CreateShortcut($lnk2)
    $s2.TargetPath = $launcher; $s2.WorkingDirectory = $fdir; $s2.WindowStyle = 7; $s2.Save()
}
Write-Host "Ferramentas instaladas em $fdir"

Write-Host "`n== 6/6 Enderecos ==" -ForegroundColor Cyan
$ips = Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.IPAddress -notlike '127.*' -and $_.IPAddress -notlike '169.254*' -and $_.InterfaceAlias -notlike 'vEthernet*' } | Select-Object -ExpandProperty IPAddress
Write-Host "Neste PC:        http://localhost:20128/dashboard"
foreach ($ip in $ips) { Write-Host "Para a rede:     http://$($ip):20128/v1   (painel: http://$($ip):20128/dashboard)" -ForegroundColor Green }
Write-Host ""
Write-Host "IMPORTANTE:" -ForegroundColor Yellow
Write-Host " - Para os outros PCs acessarem, rode UMA VEZ no PowerShell como Administrador:"
Write-Host '   New-NetFirewallRule -DisplayName "OmniRoute 20128-20129" -Direction Inbound -Protocol TCP -LocalPort 20128,20129 -Action Allow -Profile Private,Public -RemoteAddress LocalSubnet'
Write-Host " - Nos computadores clientes, troque o IP no Continue para o IP acima (script configurar-continue)."
Write-Host " - Nao deixe dois servidores OmniRoute ligados ao mesmo tempo com as mesmas contas."
Write-Host " - Contas OAuth (Antigravity etc.) podem pedir login de novo em Provedores."
