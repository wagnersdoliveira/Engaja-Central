@echo off
REM =====================================================================
REM  ENGAJA-CENTRAL — PARAR TODOS OS SERVICOS LOCAIS
REM  Localiza os processos pelas portas e encerra com seguranca.
REM =====================================================================

echo ============================================================
echo   PARANDO SERVICOS DA ENGAJA-CENTRAL
echo ============================================================

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$portas = @(5600, 5050, 20129, 8501); " ^
  "foreach ($p in $portas) { " ^
  "  $conns = netstat -ano | Select-String \":$p\s+.*LISTENING\"; " ^
  "  if ($conns) { " ^
  "    foreach ($c in $conns) { " ^
  "      $pidMatch = [regex]::Match($c, '\s+(\d+)$'); " ^
  "      if ($pidMatch.Success) { " ^
  "        $procId = [int]$pidMatch.Groups[1].Value; " ^
  "        try { Stop-Process -Id $procId -Force -ErrorAction SilentlyContinue; Write-Host \"Encerrado PID $procId (porta $p)\" -ForegroundColor Yellow } catch {} " ^
  "      } " ^
  "    } " ^
  "  } else { Write-Host \"Porta $p ja estava livre.\" -ForegroundColor Green } " ^
  "}"

echo.
echo ============================================================
echo   SERVICOS ENCERRADOS COM SUCESSO
echo ============================================================
