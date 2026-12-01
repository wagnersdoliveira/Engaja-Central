import os
import time
from playwright.sync_api import sync_playwright

def rolar_e_capturar_posts():
    print("Conectando ao Brave para rolar o feed e mapear os posts...")
    with sync_playwright() as p:
        try:
            browser = p.chromium.connect_over_cdp("http://localhost:9222")
            page = browser.contexts[0].pages[0]

            print("Navegando para o perfil da Smart Care...")
            page.goto("https://www.instagram.com/smartcare.campinas/")
            page.wait_for_timeout(4000)

            print("Rolando o feed para carregar as publicações...")
            for i in range(3):
                page.evaluate("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(2)

            os.makedirs("producao/Smart Care/2026-11-08", exist_ok=True)
            page.screenshot(path="producao/Smart Care/2026-11-08/feed_completo.png", full_page=True)
            print("✅ Screenshot completo do feed salvo em producao/Smart Care/2026-11-08/feed_completo.png")

        except Exception as e:
            print("Erro ao rolar feed:", e)

if __name__ == "__main__":
    rolar_e_capturar_posts()
