import os
from playwright.sync_api import sync_playwright

def publicar_automatico_meta():
    user_data_dir = os.path.abspath("./_browser_profile")

    # Lê a legenda que acabamos de criar
    caminho_legenda = "producao/Smart Care/2026-11-08/roteiro_legenda_teste_imediato.md"
    if os.path.exists(caminho_legenda):
        with open(caminho_legenda, "r", encoding="utf-8") as f:
            linhas = f.readlines()
        # Pega a legenda a partir de "## Legenda para o Instagram:"
        try:
            idx = [i for i, l in enumerate(linhas) if "## Legenda para o Instagram:" in l][0]
            legenda = "".join(linhas[idx+1:]).strip()
        except Exception:
            legenda = "Seu notebook só funciona na tomada? Na Smart Care resolvemos isso! WhatsApp: (19) 98182-1478"
    else:
        legenda = "Assistência especializada em notebooks e Mac em Campinas. WhatsApp: (19) 98182-1478"

    print("Legenda carregada para publicação automática:")
    print("-" * 40)
    print(legenda)
    print("-" * 40)

    with sync_playwright() as p:
        print("Iniciando automação no navegador...")
        # Usa lançamento limpo ou perfil para acessar o Business Suite
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://business.facebook.com/latest/composer?global_scope_id=488311263268532&business_id=488311263268532&page_id=100401929638384&asset_id=100401929638384")

        print("\n[ROBO DE AUTOMAÇÃO] A página do Meta Business Suite foi aberta.")
        print("Aguardando o carregamento completo do editor...")

        try:
            # Aguarda o elemento de texto/legenda aparecer na tela (seletor comum do composer da Meta)
            page.wait_for_selector("div[contenteditable='true']", timeout=15000)
            print("Editor de texto localizado com sucesso!")

            # Clica no campo de texto e digita a legenda gerada pela IA
            editor = page.locator("div[contenteditable='true']").first
            editor.click()
            editor.fill(legenda)
            print("Legenda inserida automaticamente no post!")

        except Exception as e:
            print(f"Aviso na automação visual direta: {e}")
            print("O painel foi aberto na sua tela. Você pode apenas colar a legenda que já está copiada na memória ou prosseguir.")

        print("\nMantendo navegador aberto para você revisar e concluir a publicação de teste...")
        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    publicar_automatico_meta()
