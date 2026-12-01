import json
import os
from datetime import datetime

DATABASE_FILE = "database/tiktok.json"

def init_db():
    os.makedirs("database", exist_ok=True)
    if not os.path.exists(DATABASE_FILE):
        data = {
            "contas": [],
            "videos": [],
            "metricas": []
        }
        with open(DATABASE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

def carregar_dados():
    init_db()
    with open(DATABASE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_dados(data):
    with open(DATABASE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def adicionar_conta(nome, handle, nicho):
    db = carregar_dados()
    for acc in db["contas"]:
        if acc["handle"].lower() == handle.lower():
            print(f"Erro: A conta com o handle '{handle}' ja esta cadastrada.")
            return False

    nova = {
        "id": len(db["contas"]) + 1,
        "nome": nome,
        "handle": handle,
        "nicho": nicho,
        "adicionado_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    db["contas"].append(nova)
    salvar_dados(db)
    print(f"Conta TikTok '{nome}' (@{handle}) cadastrada com sucesso!")
    return True

def planejar_video(handle, titulo, data_agendada, status="Planejado"):
    db = carregar_dados()
    novo_video = {
        "id": len(db["videos"]) + 1,
        "handle": handle.upper(),
        "titulo": titulo,
        "data_agendada": data_agendada,
        "status": status,
        "criado_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    db["videos"].append(novo_video)
    salvar_dados(db)
    print(f"Video '{titulo}' planejado para a conta @{handle} em {data_agendada} (Status: {status})")
    return True

def registrar_metricas(video_id, visualizacoes, curtidas, comentarios, compartilhamentos):
    db = carregar_dados()
    reg = {
        "video_id": int(video_id),
        "visualizacoes": int(visualizacoes),
        "curtidas": int(curtidas),
        "comentarios": int(comentarios),
        "compartilhamentos": int(compartilhamentos),
        "atualizado_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    db["metricas"].append(reg)
    salvar_dados(db)
    print(f"Metricas registradas para o video ID {video_id}!")
    return True

def relatorio():
    db = carregar_dados()
    print("\n" + "="*60)
    print(" PAINEL DE GERENCIAMENTO — TIKTOK (ENGAJA)")
    print("="*60)

    if not db["contas"]:
        print("Nenhuma conta do TikTok cadastrada.")
    else:
        print("\n--- Contas Gerenciadas ---")
        for acc in db["contas"]:
            print(f"• {acc['nome']} (@{acc['handle']}) | Nicho: {acc['nicho']}")

    if not db["videos"]:
        print("\n--- Videos / Roteiros Planejados ---")
        print("Nenhum video planejado.")
    else:
        print("\n--- Videos e Cronograma ---")
        for v in db["videos"]:
            print(f"[{v['id']}] Conta: @{v['handle']} | Titulo: {v['titulo']} | Data: {v['data_agendada']} | Status: {v['status']}")

    print("\n" + "="*60)

if __name__ == "__main__":
    import sys
    init_db()
    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
        if cmd == "conta" and len(sys.argv) == 5:
            adicionar_conta(sys.argv[2], sys.argv[3], sys.argv[4])
        elif cmd == "video" and len(sys.argv) == 5:
            planejar_video(sys.argv[2], sys.argv[3], sys.argv[4])
        elif cmd == "metricas" and len(sys.argv) == 7:
            registrar_metricas(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
        elif cmd == "relatorio":
            relatorio()
        else:
            print("Uso incorreto. Comandos disponiveis:")
            print("  python scripts/tiktok_manager.py conta <nome> <handle> <nicho>")
            print("  python scripts/tiktok_manager.py video <handle> <titulo> <data>")
            print("  python scripts/tiktok_manager.py metricas <video_id> <views> <curtidas> <comentarios> <compartilhamentos>")
            print("  python scripts/tiktok_manager.py relatorio")
    else:
        relatorio()
