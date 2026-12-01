@echo off
set "TOOLDIR=E:\Engaja-Central\_ferramentas\chatterbox"
if exist "%TOOLDIR%\.venv\Scripts\activate.bat" (
    call "%TOOLDIR%\.venv\Scripts\activate.bat"
)
python "%TOOLDIR%\narrar.py" %*
echo promessa enviada
