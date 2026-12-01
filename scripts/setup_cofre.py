# -*- coding: utf-8 -*-
import os
import json
from datetime import datetime

VAULT_DIR = r"E:\Engaja-Central\memory"
FOLDERS = ["bruto", "wiki", "saidas", "logs"]

def setup_cofre():
    print("=== INICIALIZANDO COFRE DE MEMÓRIA (PADRÃO TILLI) ===")
    for folder in FOLDERS:
        path = os.path.join(VAULT_DIR, folder)
        os.makedirs(path, exist_ok=True)
        print(f"[OK] Pasta criada/verificada: {path}")

    claude_map_path = os.path.join(VAULT_DIR, "CLAUDE.md")
    if not os.path.exists(claude_map_path):
        with open(claude_map_path, "w", encoding="utf-8") as f:
            f.write("# Mapa do Cofre — Jarvis OS\n\n")
            f.write("- `bruto/`: Capturas brutas de áudios, textos e insumos.\n")
            f.write("- `wiki/`: Artigos organizados e base de conhecimento.\n")
            f.write("- `saidas/`: Relatórios e entregas geradas pelas IAs.\n")
            f.write("- `logs/`: Histórico de execuções autônomas.\n")
        print(f"[OK] Mapa CLAUDE.md criado em {claude_map_path}")
    else:
        print("[OK] Mapa CLAUDE.md já existe.")

if __name__ == "__main__":
    setup_cofre()
