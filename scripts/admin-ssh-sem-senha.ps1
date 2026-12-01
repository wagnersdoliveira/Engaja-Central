# Desativa login por senha no SSH (so chave) - 2026-10-28
# Backup: E:\Engaja-Central\_backups\2026-10-28_setup\sshd_config.antes-sem-senha
$log = 'E:\Engaja-Central\_backups\2026-10-28_setup\admin-ssh.log'
Start-Transcript -Path $log -Append | Out-Null
$cfg = 'C:\ProgramData\ssh\sshd_config'
Copy-Item $cfg 'E:\Engaja-Central\_backups\2026-10-28_setup\sshd_config.antes-sem-senha' -Force
$linhas = Get-Content $cfg | Where-Object { $_ -notmatch '^\s*(PasswordAuthentication|KbdInteractiveAuthentication|ChallengeResponseAuthentication|PubkeyAuthentication)\s' }
$novo = @('# Engaja 2026-10-28: somente chave SSH','PubkeyAuthentication yes','PasswordAuthentication no','KbdInteractiveAuthentication no','') + $linhas
Set-Content $cfg $novo -Encoding ascii
& 'C:\Windows\System32\OpenSSH\sshd.exe' -t 2>&1 | Out-String | Write-Host
if ($LASTEXITCODE -ne 0) {
  Write-Host 'Config invalida - restaurando backup'
  Copy-Item 'E:\Engaja-Central\_backups\2026-10-28_setup\sshd_config.antes-sem-senha' $cfg -Force
} else {
  Restart-Service sshd
  Write-Host 'sshd reiniciado: somente chave'
  Set-Content 'E:\Engaja-Central\_backups\2026-10-28_setup\admin-ssh.OK' (Get-Date)
}
Stop-Transcript | Out-Null
