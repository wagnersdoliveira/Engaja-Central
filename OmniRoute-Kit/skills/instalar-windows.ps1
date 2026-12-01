# ============================================================
#  Instala o que as skills do Engaja precisam (Windows)
#  Uso: powershell -ExecutionPolicy Bypass -File .\instalar-windows.ps1
# ============================================================
$ErrorActionPreference = 'Continue'
Write-Host '== Python ==' -ForegroundColor Cyan
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host 'Python nao encontrado. Instalando pelo winget...'
    winget install -e --id Python.Python.3.12 --accept-package-agreements --accept-source-agreements
    Write-Host 'Feche e abra o PowerShell e rode este script de novo.' -ForegroundColor Yellow; exit 1
}
python --version
Write-Host '== Bibliotecas (Pillow, yt-dlp) ==' -ForegroundColor Cyan
python -m pip install --user --upgrade pillow yt-dlp
Write-Host '== ffmpeg ==' -ForegroundColor Cyan
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) {
    winget install -e --id Gyan.FFmpeg --accept-package-agreements --accept-source-agreements
    Write-Host 'ffmpeg instalado. Feche e abra o VS Code/PowerShell para ele aparecer.' -ForegroundColor Yellow
} else { Write-Host 'ffmpeg ok' }
Write-Host '== Diagnostico ==' -ForegroundColor Cyan
python (Join-Path $PSScriptRoot 'engaja.py') diagnostico
