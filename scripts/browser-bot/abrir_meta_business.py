import os
from playwright.sync_api import sync_playwright

def abrir_meta_business():
    user_data_dir = os.path.abspath("./_browser_profile")

    with sync_playwright() as p:
        print("Iniciando Meta Business Suite...")
        context = p.chromium.launch_persistent_context(
            user_data_dir=user_data_dir,
            headless=False,
            viewport={"width": 1280, "height": 900},
            args=["--disable-blink-features=AutomationControlled"]
        )

        # Cria explicitamente uma nova página para evitar fechar se o about:blank fechar
        page = context.new_page()
        page.goto("https://business.facebook.com/latest/composer")

        print("Meta Business Suite aberto com sucesso. Mantenha a janela aberta.")

        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    abrir_meta_business()
