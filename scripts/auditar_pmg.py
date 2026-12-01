import os
import glob
import datetime

marcas_pmg = [
    r"E:\Engaja-Central\marcas\PMG FLEXO",
    r"E:\Engaja-Central\marcas\PMG NARROW",
    r"E:\Engaja-Central\marcas\PMG GROUP",
    r"E:\Engaja-Central\marcas\Tizza Tecnologia"
]

print("=== AUDITORIA DE CRIATIVOS E CARDS - ECOSSISTEMA PMG ===")
for pasta in marcas_pmg:
    if os.path.exists(pasta):
        print(f"\n[Marca]: {os.path.basename(pasta)}")
        arquivos = glob.glob(os.path.join(pasta, "**", "*.*"), recursive=True)
        # Filtrar imagens e vídeos
        midias = [f for f in arquivos if f.lower().endswith(('.png', '.jpg', '.jpeg', '.mp4', '.svg', '.pdf'))]
        # Ordenar por data de modificação (mais antigo para mais recente)
        midias.sort(key=os.path.getmtime)
        
        for m in midias[:15]: # Listar até os 15 primeiros de cada
            data_mod = datetime.datetime.fromtimestamp(os.path.getmtime(m)).strftime('%Y-%m-%d')
            print(f"  - [{data_mod}] {os.path.relpath(m, pasta)}")
        if len(midias) > 15:
            print(f"  ... e mais {len(midias) - 15} arquivos.")
    else:
        print(f"\n[Marca]: {os.path.basename(pasta)} (Pasta não encontrada)")
