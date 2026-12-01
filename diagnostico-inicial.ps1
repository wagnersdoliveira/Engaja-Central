
Write-Host "`n=== HARDWARE ===" -ForegroundColor Cyan

Get-CimInstance Win32_ComputerSystem |
Select-Object Manufacturer, Model,
@{N="RAM_GB";E={[math]::Round($_.TotalPhysicalMemory / 1GB, 2)}}

Get-CimInstance Win32_Processor |
Select-Object Name, NumberOfCores, NumberOfLogicalProcessors

Get-CimInstance Win32_VideoController |
Select-Object Name, AdapterRAM

Write-Host "`n=== FERRAMENTAS INSTALADAS ===" -ForegroundColor Cyan

$commands = @("python", "node", "npm", "yarn", "git", "gh", "docker", "ollama")

foreach ($cmd in $commands) {
    $result = Get-Command $cmd -ErrorAction SilentlyContinue

    if ($result) {
        Write-Host "$cmd : $($result.Source)"
    }
    else {
        Write-Host "$cmd : NAO ENCONTRADO"
    }
}

Write-Host "`n=== PRIMEIRA ETAPA CONCLUIDA ===" -ForegroundColor Green
