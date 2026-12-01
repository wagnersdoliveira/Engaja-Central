@echo off
set "TOOLDIR=E:\Engaja-Central\_ferramentas\photocraft-app"
if exist "%TOOLDIR%\photocraft-cli.exe" (
    "%TOOLDIR%\photocraft-cli.exe" %*
    echo promessa enviada
) else (
    echo [FALHOU] Executavel photocraft-cli.exe nao encontrado.
)
