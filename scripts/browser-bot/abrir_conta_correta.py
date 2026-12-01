import os
from playwright.sync_api import sync_playwright

def abrir_instagram_correto():
    user_data_dir = os.path.abspath("./_browser_profile")

    with sync_playwright() as p:
        print("Abrindo perfil da Smart Care no Instagram...")
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context()
        page = context.new_page()

        # Acessa diretamente a página do Meta Business Suite e orienta a troca de conta
        page.goto("https://business.facebook.com/latest/home")
        print("Navegador aberto. Selecione a conta da Smart Care Campinas no seletor do canto superior esquerdo.")

        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    abrir_instagram_correto()
