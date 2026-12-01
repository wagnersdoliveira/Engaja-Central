# ================================================================
#  LIBERAR-TUDO.ps1  -  rodar UMA vez, como ADMINISTRADOR, no PC de casa
#  (pode ser pelo AnyDesk). Depois disso voce trabalha de qualquer lugar.
#  Cada etapa mostra OK ou FALHOU. Nada e apagado; tudo tem backup.
# ================================================================
$ErrorActionPreference = 'Continue'
function Ok($m){ Write-Host "OK     $m" -ForegroundColor Green }
function Falha($m){ Write-Host "FALHOU $m" -ForegroundColor Red }
$ehAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $ehAdmin) { Falha "Abra o PowerShell como ADMINISTRADOR e rode de novo."; exit 1 }
$data = Get-Date -Format 'yyyy-MM-dd_HHmm'

# 1) SSH: autoriza o PC do trabalho (desktop-v538s1t) a entrar no PC de casa pelo VS Code
try {
  $pub = 'ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIKR1enSLFIyEzIt7XqwcJBLGa2ngeSKFy4uaKctQldrh wagner@desktop-v538s1t'
  $f = 'C:\ProgramData\ssh\administrators_authorized_keys'
  if (Test-Path $f) { Copy-Item $f "$f.bak-$data" }
  if (-not (Select-String -Path $f -SimpleMatch -Pattern $pub -Quiet -ErrorAction SilentlyContinue)) { Add-Content -Path $f -Value $pub }
  icacls $f /inheritance:r /grant "Administrators:F" /grant "SYSTEM:F" | Out-Null
  Ok "1. Chave SSH do PC do trabalho autorizada ($f)"
} catch { Falha "1. Chave SSH: $($_.Exception.Message)" }

# 2) VS Code (extensao Claude): OmniRoute + perguntar em vez de bloquear (git push, apagar)
try {
  $arq = 'E:\Engaja-Central\.claude\settings.local.json'
  $bk = "E:\Engaja-Central\_backups\vscode-config_$data"; New-Item -ItemType Directory -Force $bk | Out-Null; Copy-Item $arq $bk
  $j = Get-Content $arq -Raw | ConvertFrom-Json
  $perm = [ordered]@{
    defaultMode = 'acceptEdits'
    allow = @('Bash','PowerShell','Edit','Write','Read','Glob','Grep','WebFetch','WebSearch','NotebookEdit')
    ask   = @('Bash(git push:*)','PowerShell(git push:*)','Bash(rm:*)','Bash(rmdir:*)','Bash(del:*)','PowerShell(Remove-Item:*)','PowerShell(rm:*)','PowerShell(del:*)','PowerShell(rmdir:*)')
    deny  = @('Read(./.env)','Read(./_config/**)','Read(./credentials.json)','Read(./client_secret*.json)')
  }
  $j | Add-Member -NotePropertyName permissions -NotePropertyValue $perm -Force
  $j | ConvertTo-Json -Depth 10 | Set-Content $arq -Encoding UTF8
  Ok "2. VS Code: tudo liberado; git push e apagar PERGUNTAM; segredos bloqueados"
} catch { Falha "2. VS Code: $($_.Exception.Message)" }

# 3) Bot do Telegram (OpenClaw): comandos seguros rodam sozinhos; perigosos pedem aprovacao (modo auto)
try {
  Copy-Item "$env:USERPROFILE\.openclaw\openclaw.json" "$env:USERPROFILE\.openclaw\openclaw.json.bak-$data"
  openclaw config patch --file 'E:\Engaja-Central\_testes\omni\exec-auto.json5' | Out-Null
  openclaw gateway restart | Out-Null
  Ok "3. Bot do Telegram em modo auto (revisor aprova o seguro, pergunta o perigoso)"
} catch { Falha "3. Bot: $($_.Exception.Message)" }

# 4) Smart Fitness: cria repositorio PRIVADO e envia
try {
  Set-Location 'E:\Engaja-Central\_repos\smart-fitness'
  gh auth switch -u wagnersdoliveira | Out-Null
  $r = git remote
  if (($r -contains 'origin') -and -not ($r -contains 'upstream')) { git remote rename origin upstream }
  gh repo view wagnersdoliveira/smart-fitness *> $null
  if ($LASTEXITCODE -ne 0) { gh repo create wagnersdoliveira/smart-fitness --private --description "Smart Fitness - treino e nutricao (baseado no openGym, AGPL-3.0)" | Out-Null }
  if (-not ((git remote) -contains 'origin')) { git remote add origin https://github.com/wagnersdoliveira/smart-fitness.git }
  git push -u origin HEAD:main
  if ($LASTEXITCODE -eq 0) { Ok "4. Smart Fitness no GitHub: https://github.com/wagnersdoliveira/smart-fitness (privado)" } else { Falha "4. git push (veja a mensagem acima)" }
} catch { Falha "4. Smart Fitness: $($_.Exception.Message)" }

Write-Host "`nPronto. Feche e reabra o VS Code. Mande um print desta tela para o Claude conferir."
