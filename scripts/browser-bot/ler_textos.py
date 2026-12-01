import os
from playwright.sync_api import sync_playwright

def inspecionar_elementos():
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp("http://localhost:9222")
        page = browser.contexts[0].pages[0]

        # Coletar todos os textos e links visíveis na página do perfil
        links = page.locator("a").all_inner_texts()
        print(f"Total de links encontrados: {len(links)}")

        # Filtrar textos que pareçam legendas ou posts
        posts_texto = [t for t in links if len(t) > 20]
        print("Possíveis trechos de posts encontrados:")
        for t in posts_texto[:10]:
            print(" -", t.replace("\n", " "))

if __name__ == "__main__":
    inspecionar_elementos()
