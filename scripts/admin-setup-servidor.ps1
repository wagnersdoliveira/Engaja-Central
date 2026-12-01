# ============================================================
#  Setup do servidor Engaja (requer Administrador) - 2026-10-28
#  1) Fecha OmniRoute (20128) e Ferramentas (20129) para a rede local:
#     desativa as regras "Node.js JavaScript Runtime" (perfil Publico).
#     O acesso via Tailscale continua pela regra "Engaja via Tailscale".
#  2) Cria tarefas que sobem NO BOOT, sem precisar de login (S4U),
#     com reinicio automatico em caso de falha.
#  Backup das regras: E:\Engaja-Central\_backups\2026-10-28_setup\
#  Log: E:\Engaja-Central\_backups\2026-10-28_setup\admin-setup.log
# ============================================================
$log = 'E:\Engaja-Central\_backups\2026-10-28_setup\admin-setup.log'
Start-Transcript -Path $log -Append | Out-Null

# 1) Firewall
Get-NetFirewallRule -DisplayName 'Node.js JavaScript Runtime' -ErrorAction SilentlyContinue |
  Where-Object { $_.Direction -eq 'Inbound' } | Disable-NetFirewallRule
Write-Host 'Regras Node.js (publico) desativadas.'

# 2) Tarefas de boot
$user = "$env:COMPUTERNAME\Wagner"
$principal = New-ScheduledTaskPrincipal -UserId $user -LogonType S4U -RunLevel Limited
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
  -RestartCount 999 -RestartInterval (New-TimeSpan -Minutes 1) -ExecutionTimeLimit ([TimeSpan]::Zero) -MultipleInstances IgnoreNew

Export-ScheduledTask -TaskName 'Engaja - Vigia' | Set-Content 'E:\Engaja-Central\_backups\2026-10-28_setup\tarefa-vigia-original.xml'

function Boot($name, $cmd, $arg, $delay) {
  $a = New-ScheduledTaskAction -Execute $cmd -Argument $arg
  $t = New-ScheduledTaskTrigger -AtStartup
  $t.Delay = $delay
  Register-ScheduledTask -TaskName $name -Action $a -Trigger $t -Principal $principal -Settings $settings -Force | Out-Null
  Write-Host "Tarefa criada: $name"
}
Boot 'Engaja - OmniRoute'      'cmd.exe' '/d /c ""C:\Users\wagne\AppData\Roaming\npm\omniroute.cmd" serve --no-open"' 'PT45S'
Boot 'Engaja - Ferramentas'    'cmd.exe' '/d /c ""C:\Users\wagne\.omniroute-ferramentas\iniciar-ferramentas.cmd""'   'PT60S'
Boot 'Engaja - Meta Scheduler' 'cmd.exe' '/d /c ""C:\Users\wagne\Documents\Engaja-Servidor\iniciar-agendador.cmd""'  'PT60S'

# Vigia: a cada 5 min, com ou sem login
$va = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "C:\Users\wagne\Documents\OmniRoute-Kit\scripts\windows-vigia-engaja.ps1"'
$vt = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(2) -RepetitionInterval (New-TimeSpan -Minutes 5)
$vb = New-ScheduledTaskTrigger -AtStartup; $vb.Delay = 'PT3M'
$vs = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 4) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName 'Engaja - Vigia' -Action $va -Trigger @($vt,$vb) -Principal $principal -Settings $vs -Force | Out-Null
Write-Host 'Tarefa Vigia atualizada (S4U, 5 min + boot).'

Set-Content 'E:\Engaja-Central\_backups\2026-10-28_setup\admin-setup.OK' (Get-Date)
Stop-Transcript | Out-Null
