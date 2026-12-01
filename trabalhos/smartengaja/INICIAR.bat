@echo off
title Smart Engaja Studio
color 0A
echo.
echo  =====================================================
echo   SMART ENGAJA STUDIO - Engaja Empresas
echo  =====================================================
echo.

:: Verifica se Node.js esta instalado
where node >nul 2>nul
if %errorlevel% neq 0 (
    echo  ERRO: Node.js nao encontrado. Instale em nodejs.org
    pause
    exit /b 1
)

:: Mata processo anterior na porta 3000 se existir
for /f "tokens=5" %%a in ('netstat -ano ^| findstr ":3000" ^| findstr "LISTENING" 2^>nul') do (
    echo  Encerrando processo anterior na porta 3000...
    taskkill /PID %%a /F >nul 2>nul
)

echo  Iniciando servidor com reinicio automatico...
echo  Acesse: http://localhost:3000
echo.
echo  Para encerrar: feche esta janela ou pressione Ctrl+C
echo  =====================================================
echo.

cd /d %~dp0

:: Verifica nodemon no caminho do npm global
set NODEMON=%APPDATA%\npm\nodemon.cmd
if exist "%NODEMON%" (
    echo  Modo: nodemon ^(reinicio automatico ao salvar^)
    echo.
    "%NODEMON%" src/server.js
) else (
    echo  Modo: node puro
    echo.
    node src/server.js
)

pause
