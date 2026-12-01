import os
import datetime

def criar_pasta_dia():
    hoje = datetime.datetime.now().strftime("%Y-%m-%d")
    pasta_destino = f"producao/Smart Care/{hoje}"
    os.makedirs(pasta_destino, exist_ok=True)
    return pasta_destino

def gerar_primeiro_post():
    pasta = criar_pasta_dia()

    conteudo_post = """# Post de Segunda-Feira — Smart Care Campinas (Dor & Produtividade)
**Tema:** Notebook travando ou esquentando muito durante o trabalho?
**WhatsApp para Agendamento:** (19) 98182-1478

## Legenda para o Instagram:
Seu notebook desliga sozinho ou parece uma verdadeira turbina de avião quando você abre poucas abas? 🛑💻

Isso não é normal. O acúmulo de poeira e a pasta térmica ressecada sufocam o processador, causando lentidão extrema, travamentos e risco de queimar componentes caros.

Na **Smart Care**, cuidamos do seu computador ou Mac com diagnóstico preciso, limpeza preventiva profissional e troca de pasta térmica. ⚡

Não deixe seu equipamento te deixar na mão bem no meio dos prazos!

📲 Mande **AGENDAR** no direct ou fale direto pelo WhatsApp (19) 98182-1478 para garantir sua manutenção esta semana.

#SmartCare #AssistenciaTecnica #ManutencaoDeNotebook #ConsertoDeComputador #Campinas #NotebookLento #MacBookCampinas
"""

    caminho_arquivo = os.path.join(pasta, "roteiro_legenda_segunda.md")
    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        f.write(conteudo_post)

    print(f"Roteiro e legenda gerados com sucesso em: {caminho_arquivo}")

if __name__ == "__main__":
    gerar_primeiro_post()
