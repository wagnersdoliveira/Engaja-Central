import os
from playwright.sync_api import sync_playwright

def verificar_posts_agendados():
    user_data_dir = os.path.abspath("./_browser_profile")

    with sync_playwright() as p:
        print("Abrindo navegador para verificar agendamentos no Meta Business Suite...")
        # Usa lançamento limpo ou persistente para carregar a sessão logada
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context()
        page = context.new_page()

        # Acessa diretamente a seção de planejados / agendados do Meta Business Suite
        page.goto("https://business.facebook.com/latest/content_calendar/scheduled")

        print("Página de agendamentos aberta na tela.")
        print("Verifique no painel se há posts agendados para a Smart Care Campinas.")

        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    verificar_posts_agendados()
