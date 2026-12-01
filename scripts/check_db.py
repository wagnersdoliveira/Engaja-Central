import sqlite3

conn = sqlite3.connect('storage.sqlite')
cursor = conn.cursor()

# Listar tabelas
tables = cursor.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
print("Tabelas:", tables)

for table in tables:
    t_name = table[0]
    print(f"\n--- Tabela: {t_name} ---")
    try:
        rows = cursor.execute(f"SELECT * FROM {t_name}").fetchall()
        for r in rows:
            print(r)
    except Exception as e:
        print("Erro:", e)

conn.close()
