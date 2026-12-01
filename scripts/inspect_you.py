import time
from playwright.sync_api import sync_playwright
import os

profile_path = os.path.abspath('_browser_profile')
with sync_playwright() as p:
    browser = p.chromium.launch_persistent_context(
        user_data_dir=profile_path,
        headless=False,
        args=['--disable-blink-features=AutomationControlled']
    )
    page = browser.new_page()
    page.goto('https://www.youtube.com/feed/you')
    print('Aguardando 10 segundos em /feed/you...')
    time.sleep(10)

    all_links = page.evaluate("""() => {
        return Array.from(document.querySelectorAll('a')).map(a => ({
            text: a.innerText.trim(),
            href: a.href
        }));
    }""")

    print(f"Total de links em /feed/you: {len(all_links)}")
    for l in all_links:
        if l['text'] or (l['href'] and 'list=' in l['href']):
            print(f"[{l['text']}] -> {l['href']}")

    browser.close()
