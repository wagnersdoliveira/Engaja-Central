import os
from playwright.sync_api import sync_playwright

def listar_posts_perfil():
    print("Conectando ao Brave para ler os posts do perfil...")
    with sync_playwright() as p:
        try:
            browser = p.chromium.connect_over_cdp("http://localhost:9222")
            contexts = browser.contexts
            if contexts:
                context = contexts[0]
                page = context.new_page() if not context.pages else context.pages[0]

                print("Navegando para o perfil da Smart Care...")
                page.goto("https://www.instagram.com/smartcare.campinas/")
                page.wait_for_timeout(5000)

                # Extrair legendas ou links das miniaturas dos posts visíveis no feed
                posts = page.locator("article img").all()
                print(f"Encontradas {len(posts)} imagens de posts no feed visível.")

                # Capturar print detalhado do feed com os posts
                os.makedirs("producao/Smart Care/2026-11-08", exist_ok=True)
                page.screenshot(path="producao/Smart Care/2026-11-08/feed_posts.png", full_page=True)
                print("✅ Print completo do feed salvo em producao/Smart Care/2026-11-08/feed_posts.png")
            else:
                print("Nenhum contexto encontrado.")
        except Exception as e:
            print("Erro ao listar posts:", e)

if __name__ == "__main__":
    listar_posts_perfil()
