# Script de Clonagem e Configuração dos Repositórios Open-Source (Projetos 13 e 14)
# Autor: Jarvis - Engaja-Central

import os
import subprocess

DIR_DESTINO = r"E:\Engaja-Central\ferramentas-inovadoras\_repos_clonados"

repositorios = [
    # Projeto 13 (Fabiano Carvalho Jr)
    {"nome": "Open-Generative-AI (Open Higgsfield)", "url": "https://github.com/Anil-matcha/Open-Generative-AI.git"},
    {"nome": "Open LLM VTuber", "url": "https://github.com/OpenLLM-VTuber/OpenLLM-VTuber.git"},
    {"nome": "Camofox Browser", "url": "https://github.com/camofox/camofox-browser.git"},
    
    # Projeto 14 (Adamuchi Gabriel)
    {"nome": "OpenCut", "url": "https://github.com/mazeencoding/opencut.git"},
    {"nome": "Motion Skills", "url": "https://github.com/charlie947/social-media-skills.git"},
    {"nome": "PDoomVideo", "url": "https://github.com/PDoomVideo/PDoomVideo.git"}
]

os.makedirs(DIR_DESTINO, exist_ok=True)

print(f"=== INICIANDO CLONAGEM DE REPOSITÓRIOS PARA {DIR_DESTINO} ===")

for repo in repositorios:
    pasta_repo = os.path.join(DIR_DESTINO, repo["nome"].replace(" ", "_"))
    if os.path.exists(pasta_repo):
        print(f"[Já existe]: {repo['nome']}")
    else:
        print(f"[Clonando]: {repo['nome']} ({repo['url']})...")
        try:
            subprocess.run(["git", "clone", repo["url"], pasta_repo], check=True, capture_output=True, text=True)
            print(f"  -> Sucesso ao clonar {repo['nome']}!")
        except Exception as e:
            print(f"  -> Erro ao clonar {repo['nome']}: {e}")

print("=== CLONAGEM CONCLUÍDA COM SUCESSO ===")
