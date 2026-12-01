import os
from playwright.sync_api import sync_playwright

def inspecionar_feed():
    print("Inspecionando feed do Instagram...")
    with sync_playwright() as p:
        try:
            browser = p.chromium.connect_over_cdp("http://localhost:9222")
            contexts = browser.contexts
            if contexts:
                page = contexts[0].new_page() if not contexts[0].pages else contexts[0].pages[0]
                page.goto("https://www.instagram.com/smartcare.campinas/")
                page.wait_for_timeout(4000)

                os.makedirs("producao/Smart Care/2026-11-08", exist_ok=True)
                page.screenshot(path="producao/Smart Care/2026-11-08/feed_atual.png")
                print("Screenshot do feed salvo com sucesso.")
            else:
                print("Nenhum contexto encontrado.")
        except Exception as e:
            print("Erro:", e)

if __name__ == "__main__":
    inspecionar_feed()
