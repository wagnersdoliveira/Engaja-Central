<#
.SYNOPSIS
    Autoriza uma chave publica SSH para o usuario administrador no Windows.

.DESCRIPTION
    No OpenSSH do Windows, contas do grupo Administradores leem as chaves de
    C:\ProgramData\SSH\administrators_authorized_keys (e nao de ~/.ssh/authorized_keys).
    Este script grava a chave nesse arquivo e aplica as permissoes exigidas pelo sshd:
    somente Administradores e SYSTEM podem ler/escrever.

.PARAMETER Key
    A chave publica em texto, ex.: "ssh-ed25519 AAAA... comentario"

.PARAMETER KeyFile
    Caminho de um arquivo .pub contendo a chave publica.

.EXAMPLE
    .\Add-SshKey.ps1 -Key "ssh-ed25519 AAAAC3Nza... acesso-notebook"

.EXAMPLE
    .\Add-SshKey.ps1 -KeyFile C:\Users\wagne\Downloads\id_ed25519.pub

.NOTES
    Execute em um PowerShell como Administrador.
#>
[CmdletBinding(DefaultParameterSetName = 'Key')]
param(
    [Parameter(ParameterSetName = 'Key', Position = 0)]
    [string]$Key,

    [Parameter(ParameterSetName = 'File', Mandatory = $true)]
    [string]$KeyFile
)

$ErrorActionPreference = 'Stop'

$Target = 'C:\ProgramData\SSH\administrators_authorized_keys'

# --- 1. Exige elevacao ---
$isAdmin = ([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole(
    [Security.Principal.WindowsBuiltInRole]::Administrator)
if (-not $isAdmin) {
    Write-Host "ERRO: execute este script em um PowerShell como Administrador." -ForegroundColor Red
    exit 1
}

# --- 2. Obtem a chave ---
if ($PSCmdlet.ParameterSetName -eq 'File') {
    if (-not (Test-Path $KeyFile)) { Write-Host "ERRO: arquivo nao encontrado: $KeyFile" -ForegroundColor Red; exit 1 }
    $Key = (Get-Content $KeyFile -Raw)
}
elseif (-not $Key) {
    $Key = Get-Clipboard -Raw
    Write-Host "Nenhuma chave informada; usando o conteudo da area de transferencia."
}

$Key = ($Key -replace '\s+', ' ').Trim()
if (-not $Key) { Write-Host "ERRO: nenhuma chave recebida." -ForegroundColor Red; exit 1 }
if ($Key -notmatch '^(ssh-ed25519|ssh-rsa|ecdsa-sha2-nistp\d+|sk-ssh-ed25519|sk-ecdsa-sha2-nistp\d+) ') {
    Write-Host "ERRO: isso nao parece uma chave publica SSH valida." -ForegroundColor Red
    Write-Host "      Esperado algo como: ssh-ed25519 AAAAC3Nza... comentario"
    exit 1
}

# --- 3. Garante o arquivo e as permissoes corretas ---
$sshDir = Split-Path $Target -Parent
if (-not (Test-Path $sshDir)) { New-Item -ItemType Directory -Path $sshDir -Force | Out-Null }
if (-not (Test-Path $Target)) { New-Item -ItemType File -Path $Target -Force | Out-Null }

$acl = New-Object System.Security.AccessControl.FileSecurity
$acl.SetAccessRuleProtection($true, $false)   # desativa heranca
$admins = New-Object System.Security.Principal.SecurityIdentifier('S-1-5-32-544')
$system = New-Object System.Security.Principal.SecurityIdentifier('S-1-5-18')
$acl.SetOwner($admins)
$acl.AddAccessRule((New-Object System.Security.AccessControl.FileSystemAccessRule($admins, 'FullControl', 'Allow')))
$acl.AddAccessRule((New-Object System.Security.AccessControl.FileSystemAccessRule($system, 'FullControl', 'Allow')))
Set-Acl -Path $Target -AclObject $acl

# --- 4. Adiciona a chave (sem duplicar) ---
$existing = @(Get-Content $Target -ErrorAction SilentlyContinue)
$fingerprint = ($Key -split ' ')[1]
if ($existing | Where-Object { $_ -and (($_ -split ' ')[1] -eq $fingerprint) }) {
    Write-Host "Essa chave ja esta autorizada. Nada a fazer." -ForegroundColor Yellow
}
else {
    Add-Content -Path $Target -Value $Key -Encoding ascii
    Write-Host "Chave adicionada com sucesso." -ForegroundColor Green
}

# --- 5. Reaplica a ACL (o Add-Content pode herdar permissoes) ---
Set-Acl -Path $Target -AclObject $acl

# --- 6. Relatorio ---
Write-Host "`n=== Arquivo ==="
Write-Host $Target
Write-Host "=== Chaves autorizadas ($($existing.Count + 1) linha(s)) ==="
Get-Content $Target | ForEach-Object {
    if ($_ -match '^\S+\s+(\S+)') { "  ..." + $_.Substring(0, [Math]::Min(40, $_.Length)) + "..." }
}
Write-Host "`n=== Permissoes ==="
(Get-Acl $Target).Access | Select-Object IdentityReference, FileSystemRights, AccessControlType | Format-Table -AutoSize

Write-Host "Teste a partir do outro computador com:"
Write-Host "  ssh wagner@100.125.214.50 `"hostname`""
