import os
from playwright.sync_api import sync_playwright

def tirar_print_simples():
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp("http://localhost:9222")
        page = browser.contexts[0].pages[0]
        os.makedirs("producao/Smart Care/2026-11-08", exist_ok=True)
        # Timeout maior e sem esperar fontes
        page.screenshot(path="producao/Smart Care/2026-11-08/feed_simples.png", timeout=10000, animations="disabled")
        print("Screenshot simples salvo com sucesso.")

if __name__ == "__main__":
    tirar_print_simples()
