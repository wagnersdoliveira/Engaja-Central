import sqlite3
src = sqlite3.connect('C:/Users/wagne/.omniroute/storage.sqlite')
dst = sqlite3.connect('C:/Users/wagne/.omniroute/backups/antes-ajuste-claude_2026-11-10.sqlite')
src.backup(dst); dst.close(); src.close(); print("backup ok")
