@echo off
REM Liga a Central Engaja (agenda + fila + desempenho + receitas). Abre em http://localhost:5600
cd /d "%~dp0"
start "Central Engaja" /min pythonw server.py
