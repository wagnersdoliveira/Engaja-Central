# Troca os BLOQUEIOS da extensao do Claude (VS Code) por PERGUNTA ("Permitir?").
# Passa a perguntar: git push, apagar arquivos (rm, del, Remove-Item, rmdir).
# Continua BLOQUEADO: ler .env, _config, credentials e client_secret (as chaves iriam para os provedores do OmniRoute).
$arq = 'E:\Engaja-Central\.claude\settings.local.json'
$bk  = 'E:\Engaja-Central\_backups\vscode-config_' + (Get-Date -Format 'yyyy-MM-dd_HHmm')
New-Item -ItemType Directory -Force $bk | Out-Null; Copy-Item $arq $bk
$j = Get-Content $arq -Raw | ConvertFrom-Json
$j.permissions.deny = @($j.permissions.deny | Where-Object { $_ -like 'Read(*' })
$ask = @('Bash(git push:*)','PowerShell(git push:*)','Bash(rm:*)','Bash(rmdir:*)','Bash(del:*)',
         'PowerShell(Remove-Item:*)','PowerShell(rm:*)','PowerShell(del:*)','PowerShell(rmdir:*)')
$j.permissions | Add-Member -NotePropertyName ask -NotePropertyValue $ask -Force
$j | ConvertTo-Json -Depth 10 | Set-Content $arq -Encoding UTF8
Write-Host "OK. git push e apagar arquivos agora PERGUNTAM. Leitura de segredos continua bloqueada. Backup em $bk. Reabra o VS Code."
