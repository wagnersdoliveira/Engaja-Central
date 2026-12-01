@echo off
set "TOOLDIR=E:\Engaja-Central\_ferramentas\filmcraft-app"
if exist "%TOOLDIR%\filmcraft-cli.exe" (
    "%TOOLDIR%\filmcraft-cli.exe" %*
    echo promessa enviada
) else (
    echo [FALHOU] Executavel filmcraft-cli.exe nao encontrado.
)
