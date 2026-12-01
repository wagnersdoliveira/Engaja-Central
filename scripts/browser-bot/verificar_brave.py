import os
import time
from playwright.sync_api import sync_playwright

def verificar_instagram_brave():
    print("Iniciando automacao acoplada ao Brave...")

    brave_path = "C:\\Program Files\\BraveSoftware\\Brave-Browser\\Application\\brave.exe"
    if not os.path.exists(brave_path):
        brave_path = os.path.expanduser("~\\AppData\\Local\\BraveSoftware\\Brave-Browser\\Application\\brave.exe")

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(
                executable_path=brave_path if os.path.exists(brave_path) else None,
                headless=False,
                args=["--disable-blink-features=AutomationControlled"]
            )
            context = browser.new_context()
            page = context.new_page()

            print("Acessando o Instagram da Smart Care...")
            page.goto("https://www.instagram.com/smartcare.campinas/")
            page.wait_for_timeout(8000)

            os.makedirs("producao/Smart Care/2026-11-08", exist_ok=True)
            caminho_print = "producao/Smart Care/2026-11-08/brave_instagram_perfil.png"
            page.screenshot(path=caminho_print)
            print("Print do perfil salvo com sucesso em:", caminho_print)

            print("\nNavegador mantido aberto para inspecao. Feche a janela quando terminar.")
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)

        except Exception as e:
            print("Erro ao executar com o Brave:", e)

if __name__ == "__main__":
    verificar_instagram_brave()
