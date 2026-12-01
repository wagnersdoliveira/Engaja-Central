# ============================================================
#  Configura a extensao Continue (VS Code) num PC Windows CLIENTE
#  Uso:  powershell -ExecutionPolicy Bypass -File .\windows-configurar-continue.ps1
#        powershell -ExecutionPolicy Bypass -File .\windows-configurar-continue.ps1 -Ip 192.168.0.50
#  -Ip    = IP do computador que roda o OmniRoute (padrao: 192.168.0.22)
#  -Chave = chave de API do OmniRoute
#  Usa o modelo em ..\continue\config.template.yaml
# ============================================================
param(
    [string]$Ip = '192.168.0.22',
    [string]$Chave = 'sk-8832d526e9ee2d05-8b9813-58d9f0d7'
)
$ErrorActionPreference = 'Stop'
$Kit   = Split-Path $PSScriptRoot -Parent
$tpl   = Join-Path $Kit 'continue\config.template.yaml'
$base  = "http://$($Ip):20128/v1"
$tools = "http://$($Ip):20129/mcp?key=$Chave"
$utf8  = New-Object Text.UTF8Encoding($false)

if (-not (Test-Path $tpl)) { Write-Host "Modelo nao encontrado: $tpl" -ForegroundColor Red; exit 1 }

# 1) config.yaml do Continue (com backup do anterior)
$dir = Join-Path $env:USERPROFILE '.continue'; $f = Join-Path $dir 'config.yaml'
New-Item -ItemType Directory -Force $dir | Out-Null
$bdir = Join-Path $dir '_backups'; New-Item -ItemType Directory -Force $bdir | Out-Null
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
if (Test-Path $f) { Copy-Item $f (Join-Path $bdir "config_$stamp.yaml"); Write-Host "Backup do config anterior: $bdir\config_$stamp.yaml" }
$skillsCmd = "python `"$Kit\skills\engaja.py`""
$yaml = [IO.File]::ReadAllText($tpl, [Text.Encoding]::UTF8).Replace('{{BASE}}', $base).Replace('{{KEY}}', $Chave).Replace('{{TOOLS_URL}}', $tools).Replace('{{SKILLS}}', $skillsCmd).Replace('{{CENTRAL}}', "$env:USERPROFILE\Documents\Engaja-Central").Replace('{{PLAYLIST}}', "python `"$Kit\skills\playlist.py`"")
# config das skills (servidor e chave)
$skCfg = Join-Path $Kit 'skills\config.json'
$saida = ''
if (Test-Path $skCfg) { try { $saida = ([IO.File]::ReadAllText($skCfg) | ConvertFrom-Json).saida } catch {} }
$skJson = [ordered]@{ base = $base; key = $Chave; saida = "$saida" } | ConvertTo-Json
[IO.File]::WriteAllText($skCfg, $skJson, $utf8)
[IO.File]::WriteAllText($f, $yaml, $utf8)
Write-Host "Continue configurado: $f  (servidor $base)" -ForegroundColor Green

# 2) Liga a indexacao do projeto (necessaria para @codebase)
$rc = Join-Path $dir '.continuerc.json'
if (Test-Path $rc) { Copy-Item $rc (Join-Path $bdir ".continuerc_$stamp.json") }
[IO.File]::WriteAllText($rc, "{`r`n  `"disableIndexing`": false`r`n}`r`n", $utf8)
Write-Host "Indexacao do projeto ligada (@codebase)."

# 3) Opcoes do Continue no settings.json do VS Code (com backup)
$s = Join-Path $env:APPDATA 'Code\User\settings.json'
$linhas = "`"continue.telemetryEnabled`": false,`r`n    `"continue.enableQuickActions`": true,`r`n    `"continue.enableNextEdit`": false,`r`n    `"continue.enableTabAutocomplete`": true,`r`n    `"continue.pauseTabAutocompleteOnBattery`": true"
if (Test-Path $s) {
    $t = [IO.File]::ReadAllText($s)
    if ($t -notmatch '"continue\.telemetryEnabled"') {
        $sb = Join-Path (Split-Path $s) '_backups'; New-Item -ItemType Directory -Force $sb | Out-Null
        Copy-Item $s (Join-Path $sb "settings_$stamp.json")
        $i = $t.IndexOf('{'); $t = $t.Substring(0, $i) + "{`r`n    " + $linhas + "," + $t.Substring($i + 1)
        [IO.File]::WriteAllText($s, $t, $utf8)
        Write-Host "Opcoes do Continue adicionadas ao VS Code." -ForegroundColor Green
    } else { Write-Host "Opcoes do Continue ja existiam no VS Code (nada alterado)." }
} else {
    New-Item -ItemType Directory -Force (Split-Path $s) | Out-Null
    [IO.File]::WriteAllText($s, "{`r`n    " + $linhas + "`r`n}", $utf8)
    Write-Host "settings.json do VS Code criado com as opcoes do Continue." -ForegroundColor Green
}

# 4) Testes de conexao
try {
    $r = Invoke-RestMethod -Uri "$base/models" -Headers @{ Authorization = "Bearer $Chave" } -TimeoutSec 10
    Write-Host "OmniRoute OK ($($r.data.Count) modelos)." -ForegroundColor Green
} catch { Write-Host "Nao consegui falar com $base (servidor ligado? mesma rede? firewall?)." -ForegroundColor Yellow }
try {
    Invoke-RestMethod -Uri "http://$($Ip):20129/saude" -TimeoutSec 10 | Out-Null
    Write-Host "Ferramentas (busca web/memoria) OK." -ForegroundColor Green
} catch { Write-Host "Ferramentas na porta 20129 nao responderam (busca web/memoria ficam indisponiveis)." -ForegroundColor Yellow }

Write-Host "`nFalta: instalar a extensao Continue no VS Code (Extensoes > buscar 'Continue' > Instalar) e reiniciar o VS Code."
