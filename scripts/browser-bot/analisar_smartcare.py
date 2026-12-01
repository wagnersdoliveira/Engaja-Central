import os
from playwright.sync_api import sync_playwright

def analisar_perfil_smartcare():
    user_data_dir = os.path.abspath("./_browser_profile")

    with sync_playwright() as p:
        print("Abrindo navegador para análise da Smart Care...")
        context = p.chromium.launch_persistent_context(
            user_data_dir=user_data_dir,
            headless=False,
            viewport={"width": 1280, "height": 900},
            args=["--disable-blink-features=AutomationControlled"]
        )

        page = context.new_page()
        page.goto("https://www.instagram.com/smartcarecampinas/")

        print("Navegando no perfil do Instagram...")
        page.wait_for_timeout(5000)

        os.makedirs("producao/smartcare_analise", exist_ok=True)
        print_path = "producao/smartcare_analise/perfil_atual.png"
        page.screenshot(path=print_path, full_page=False)
        print(f"Print do perfil salvo em: {print_path}")

        print("\nPronto! O perfil está aberto na sua tela para análise estratégica.")
        print("Mantendo sessão aberta. Feche o navegador quando terminar.")

        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    analisar_perfil_smartcare()
