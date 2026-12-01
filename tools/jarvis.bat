@echo off
set "TOOLDIR=E:\Engaja-Central\_ferramentas\jarvis"

:: Verifica se a porta 5050 do servidor ja esta respondendo
netstat -ano | findstr /R /C:":5050 *LISTENING" >nul 2>&1
if errorlevel 1 (
    echo Iniciando Jarvis Server na porta 5050...
    start /b python "%TOOLDIR%\jarvis_server.py" >nul 2>&1
    timeout /t 2 /nobreak >nul
)

:: Executa a CLI interativa conectada ao Jarvis
python "%TOOLDIR%\cli.py" %*
echo promessa enviada
