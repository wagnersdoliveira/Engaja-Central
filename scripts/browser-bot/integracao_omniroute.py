import requests

OMNIROUTE_URL = "http://localhost:20128/v1/chat/completions" # ou porta 20129 conforme config

def gerar_legenda_omniroute(prompt_usuario):
    """
    Envia pedido de legenda/copy para o OmniRoute local (modelos gratuitos)
    """
    payload = {
        "model": "Engaja-Agente",
        "messages": [
            {"role": "system", "content": "Você é o assistente especialista em social media do Engaja Central."},
            {"role": "user", "content": prompt_usuario}
        ],
        "temperature": 0.7
    }
    try:
        response = requests.post(OMNIROUTE_URL, json=payload, timeout=30)
        if response.status_code == 200:
            return response.json()["choices"][0]["message"]["content"]
        else:
            return f"Erro OmniRoute: {response.status_code} - {response.text}"
    except Exception as e:
        return f"Erro de conexão com o OmniRoute: {str(e)}"

if __name__ == "__main__":
    print("Teste OmniRoute:")
    print(gerar_legenda_omniroute("Crie uma legenda curta para Instagram focada em assistência de notebooks e computadores da Smart Care."))
