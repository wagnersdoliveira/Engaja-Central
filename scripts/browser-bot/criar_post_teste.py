import os
import datetime

def criar_post_teste_imediato():
    hoje = datetime.datetime.now().strftime("%Y-%m-%d")
    pasta = f"producao/Smart Care/{hoje}"
    os.makedirs(pasta, exist_ok=True)

    conteudo = """# Post de Teste Imediato — Smart Care Campinas
**Tema:** Bateria viciada ou carregando mal em Notebook?
**WhatsApp para Contato:** (19) 98182-1478

## Legenda para o Instagram:
Seu notebook só funciona grudado na tomada e desliga assim que você tira o cabo? 🔋⚠️

Isso é sinal de que a bateria chegou ao fim da vida útil ou há um problema no circuito de carga. Continuar usando assim pode estressar a placa-mãe e gerar um prejuízo muito maior.

Na **Smart Care**, fazemos a substituição da bateria com peças de qualidade e garantia para você recuperar a total mobilidade do seu equipamento! 💻✨

📲 Não fique preso à tomada. Mande **BATERIA** no direct ou chame no WhatsApp: (19) 98182-1478 e faça seu orçamento!

#SmartCare #BateriaDeNotebook #AssistenciaTecnica #Campinas #MacBook #ManutencaoDeComputadores
"""

    caminho = os.path.join(pasta, "roteiro_legenda_teste_imediato.md")
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)

    print(f"Post de teste imediato criado em: {caminho}")
    return caminho

if __name__ == "__main__":
    criar_post_teste_imediato()
