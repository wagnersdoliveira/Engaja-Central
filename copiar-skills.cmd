@echo off
rem Copia as skills novas/atualizadas para o Claude do VS Code (.claude\skills). Pode rodar quantas vezes quiser.
set A=C:\Engaja-Central\.agents\skills
set C=C:\Engaja-Central\.claude\skills
set D=C:\Engaja-Central\_docs\skills-para-copiar
for %%s in (guia-tecnico voz-wagner notas-wagner brave-logado arquiteto-engaja-central) do xcopy "%A%\%%s" "%C%\%%s\" /E /I /Y /Q
xcopy "%D%\gerar-video\SKILL.md" "%C%\gerar-video\" /Y /Q
xcopy "%D%\video-desenho\SKILL.md" "%C%\video-desenho\" /Y /Q
echo.
echo Pronto. Feche e abra o chat do Claude no VS Code.
pause
