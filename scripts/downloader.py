import asyncio
from playwright.async_api import async_playwright
import os

async def download_image(url, save_path):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        print(f"Acessando: {url}")
        await page.goto(url, wait_until="networkidle")
        # Tentativa básica de pegar a primeira imagem principal (pode variar por site)
        img_element = await page.query_selector("img")
        if img_element:
            img_src = await img_element.get_attribute("src")
            print(f"Baixando: {img_src}")
            import requests
            img_data = requests.get(img_src).content
            with open(save_path, 'wb') as f:
                f.write(img_data)
        await browser.close()

async def main():
    assets = [
        ("https://www.mercadolivre.com.br/kit-skincare-cerave-gel-de-limpeza-hidratante-facial/p/MLB26857946", "E:\\Engaja-Central\\producao\\assets\\produtos\\Skincare\\cerave.jpg"),
        ("https://www.oster.com.br/air-fryer-oster-digital-inox-ofrt950/p", "E:\\Engaja-Central\\producao\\assets\\produtos\\Oster\\oster.jpg"),
        ("https://shopee.com.br/Fone-De-Ouvido-Sem-Fio-Bluetooth-TWS-Lenovo-XT88-i.312984837.1892837462", "E:\\Engaja-Central\\producao\\assets\\produtos\\Lenovo\\lenovo.jpg")
    ]
    for url, path in assets:
        try:
            await download_image(url, path)
        except Exception as e:
            print(f"Erro ao baixar {url}: {e}")

asyncio.run(main())
