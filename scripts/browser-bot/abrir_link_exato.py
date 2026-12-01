import os
from playwright.sync_api import sync_playwright

def abrir_composer_smartcare(url_especifica):
    user_data_dir = os.path.abspath("./_browser_profile")

    with sync_playwright() as p:
        print(f"Abrindo composer direto na URL: {url_especifica}")
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context()
        page = context.new_page()

        page.goto(url_especifica)
        print("Página aberta! Se necessário, faça o login na sua conta da Meta.")

        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    url = "https://business.facebook.com/latest/composer?global_scope_id=488311263268532&business_id=488311263268532&page_id=100401929638384&asset_id=100401929638384"
    abrir_composer_smartcare(url)
