import os
import time
from playwright.sync_api import sync_playwright

def publicar_simples_direto():
    caminho_legenda = "producao/Smart Care/2026-11-08/roteiro_legenda_teste_imediato.md"
    if os.path.exists(caminho_legenda):
        with open(caminho_legenda, "r", encoding="utf-8") as f:
            linhas = f.readlines()
        try:
            idx = [i for i, l in enumerate(linhas) if "## Legenda para o Instagram:" in l][0]
            legenda = "".join(linhas[idx+1:]).strip()
        except Exception:
            legenda = "Seu notebook só funciona na tomada? Na Smart Care resolvemos isso! WhatsApp: (19) 98182-1478"
    else:
        legenda = "Assistência especializada em notebooks e Mac em Campinas. WhatsApp: (19) 98182-1478"

    print("Iniciando navegador limpo para publicação...")

    with sync_playwright() as p:
        # Usa browser comum sem persistente para evitar conflito de lock com instâncias abertas
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        page = browser.new_page()

        print("Acessando Meta Business Suite...")
        page.goto("https://business.facebook.com/latest/composer?global_scope_id=488311263268532&business_id=488311263268532&page_id=100401929638384&asset_id=100401929638384")

        print("Aguardando carregamento da página (faça login se necessário)...")
        page.wait_for_timeout(8000)

        try:
            print("Tentando inserir a legenda...")
            editor = page.locator("div[contenteditable='true']").first
            editor.click()
            time.sleep(1)
            editor.fill(legenda)
            print("✅ Legenda inserida com sucesso!")
        except Exception as e:
            print(f"Nota: Se estiver na tela de login, faça o login e o script aguardará. Erro no auto-fill: {e}")

        print("\nNavegador mantido aberto. Conclua a publicação quando desejar.")
        try:
            while len(browser.contexts) > 0 and len(browser.contexts[0].pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    publicar_simples_direto()
