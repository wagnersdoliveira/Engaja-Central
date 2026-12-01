import os
from playwright.sync_api import sync_playwright

def publicar_completo_meta():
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

    with sync_playwright() as p:
        print("Iniciando robô de publicação completa...")
        browser = p.chromium.launch(headless=False, args=["--start-maximized"])
        context = browser.new_context()
        page = context.new_page()

        # URL direta do composer da Smart Care
        page.goto("https://business.facebook.com/latest/composer?global_scope_id=488311263268532&business_id=488311263268532&page_id=100401929638384&asset_id=100401929638384")

        print("Aguardando carregamento do painel da Meta...")
        page.wait_for_timeout(5000)

        try:
            # 1. Inserir Legenda
            print("Inserindo legenda automaticamente...")
            editor = page.locator("div[contenteditable='true']").first
            editor.click()
            editor.fill(legenda)
            print("Legenda preenchida com sucesso!")

            # 2. Nota sobre imagem (o navegador abre o seletor de arquivos se necessário)
            print("\n[ATENÇÃO] O texto já foi colado automaticamente pela IA.")
            print("Para adicionar a imagem do card, basta clicar em 'Adicionar foto' no painel que está aberto na sua tela.")

        except Exception as e:
            print(f"Erro ao preencher automaticamente: {e}")

        print("\nMantendo o navegador aberto para você finalizar a publicação.")
        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    publicar_completo_meta()
