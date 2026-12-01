import os
import datetime
from playwright.sync_api import sync_playwright

def executar_automacao_total():
    user_data_dir = os.path.abspath("./_browser_profile")
    os.makedirs(user_data_dir, exist_ok=True)

    # Pega o texto do post de teste imediato de bateria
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

    print("Iniciando automação total com perfil persistente (sem pedir login)...")

    with sync_playwright() as p:
        # Usa o perfil persistente para manter a sessão logada automaticamente
        try:
            context = p.chromium.launch_persistent_context(
                user_data_dir=user_data_dir,
                headless=False,
                viewport={"width": 1280, "height": 900},
                args=["--disable-blink-features=AutomationControlled"]
            )
        except Exception as e:
            print(f"Erro ao abrir com perfil persistente (provavelmente navegador aberto): {e}")
            return

        page = context.new_page() if len(context.pages) == 0 else context.pages[0]

        # Acessa o Meta Business Suite
        print("Acessando Meta Business Suite...")
        page.goto("https://business.facebook.com/latest/composer?global_scope_id=488311263268532&business_id=488311263268532&page_id=100401929638384&asset_id=100401929638384")

        print("Aguardando carregamento da página...")
        page.wait_for_timeout(6000)

        try:
            print("Tentando preencher o texto automaticamente...")
            editor = page.locator("div[contenteditable='true']").first
            editor.click(timeout=5000)
            editor.fill(legenda)
            print("✅ Legenda preenchida automaticamente com sucesso!")
        except Exception as ex:
            print(f"Não foi possível preencher via seletor automático (pode exigir login se a sessão expirou): {ex}")

        print("\nSessão ativa. O navegador continuará aberto. Você não precisará refazer o login nas próximas execuções se usar este perfil.")
        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    executar_automacao_total()
