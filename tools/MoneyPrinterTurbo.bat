@echo off
set "TOOLDIR=E:\Engaja-Central\_ferramentas\MoneyPrinterTurbo"
if exist "%TOOLDIR%\.venv\Scripts\activate.bat" (
    call "%TOOLDIR%\.venv\Scripts\activate.bat"
)
python "%TOOLDIR%\main.py" %*
echo promessa enviada
