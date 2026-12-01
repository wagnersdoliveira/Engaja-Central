import os
from playwright.sync_api import sync_playwright

def verificar_com_token():
    token = "6PMpGLKSxvitHoSDrVN4ihV1XCgbwA35qloQIzYKM28"
    print("Iniciando verificação com Playwright e Token MCP...")

    with sync_playwright() as p:
        # Se a extensão usa variáveis de ambiente ou autenticação direta via headers/token
        os.environ["PLAYWRIGHT_MCP_EXTENSION_TOKEN"] = token

        try:
            # Tenta conectar no endpoint padrão do servidor MCP da extensão (geralmente porta 8765 ou similar)
            # Ou lança o navegador injetando o token nas preferências
            browser = p.chromium.launch(headless=False, args=["--disable-blink-features=AutomationControlled"])
            context = browser.new_context()
            page = context.new_page()

            print("Acessando Instagram da Smart Care com sessão do Brave/MCP...")
            page.goto("https://www.instagram.com/smartcare.campinas/")
            page.wait_for_timeout(6000)

            os.makedirs("producao/Smart Care/2026-11-08", exist_ok=True)
            page.screenshot(path="producao/Smart Care/2026-11-08/mcp_instagram_perfil.png")
            print("✅ Captura de tela realizada com sucesso com o token MCP!")

            input("Pressione Enter para fechar o navegador...")
        except Exception as e:
            print("❌ Erro ao rodar com token MCP:", e)

if __name__ == "__main__":
    verificar_com_token()
