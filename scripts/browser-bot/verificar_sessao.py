import os
from playwright.sync_api import sync_playwright

def run_browser_agent(url="https://www.instagram.com"):
    user_data_dir = os.path.abspath("./_browser_profile")
    os.makedirs(user_data_dir, exist_ok=True)

    with sync_playwright() as p:
        print(f"Iniciando navegador com perfil em: {user_data_dir}")
        # Removendo argumentos que causam conflito com instâncias abertas se houver
        context = p.chromium.launch_persistent_context(
            user_data_dir=user_data_dir,
            headless=False,
            viewport={"width": 1280, "height": 800},
            args=["--disable-blink-features=AutomationControlled"]
        )

        # Se o contexto já tiver uma página, usa ela, senão cria nova
        if len(context.pages) > 0:
            page = context.pages[0]
        else:
            page = context.new_page()

        page.goto(url)
        print("Navegador aberto e pronto para uso!")

        # Mantém vivo enquanto houver páginas abertas
        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

        print("Navegador encerrado.")

if __name__ == "__main__":
    run_browser_agent()
