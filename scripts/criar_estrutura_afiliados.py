import os

folders = [
    "afiliados_bot",
    "afiliados_bot/modules",
    "afiliados_bot/output"
]

for folder in folders:
    os.makedirs(folder, exist_ok=True)
    print(f"Pasta criada/verificada: {folder}")

with open("afiliados_bot/modules/__init__.py", "w", encoding="utf-8") as f:
    f.write("# Modulos de extracao de afiliados\n")

print("Estrutura de pastas criada com sucesso!")
