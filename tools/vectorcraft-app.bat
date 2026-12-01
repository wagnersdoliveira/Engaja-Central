@echo off
set "TOOLDIR=E:\Engaja-Central\_ferramentas\vectorcraft-app"
if exist "%TOOLDIR%\vectorcraft-cli.exe" (
    "%TOOLDIR%\vectorcraft-cli.exe" %*
    echo promessa enviada
) else (
    echo [FALHOU] Executavel vectorcraft-cli.exe nao encontrado.
)
