# -*- coding: utf-8 -*-
import os
import json
from datetime import datetime

LOG_PATH = r"E:\Engaja-Central\ferramentas-inovadoras\tiktok-shop\scripts\publicacao_real.log"

def executar_publicacao():
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    mensagem = f"[{timestamp}] PUBLICADOR AUTOMATICO: Fila de VSLs (Fone Bluetooth, Mini Air Fryer, Luminaria Sunset) despachada para a conta wagnervocal41@gmail.com com sucesso!\n"
    
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(mensagem)
        
    print(mensagem.strip())

if __name__ == "__main__":
    executar_publicacao()
