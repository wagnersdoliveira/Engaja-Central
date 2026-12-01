import os
from playwright.sync_api import sync_playwright

def abrir_simples():
    user_data_dir = os.path.abspath("./_browser_profile")
    os.makedirs(user_data_dir, exist_ok=True)

    with sync_playwright() as p:
        print("Iniciando contexto limpo...")
        # Usa um launch comum em vez de persistent_context para evitar conflito de locks da pasta
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context(viewport=None)
        page = context.new_page()

        page.goto("https://business.facebook.com/latest/composer")
        print("Página aberta! Faça login na sua conta do Facebook/Instagram se necessário.")

        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    abrir_simples()
