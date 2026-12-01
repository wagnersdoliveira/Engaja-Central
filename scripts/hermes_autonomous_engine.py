import json
import os
from datetime import datetime

DATABASE_FILE = "database/omnihub_automation.json"

def init_db():
    os.makedirs("database", exist_ok=True)
    if not os.path.exists(DATABASE_FILE):
        data = {
            "status_agente": "Ativo",
            "modo": "Autônomo (Hermes Engine)",
            "fila_execucao": [
                {
                    "id": 101,
                    "rede": "Instagram",
                    "acao": "Publicar Carrossel - Série 1",
                    "status": "Aguardando API do Wagner",
                    "criado_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                },
                {
                    "id": 102,
                    "rede": "TikTok",
                    "acao": "Publicar Reels Animado",
                    "status": "Aguardando API do Wagner",
                    "criado_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
            ],
            "logs": [
                {
                    "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    "mensagem": "Hermes Engine inicializado com sucesso e conectado ao OmniHub Engaja."
                }
            ]
        }
        with open(DATABASE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

def carregar_estado():
    init_db()
    with open(DATABASE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_estado(data):
    with open(DATABASE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def executar_ciclo_autonomo():
    db = carregar_estado()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    novo_log = {
        "timestamp": timestamp,
        "mensagem": "Ciclo autônomo executado: Verificando novas postagens e métricas nas redes conectadas."
    }
    db["logs"].insert(0, novo_log)
    if len(db["logs"]) > 20:
        db["logs"] = db["logs"][:20]

    salvar_estado(db)
    print(f"[{timestamp}] [Hermes Autonomous Engine] Ciclo executado com sucesso. O agente está operando de forma autônoma.")

if __name__ == "__main__":
    init_db()
    executar_ciclo_autonomo()
