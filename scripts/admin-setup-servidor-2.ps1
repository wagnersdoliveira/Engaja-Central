# Etapa 2 do setup (Administrador) - 2026-10-28
# Tarefas S4U (rodam com ou sem login): salvar referencias (2 em 2 min) e backup diario.
$log = 'E:\Engaja-Central\_backups\2026-10-28_setup\admin-setup-2.log'
Start-Transcript -Path $log -Append | Out-Null
$p = New-ScheduledTaskPrincipal -UserId "$env:COMPUTERNAME\Wagner" -LogonType S4U -RunLevel Limited

$a = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "E:\Engaja-Central\bot-telegram\salvar-referencias.ps1"'
$t1 = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(1) -RepetitionInterval (New-TimeSpan -Minutes 2)
$t2 = New-ScheduledTaskTrigger -AtStartup; $t2.Delay = 'PT2M'
$s = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Minutes 5) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName 'Engaja - Salvar referencias' -Action $a -Trigger @($t1,$t2) -Principal $p -Settings $s -Force | Out-Null
Write-Host 'Tarefa criada: Engaja - Salvar referencias'

$ba = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "E:\Engaja-Central\scripts\backup-diario.ps1"'
$bt = New-ScheduledTaskTrigger -Daily -At 03:30
$bs = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -ExecutionTimeLimit (New-TimeSpan -Hours 3)
Register-ScheduledTask -TaskName 'Engaja - Backup diario' -Action $ba -Trigger $bt -Principal $p -Settings $bs -Force | Out-Null
Write-Host 'Tarefa atualizada: Engaja - Backup diario (S4U)'
Set-Content 'E:\Engaja-Central\_backups\2026-10-28_setup\admin-setup-2.OK' (Get-Date)
Stop-Transcript | Out-Null
