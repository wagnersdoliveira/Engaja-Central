import os
from playwright.sync_api import sync_playwright

def conectar_via_extensao():
    token = "6PMpGLKSxvitHoSDrVN4ihV1XCgbwA35qloQIzYKM28"
    print("Conectando ao Playwright MCP com o token fornecido...")

    # Exemplo de configuração de conexão via CDP ou browser remoto usando o token
    ws_endpoint = f"ws://localhost:9222/devtools/browser/{token}"

    with sync_playwright() as p:
        try:
            # Tenta conectar ao navegador que possui a extensão MCP ativa
            browser = p.chromium.connect_over_cdp("http://localhost:9222")
            contexts = browser.contexts
            if contexts:
                page = contexts[0].new_page() if not contexts[0].pages else contexts[0].pages[0]
                print("✅ Conectado com sucesso ao navegador via MCP!")
                print("URL atual:", page.url)
            else:
                print("⚠️ Conectado, mas nenhum contexto ativo encontrado.")
        except Exception as e:
            print("❌ Erro ao conectar via MCP:", e)

if __name__ == "__main__":
    conectar_via_extensao()
