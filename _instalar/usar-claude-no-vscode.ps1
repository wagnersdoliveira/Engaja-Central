# Tira a extensao do Claude (VS Code) do OmniRoute e volta para a conta do Claude.
# Faz backup antes. Para desfazer: rode voltar-omniroute-no-vscode.ps1
$arq = 'E:\Engaja-Central\.claude\settings.local.json'
$bk  = 'E:\Engaja-Central\_backups\vscode-claude_' + (Get-Date -Format 'yyyy-MM-dd_HHmm')
New-Item -ItemType Directory -Force $bk | Out-Null
Copy-Item $arq $bk
$j = Get-Content $arq -Raw | ConvertFrom-Json
$j.PSObject.Properties.Remove('env')
$j | ConvertTo-Json -Depth 10 | Set-Content $arq -Encoding UTF8
Write-Host "OK. Backup em $bk"
Write-Host "Agora: feche e reabra o VS Code. No painel do Claude, entre com sua conta se ele pedir."
