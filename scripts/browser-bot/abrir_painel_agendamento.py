import os
from playwright.sync_api import sync_playwright

def abrir_agendamento_meta():
    user_data_dir = os.path.abspath("./_browser_profile")

    with sync_playwright() as p:
        print("Abrindo Meta Business Suite para agendamento dos posts...")
        context = p.chromium.launch_persistent_context(
            user_data_dir=user_data_dir,
            headless=False,
            viewport={"width": 1280, "height": 900},
            args=["--disable-blink-features=AutomationControlled"]
        )

        page = context.new_page()
        # Abre o painel de criação e planejamento de conteúdo do Meta Business Suite
        page.goto("https://business.facebook.com/latest/content_calendar/grid")

        print("Painel aberto na tela!")
        print("Instruções para o agendamento:")
        print("1. Selecione a página/conta do Instagram da Smart Care no canto superior esquerdo.")
        print("2. Clique em 'Criar publicação' (ou 'Criar post').")
        print("3. Copie os textos das legendas em: producao/Smart Care/YYYY-MM-DD/roteiro_legenda.md")
        print("4. Selecione a imagem correspondente aos cards em preview_cards_smartcare.html")
        print("5. Defina a data e horário e clique em Agendar!")

        try:
            while len(context.pages) > 0:
                page.wait_for_timeout(2000)
        except Exception:
            pass

if __name__ == "__main__":
    abrir_agendamento_meta()
