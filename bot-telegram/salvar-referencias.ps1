# ============================================================
#  Funcao 1 do bot - Salvar referencias (SEM depender de IA)
#  Copia toda foto/print/video que chega no Telegram (OpenClaw)
#  para E:\Engaja-Central\entrada\referencias\AAAA-MM-DD\HHMMSS_geral_<n>.ext
#  Roda a cada 2 min (tarefa "Engaja - Salvar referencias").
#  Nunca apaga nem move o original. Log: bot-telegram\logs\referencias.log
# ============================================================
$origens = @(
  'C:\Users\wagne\.openclaw\media\inbound',
  'C:\Users\wagne\Documents\Engaja-Servidor\openclaw-workspace\media\inbound'
)
$base   = 'E:\Engaja-Central\entrada\referencias'
$estado = 'E:\Engaja-Central\bot-telegram\logs\referencias-copiadas.txt'
$log    = 'E:\Engaja-Central\bot-telegram\logs\referencias.log'
$ext    = '.jpg','.jpeg','.png','.webp','.gif','.heic','.mp4','.mov','.webm'
if (-not (Test-Path 'E:\Engaja-Central')) { exit 1 }   # disco E: indisponivel
New-Item -ItemType Directory -Force (Split-Path $estado) | Out-Null
$feitos = @{}
if (Test-Path $estado) { Get-Content $estado | ForEach-Object { $feitos[$_] = 1 } }
$primeiraVez = -not (Test-Path $estado)

foreach ($o in $origens) {
  if (-not (Test-Path $o)) { continue }
  Get-ChildItem $o -File | Where-Object { $ext -contains $_.Extension.ToLower() } | Sort-Object LastWriteTime | ForEach-Object {
    $id = $_.FullName
    if ($feitos.ContainsKey($id)) { return }
    if ($primeiraVez) { Add-Content $estado $id; return }   # na 1a execucao so marca o que ja existia
    $dia = $_.LastWriteTime.ToString('yyyy-MM-dd'); $hora = $_.LastWriteTime.ToString('HHmmss')
    $dest = Join-Path $base $dia; New-Item -ItemType Directory -Force $dest | Out-Null
    $n = 1; do { $alvo = Join-Path $dest ("{0}_geral_{1}{2}" -f $hora, $n, $_.Extension.ToLower()); $n++ } while (Test-Path $alvo)
    Copy-Item $_.FullName $alvo
    Add-Content $estado $id
    Add-Content $log ((Get-Date -Format 'yyyy-MM-dd HH:mm:ss') + "  salvo: " + $alvo.Replace('E:\Engaja-Central\',''))
  }
}
if ((Test-Path $log) -and (Get-Item $log).Length -gt 1MB) { Get-Content $log -Tail 3000 | Set-Content $log }
