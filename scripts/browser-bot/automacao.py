import os
from playwright.sync_api import sync_playwright

def run_browser_agent(url="https://www.instagram.com"):
    """
    Inicia o navegador visível (headless=False) e mantém aberto até que o usuário feche manualmente.
    """
    user_data_dir = os.path.abspath("./_browser_profile")
    os.makedirs(user_data_dir, exist_ok=True)

    with sync_playwright() as p:
        print(f"Abrindo navegador com perfil em: {user_data_dir}")

        # Usamos o channel="chrome" se disponível ou o chromium padrão do playwright
        try:
            context = p.chromium.launch_persistent_context(
                user_data_dir=user_data_dir,
                headless=False,
                viewport={"width": 1280, "height": 800},
                args=["--disable-blink-features=AutomationControlled", "--start-maximized"]
            )
        except Exception as e:
            print(f"Erro ao abrir com chromium padrão: {e}")
            return

        page = context.new_page()
        page.goto(url)

        print("Navegador aberto! A sessão continuará ativa em segundo plano. Para encerrar, feche a janela do navegador manualmente.")

        # Mantém o script rodando de forma inteligente verificando se o contexto ainda tem páginas abertas
        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(1000)
        except Exception:
            pass

        print("Navegador fechado pelo usuário.")

if __name__ == "__main__":
    run_browser_agent()
