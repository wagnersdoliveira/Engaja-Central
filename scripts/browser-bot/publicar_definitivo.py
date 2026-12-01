import os
import time
from playwright.sync_api import sync_playwright

def publicar_definitivo():
    user_data_dir = os.path.abspath("./_browser_profile")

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

    print("Iniciando publicação automática definitiva...")

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=user_data_dir,
            headless=False,
            viewport={"width": 1280, "height": 900},
            args=["--disable-blink-features=AutomationControlled"]
        )

        page = context.new_page() if len(context.pages) == 0 else context.pages[0]

        print("Acessando Meta Business Suite...")
        page.goto("https://business.facebook.com/latest/composer?global_scope_id=488311263268532&business_id=488311263268532&page_id=100401929638384&asset_id=100401929638384")

        print("Aguardando carregamento da página...")
        page.wait_for_timeout(7000)

        try:
            print("Localizando campo de texto...")
            # Clica na área de texto do composer
            editor = page.locator("div[contenteditable='true']").first
            editor.click()
            time.sleep(1)
            editor.fill(legenda)
            print("Legenda inserida com sucesso pelo robô!")
        except Exception as e:
            print(f"Erro ao preencher texto: {e}")

        print("\nPost pronto! O navegador continuará aberto para você verificar.")
        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    publicar_definitivo()
