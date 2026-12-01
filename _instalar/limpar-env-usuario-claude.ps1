# Tira o redirecionamento para o OmniRoute tambem das configuracoes do USUARIO do Windows.
# Mostra o que existe (sem chaves), faz backup e remove so as variaveis ANTHROPIC_* / CLAUDE_CODE_SUBAGENT_MODEL.
$arq = Join-Path $env:USERPROFILE '.claude\settings.json'
if (-not (Test-Path $arq)) { Write-Host "Nao existe $arq - nada a fazer."; exit }
$j = Get-Content $arq -Raw | ConvertFrom-Json
if (-not $j.env) { Write-Host "Sem bloco env em $arq - nada a fazer."; exit }
Write-Host "Variaveis encontradas:"; $j.env.PSObject.Properties | % { Write-Host " - $($_.Name)" }
$bk = 'E:\Engaja-Central\_backups\vscode-claude-usuario_' + (Get-Date -Format 'yyyy-MM-dd_HHmm')
New-Item -ItemType Directory -Force $bk | Out-Null; Copy-Item $arq $bk
foreach ($n in @($j.env.PSObject.Properties.Name)) { if ($n -like 'ANTHROPIC_*' -or $n -eq 'CLAUDE_CODE_SUBAGENT_MODEL') { $j.env.PSObject.Properties.Remove($n) } }
if (-not $j.env.PSObject.Properties.Count) { $j.PSObject.Properties.Remove('env') }
$j | ConvertTo-Json -Depth 10 | Set-Content $arq -Encoding UTF8
Write-Host "OK. Backup em $bk. Feche e reabra o VS Code."
