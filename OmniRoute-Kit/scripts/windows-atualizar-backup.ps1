# ============================================================
#  Atualiza o backup do kit com os dados atuais do OmniRoute
#  Rode no computador que e o SERVIDOR, sempre que mudar provedores/combos.
#  Uso:  powershell -ExecutionPolicy Bypass -File .\windows-atualizar-backup.ps1
# ============================================================
$ErrorActionPreference = 'Stop'
$Kit = Split-Path $PSScriptRoot -Parent
$Dest = Join-Path $Kit 'backup'
$Data = Join-Path $env:USERPROFILE '.omniroute'
$name = 'kit-' + (Get-Date -Format 'yyyy-MM-dd_HHmm')

cmd /c "omniroute backup create --name $name --retention 10 2>&1" | Where-Object { $_ -notmatch 'Loaded env|STORAGE_ENCRYPTION_KEY|lives inside' }
$src = Join-Path $Data "backups\omniroute-backup-$name\storage.sqlite"
if (-not (Test-Path $src)) { Write-Host "Backup nao encontrado em $src" -ForegroundColor Red; exit 1 }

New-Item -ItemType Directory -Force $Dest | Out-Null
if (Test-Path (Join-Path $Dest 'storage.sqlite')) {
    $prev = Join-Path $Dest ('anteriores\' + (Get-Date -Format 'yyyyMMdd_HHmmss'))
    New-Item -ItemType Directory -Force $prev | Out-Null
    Move-Item (Join-Path $Dest 'storage.sqlite') $prev
    if (Test-Path (Join-Path $Dest '.env')) { Copy-Item (Join-Path $Dest '.env') $prev }
    Write-Host "Backup anterior do kit guardado em $prev"
}
Copy-Item $src $Dest
Copy-Item (Join-Path $Data '.env') $Dest -Force
$mem = Join-Path $env:USERPROFILE '.omniroute-ferramentas\memoria.json'
if (Test-Path $mem) { Copy-Item $mem $Dest -Force; Write-Host 'Memoria das ferramentas incluida no backup.' }
Write-Host "Kit atualizado: $Dest" -ForegroundColor Green
