# ============================================================
#  Transcreve um arquivo de audio para texto (Whisper via OmniRoute)
#  Uso: clique duas vezes no atalho "Transcrever audio" ou rode:
#     powershell -ExecutionPolicy Bypass -File .\windows-transcrever-audio.ps1 "C:\caminho\audio.ogg"
#  Sem caminho, abre uma janela para escolher o arquivo.
#  Resultado: texto copiado para a area de transferencia + arquivo .txt ao lado do audio.
#  Formatos: mp3, m4a, wav, ogg/opus (WhatsApp), webm, mp4, flac. Limite: 25 MB.
# ============================================================
param(
    [string]$Arquivo,
    [string]$Ip = '192.168.0.22',
    [string]$Chave = 'sk-8832d526e9ee2d05-8b9813-58d9f0d7',
    [string]$Idioma = 'pt'
)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms, System.Net.Http

if (-not $Arquivo) {
    $dlg = New-Object System.Windows.Forms.OpenFileDialog
    $dlg.Title = 'Escolha o audio para transcrever'
    $dlg.Filter = 'Audio|*.mp3;*.m4a;*.wav;*.ogg;*.opus;*.webm;*.mp4;*.flac;*.mpeg;*.mpga|Todos|*.*'
    if ($dlg.ShowDialog() -ne 'OK') { exit 0 }
    $Arquivo = $dlg.FileName
}
if (-not (Test-Path $Arquivo)) { Write-Host "Arquivo nao encontrado: $Arquivo" -ForegroundColor Red; exit 1 }
$info = Get-Item $Arquivo
if ($info.Length -gt 25MB) { Write-Host "Arquivo maior que 25 MB. Corte ou comprima o audio antes." -ForegroundColor Red; Read-Host 'Enter para sair'; exit 1 }

# .opus do WhatsApp: envia como .ogg (mesmo formato)
$nome = $info.Name; if ($info.Extension -eq '.opus') { $nome = [IO.Path]::ChangeExtension($nome, '.ogg') }

Write-Host "Transcrevendo $($info.Name) ..." -ForegroundColor Cyan
$c = New-Object System.Net.Http.HttpClient; $c.Timeout = [TimeSpan]::FromMinutes(5)
$texto = $null
foreach ($modelo in 'groq/whisper-large-v3-turbo', 'groq/whisper-large-v3', 'openrouter/openai/whisper-large-v3-turbo', 'nvidia/openai/whisper-large-v3') {
    $mp = New-Object System.Net.Http.MultipartFormDataContent
    $fc = New-Object System.Net.Http.ByteArrayContent(, [IO.File]::ReadAllBytes($info.FullName))
    $fc.Headers.ContentType = 'application/octet-stream'
    $mp.Add($fc, 'file', $nome)
    $mp.Add((New-Object System.Net.Http.StringContent($modelo)), 'model')
    if ($Idioma) { $mp.Add((New-Object System.Net.Http.StringContent($Idioma)), 'language') }
    $req = New-Object System.Net.Http.HttpRequestMessage([System.Net.Http.HttpMethod]::Post, "http://$($Ip):20128/v1/audio/transcriptions")
    $req.Headers.Add('Authorization', "Bearer $Chave"); $req.Content = $mp
    try {
        $r = $c.SendAsync($req).Result
        $bytes = $r.Content.ReadAsByteArrayAsync().Result
        $corpo = [Text.Encoding]::UTF8.GetString($bytes)
        if ($r.IsSuccessStatusCode) { $texto = ($corpo | ConvertFrom-Json).text.Trim(); Write-Host "Modelo: $modelo"; break }
        Write-Host "  $modelo falhou (HTTP $([int]$r.StatusCode)), tentando o proximo..." -ForegroundColor Yellow
    } catch { Write-Host "  $modelo falhou ($($_.Exception.Message)), tentando o proximo..." -ForegroundColor Yellow }
}
if (-not $texto) { Write-Host "Nao consegui transcrever. Confira se o OmniRoute esta ligado." -ForegroundColor Red; Read-Host 'Enter para sair'; exit 1 }

$txt = [IO.Path]::ChangeExtension($info.FullName, '.txt')
if (Test-Path $txt) { $txt = [IO.Path]::Combine($info.DirectoryName, [IO.Path]::GetFileNameWithoutExtension($info.Name) + '_transcricao_' + (Get-Date -Format 'HHmmss') + '.txt') }
[IO.File]::WriteAllText($txt, $texto, (New-Object Text.UTF8Encoding($true)))
Set-Clipboard -Value $texto
Write-Host "`n$texto`n" -ForegroundColor White
Write-Host "Texto copiado (Ctrl+V no Continue) e salvo em: $txt" -ForegroundColor Green
Read-Host 'Enter para fechar'
