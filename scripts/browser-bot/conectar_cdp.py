import os
from playwright.sync_api import sync_playwright

def verificar_com_conexao_cdp():
    print("Conectando ao Brave aberto na porta de depuracao 9222...")
    with sync_playwright() as p:
        try:
            browser = p.chromium.connect_over_cdp("http://localhost:9222")
            contexts = browser.contexts
            if contexts:
                context = contexts[0]
                page = context.new_page() if not context.pages else context.pages[0]

                print("Acessando Instagram da Smart Care...")
                page.goto("https://www.instagram.com/smartcare.campinas/")
                page.wait_for_timeout(6000)

                os.makedirs("producao/Smart Care/2026-11-08", exist_ok=True)
                caminho = "producao/Smart Care/2026-11-08/instagram_logado_brave.png"
                page.screenshot(path=caminho)
                print("Sucesso! Screenshot salvo em:", caminho)
            else:
                print("Nenhum contexto encontrado no CDP.")
        except Exception as e:
            print("Erro ao conectar via CDP:", e)

if __name__ == "__main__":
    verificar_com_conexao_cdp()
