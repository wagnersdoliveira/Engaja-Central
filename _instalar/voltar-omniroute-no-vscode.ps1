# Desfaz: restaura o settings.local.json do backup mais recente (volta a usar o OmniRoute).
$bk = Get-ChildItem 'E:\Engaja-Central\_backups' -Directory -Filter 'vscode-claude_*' | Sort Name -Desc | Select -First 1
Copy-Item (Join-Path $bk.FullName 'settings.local.json') 'E:\Engaja-Central\.claude\settings.local.json' -Force
Write-Host "Restaurado de $($bk.FullName). Feche e reabra o VS Code."
