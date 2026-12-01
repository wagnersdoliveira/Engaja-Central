# ============================================================
#  Atualiza o OmniRoute com seguranca no Windows
#  (NUNCA use o botao "Atualizar agora" do painel no Windows: ele tenta
#   atualizar com o servidor ligado e quebra a instalacao.)
#  Uso:  powershell -ExecutionPolicy Bypass -File .\windows-atualizar-omniroute.ps1
#  O Engaja fica fora do ar durante a atualizacao (pode levar ~10 min).
# ============================================================
$ErrorActionPreference = 'Stop'
$npmDir = npm prefix -g
$cmd = Join-Path $npmDir 'omniroute.cmd'
$atual = (Get-Content (Join-Path $npmDir 'node_modules\omniroute\package.json') -Raw | ConvertFrom-Json).version
$nova = (npm view omniroute version).Trim()
Write-Host "Versao instalada: $atual  |  Versao mais nova: $nova"
if ($atual -eq $nova) { Write-Host 'Ja esta na versao mais nova.' -ForegroundColor Green; exit 0 }
if ((Read-Host 'Atualizar agora? O Engaja fica fora do ar alguns minutos. [s/N]') -notmatch '^[sS]$') { exit 0 }

Write-Host '1/4 Backup dos dados...' -ForegroundColor Cyan
cmd /c "`"$cmd`" backup create --name antes-de-atualizar-$nova 2>&1" | Where-Object { $_ -notmatch 'Loaded env|STORAGE_ENCRYPTION_KEY|lives inside' }

Write-Host '2/4 Parando o OmniRoute...' -ForegroundColor Cyan
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'node_modules\\omniroute|omniroute\.cmd|omniroute\.mjs' -and $_.ProcessId -ne $PID } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
Start-Sleep -Seconds 5
Get-ChildItem (Join-Path $npmDir 'node_modules') -Directory -Force | Where-Object Name -like '.omniroute-*' | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue

Write-Host "3/4 Instalando omniroute@$nova (pode demorar)..." -ForegroundColor Cyan
npm install -g "omniroute@$nova"
if ($LASTEXITCODE -ne 0) { Write-Host 'Falha na atualizacao. Rode o comando de novo; se persistir, rode: omniroute repair' -ForegroundColor Red }

Write-Host '4/4 Iniciando o OmniRoute...' -ForegroundColor Cyan
Start-Process -FilePath $cmd -ArgumentList 'serve', '--no-open' -WindowStyle Minimized
for ($i = 0; $i -lt 45; $i++) { Start-Sleep 2; if (Get-NetTCPConnection -LocalPort 20128 -State Listen -ErrorAction SilentlyContinue) { break } }
if (Get-NetTCPConnection -LocalPort 20128 -State Listen -ErrorAction SilentlyContinue) { Write-Host "OmniRoute $nova no ar." -ForegroundColor Green } else { Write-Host 'Nao subiu. Rode: omniroute doctor' -ForegroundColor Yellow }
Read-Host 'Enter para fechar'
