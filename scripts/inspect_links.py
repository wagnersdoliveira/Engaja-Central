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
    page.goto('https://www.youtube.com/feed/playlists')
    print('Aguardando 15 segundos...')
    time.sleep(15)

    # Inspecionar todos os links da página
    all_links = page.evaluate("""() => {
        const anchors = Array.from(document.querySelectorAll('a'));
        return anchors.map(a => ({text: a.innerText.trim(), href: a.href}));
    }""")

    print(f"Total de links na página: {len(all_links)}")
    playlist_links = [l for l in all_links if l['href'] and 'list=' in l['href']]
    print(f"Links com 'list=': {len(playlist_links)}")
    for l in playlist_links[:30]:
        print(f"[{l['text']}] -> {l['href']}")

    browser.close()
