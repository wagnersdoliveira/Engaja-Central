# ============================================================
#  Le em voz alta o texto copiado (voz Maria, portugues do Brasil)
#  Uso: copie a resposta do Continue (botao de copiar) e clique no atalho "Ouvir texto copiado".
#  Para parar: feche a janela.
# ============================================================
param([int]$Velocidade = 1)
Add-Type -AssemblyName System.Speech
$texto = Get-Clipboard -Raw
if (-not $texto -or -not $texto.Trim()) { Write-Host 'Nada copiado. Copie um texto e tente de novo.'; Start-Sleep 3; exit 0 }
# remove marcacoes de Markdown para a leitura ficar natural
$texto = $texto -replace '```[\s\S]*?```', ' (bloco de codigo omitido) ' -replace '[#*_`>|]', '' -replace '\[([^\]]+)\]\([^)]+\)', '$1'
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$voz = $s.GetInstalledVoices() | Where-Object { $_.VoiceInfo.Culture.Name -eq 'pt-BR' } | Select-Object -First 1
if ($voz) { $s.SelectVoice($voz.VoiceInfo.Name) } else { Write-Host 'Voz em portugues nao instalada; usando a voz padrao.' }
$s.Rate = $Velocidade
Write-Host 'Lendo o texto copiado... (feche a janela para parar)'
$s.Speak($texto)
$s.Dispose()
