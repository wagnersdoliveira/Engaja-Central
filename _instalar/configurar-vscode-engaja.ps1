# Configura a extensao do Claude no VS Code para:
#  1) usar o OmniRoute (modelos gratuitos Engaja-Agente / Engaja), sem gastar a conta do Claude;
#  2) trabalhar sem pedir autorizacao a cada comando (PowerShell, scripts, edicoes),
#     bloqueando so o perigoso (apagar em massa, git push, ler segredos).
# Backup automatico. Para desfazer: copie de volta o arquivo do backup indicado no final.
$arq = 'E:\Engaja-Central\.claude\settings.local.json'
$bk  = 'E:\Engaja-Central\_backups\vscode-config_' + (Get-Date -Format 'yyyy-MM-dd_HHmm')
New-Item -ItemType Directory -Force $bk | Out-Null
if (Test-Path $arq) { Copy-Item $arq $bk }
$j = if (Test-Path $arq) { Get-Content $arq -Raw | ConvertFrom-Json } else { [pscustomobject]@{} }

# 1) OmniRoute: recupera o bloco env do backup feito antes da troca para o Claude
$antigo = Get-ChildItem 'E:\Engaja-Central\_backups' -Directory -Filter 'vscode-claude_*' | Sort Name | Select -First 1
if ($antigo) {
  $env0 = (Get-Content (Join-Path $antigo.FullName 'settings.local.json') -Raw | ConvertFrom-Json).env
  $j | Add-Member -NotePropertyName env -NotePropertyValue $env0 -Force
  Write-Host "OmniRoute restaurado a partir de $($antigo.Name)"
} else { Write-Host "AVISO: backup do OmniRoute nao encontrado; env nao alterado." }

# 2) Permissoes
$perm = [ordered]@{
  defaultMode = 'acceptEdits'
  allow = @('Bash','PowerShell','Edit','Write','Read','Glob','Grep','WebFetch','WebSearch','NotebookEdit')
  deny  = @('Bash(rm -rf:*)','Bash(git push:*)','PowerShell(Remove-Item -Recurse:*)','PowerShell(git push:*)',
            'Read(./.env)','Read(./_config/**)','Read(./credentials.json)','Read(./client_secret*.json)')
}
$j | Add-Member -NotePropertyName permissions -NotePropertyValue $perm -Force
$j | ConvertTo-Json -Depth 10 | Set-Content $arq -Encoding UTF8
Write-Host "OK. Backup do arquivo anterior em $bk"
Write-Host "Feche e reabra o VS Code e abra uma conversa NOVA no painel do Claude."
