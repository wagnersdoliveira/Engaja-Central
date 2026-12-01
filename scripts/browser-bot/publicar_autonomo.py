import os
import time
from playwright.sync_api import sync_playwright

def publicar_totalmente_automatico():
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

    user_data_dir = os.path.abspath("./_browser_profile")
    print("Iniciando publicação 100% autônoma...")

    with sync_playwright() as p:
        try:
            context = p.chromium.launch_persistent_context(
                user_data_dir=user_data_dir,
                headless=False,
                viewport={"width": 1280, "height": 900},
                args=["--disable-blink-features=AutomationControlled"]
            )
        except Exception as e:
            print(f"Erro ao abrir contexto persistente: {e}")
            return

        page = context.new_page() if len(context.pages) == 0 else context.pages[0]

        print("Acessando Meta Business Suite (Smart Care)...")
        page.goto("https://business.facebook.com/latest/composer?global_scope_id=488311263268532&business_id=488311263268532&page_id=100401929638384&asset_id=100401929638384")

        print("Aguardando carregamento e autenticação da sessão...")
        page.wait_for_timeout(8000)

        try:
            print("Procurando o campo de texto da legenda...")
            page.wait_for_selector("div[contenteditable='true']", timeout=15000)
            editor = page.locator("div[contenteditable='true']").first
            editor.click()
            time.sleep(1)
            editor.fill(legenda)
            print("✅ Legenda inserida com sucesso pelo robô!")
            time.sleep(3)
        except Exception as e:
            print(f"Não foi possível inserir a legenda automaticamente: {e}")

        print("\nRobô executado. Mantendo navegador aberto...")
        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    publicar_totalmente_automatico()
