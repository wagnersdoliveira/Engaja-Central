# ============================================================
#  Backup diario de E:\Engaja-Central para G:\Backup-Engaja-Central
#  - Copia novos e alterados (robocopy /E). NUNCA apaga nada no destino.
#  - Ignora pastas reconstruiveis (node_modules, venv, .venv, __pycache__).
#  - Log: G:\Backup-Engaja-Central\_log-backup.txt
#  Tarefa agendada: "Engaja - Backup diario" (03:30)
# ============================================================
$src  = 'E:\Engaja-Central'
$dest = 'G:\Backup-Engaja-Central'
$log  = Join-Path $dest '_log-backup.txt'
if (-not (Test-Path $src)) { exit 1 }
New-Item -ItemType Directory -Force $dest | Out-Null
robocopy $src $dest /E /XO /R:2 /W:5 /MT:8 /NP /NFL /NDL `
  /XD node_modules venv .venv __pycache__ `
  /LOG+:$log | Out-Null
# mantem o log pequeno
if ((Get-Item $log).Length -gt 2MB) { Get-Content $log -Tail 2000 | Set-Content $log }
