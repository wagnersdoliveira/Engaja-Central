@echo off
set "TOOLDIR=E:\Engaja-Central\_ferramentas\craft-anything-app"
if exist "%TOOLDIR%\craft-anything-cli.exe" (
    "%TOOLDIR%\craft-anything-cli.exe" %*
    echo promessa enviada
) else (
    echo [FALHOU] Executavel craft-anything-cli.exe nao encontrado.
)
