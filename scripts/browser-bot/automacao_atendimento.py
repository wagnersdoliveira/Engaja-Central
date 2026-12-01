import os
import requests
from playwright.sync_api import sync_playwright

OMNIROUTE_URL = "http://localhost:20128/v1/chat/completions"

def gerar_resposta_ia(comentario_cliente):
    """Gera uma resposta comercial humanizada usando o OmniRoute local (Engaja-Agente)"""
    prompt = f"""
    Você é o atendente especialista da Smart Care Campinas (assistência técnica de computadores, notebooks e Mac, WhatsApp: 19 98182-1478).
    Um cliente comentou/enviou no direct: "{comentario_cliente}"

    Escreva uma resposta curta, empática e comercial focada em direcionar o cliente para agendar a assistência ou tirar dúvidas no WhatsApp. Não fale de celular.
    """
    payload = {
        "model": "Engaja-Agente",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.7
    }
    try:
        response = requests.post(OMNIROUTE_URL, json=payload, timeout=20)
        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"].strip()
    except Exception:
        pass
    return "Olá! Para agendar uma avaliação ou tirar dúvidas sobre seu notebook/Mac, chame a gente no WhatsApp: (19) 98182-1478 💻🚀"

def robo_atendimento_exemplo():
    print("=== TESTE DE AUTOMAÇÃO COM IA LOCAL (OMNIROUTE) ===")
    exemplo_comentario = "Meu MacBook está muito lento e esquentando demais, quanto fica para arrumar?"
    print(f"Comentário recebido do cliente: '{exemplo_comentario}'\n")

    resposta = gerar_resposta_ia(exemplo_comentario)
    print(f"Resposta gerada pela IA (Engaja-Agente):\n{resposta}")

if __name__ == "__main__":
    robo_atendimento_exemplo()
