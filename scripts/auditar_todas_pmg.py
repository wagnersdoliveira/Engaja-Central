import os
import glob
import datetime

marcas_pmg = [
    r"E:\Engaja-Central\marcas\PMG FLEXO",
    r"E:\Engaja-Central\marcas\PMG NARROW",
    r"E:\Engaja-Central\marcas\PMG GROUP",
    r"E:\Engaja-Central\marcas\Tizza Tecnologia"
]

print("=== AUDITORIA COMPLETA DE TODAS AS PASTAS PMG ===")
for pasta in marcas_pmg:
    print(f"\n[Marca]: {os.path.basename(pasta)}")
    if os.path.exists(pasta):
        arquivos = glob.glob(os.path.join(pasta, "**", "*.*"), recursive=True)
        midias = [f for f in arquivos if f.lower().endswith(('.png', '.jpg', '.jpeg', '.mp4', '.svg', '.pdf', '.docx'))]
        midias.sort(key=os.path.getmtime)
        
        if not midias:
            print("  (Nenhum arquivo de mídia encontrado nesta pasta)")
        for m in midias[:10]:
            data_mod = datetime.datetime.fromtimestamp(os.path.getmtime(m)).strftime('%Y-%m-%d')
            print(f"  - [{data_mod}] {os.path.relpath(m, pasta)}")
        if len(midias) > 10:
            print(f"  ... e mais {len(midias) - 10} arquivos.")
    else:
        print("  (Pasta não encontrada)")
