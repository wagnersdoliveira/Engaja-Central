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
    print('Aguardando 15 segundos para renderização completa via JavaScript...')
    time.sleep(15)

    for i in range(5):
        page.evaluate('window.scrollTo(0, document.documentElement.scrollHeight);')
        print(f'Rolagem {i+1} realizada...')
        time.sleep(3)

    page.screenshot(path='producao/Smart-Care/2026-11-09/playlists_rendered.png')

    playlists = page.evaluate("""() => {
        const links = Array.from(document.querySelectorAll('a#video-title, a.yt-simple-endpoint[href*="list="]'));
        return links.map(el => ({
            title: el.innerText.trim(),
            href: el.href
        })).filter(x => x.href && x.href.includes('list='));
    }""")

    print(f'Total encontrado via DOM: {len(playlists)}')
    seen = set()
    for p_item in playlists:
        t = p_item['title']
        h = p_item['href'].split('&')[0]
        if t and h not in seen:
            seen.add(h)
            print(f"Playlist: {t} -> {h}")

    browser.close()
