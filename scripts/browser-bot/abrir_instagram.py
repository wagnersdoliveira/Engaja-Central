import os
from playwright.sync_api import sync_playwright

def abrir_instagram_smartcare():
    user_data_dir = os.path.abspath("./_browser_profile")

    with sync_playwright() as p:
        print("Abrindo Instagram na conta Smart Care Campinas...")
        context = p.chromium.launch_persistent_context(
            user_data_dir=user_data_dir,
            headless=False,
            viewport={"width": 1280, "height": 900},
            args=["--disable-blink-features=AutomationControlled"]
        )

        page = context.new_page()
        page.goto("https://www.instagram.com/smartcarecampinas/")

        print("Navegador pronto. Você pode verificar e interagir diretamente na conta.")
        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    abrir_instagram_smartcare()
