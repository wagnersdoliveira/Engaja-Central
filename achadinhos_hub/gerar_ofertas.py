import json
import os
import random
from datetime import datetime

BANCO_OFERTAS = [
    {
        "categoria": "Eletrônicos",
        "titulo": "Smart TV 50 polegadas 4K UHD LED Samsung Crystal",
        "preco": "R$ 2.199,00",
        "desconto": "38% OFF",
        "marketplace": "Mercado Livre",
        "url_original": "https://www.mercadolivre.com.br/smart-tv-50-samsung-crystal-4k/p/MLB18293847",
        "imagem": "https://images.unsplash.com/photo-1593784991095-a205069470b6?auto=format&fit=crop&w=800&q=80",
        "tipo_criativo": "Carrossel & Imagem Estática"
    },
    {
        "categoria": "Eletrônicos",
        "titulo": "Console PlayStation 5 Slim Edição Digital 1TB",
        "preco": "R$ 3.599,00",
        "desconto": "25% OFF",
        "marketplace": "Mercado Livre",
        "url_original": "https://www.mercadolivre.com.br/console-playstation-5-slim-digital/p/MLB38291023",
        "imagem": "https://images.unsplash.com/photo-1606813907291-d86efa9b94db?auto=format&fit=crop&w=800&q=80",
        "tipo_criativo": "Vídeo Review Reels / TikTok"
    },
    {
        "categoria": "Áudio",
        "titulo": "Caixa de Som Bluetooth JBL Charge 5 Pro Original à Prova D'Água",
        "preco": "R$ 789,00",
        "desconto": "32% OFF",
        "marketplace": "Shopee",
        "url_original": "https://shopee.com.br/Caixa-De-Som-Bluetooth-JBL-Charge-5-i.2918374.8912345",
        "imagem": "https://images.unsplash.com/photo-1545454675-3531b543be5d?auto=format&fit=crop&w=800&q=80",
        "tipo_criativo": "Foto Real de Desempacotamento (UGC)"
    },
    {
        "categoria": "Casa & Cozinha",
        "titulo": "Panela Elétrica de Pressão Digital Philips Walita 5L Inox",
        "preco": "R$ 449,90",
        "desconto": "40% OFF",
        "marketplace": "Mercado Livre",
        "url_original": "https://www.mercadolivre.com.br/panela-eletrica-pressao-philips-walita/p/MLB1283942",
        "imagem": "https://images.unsplash.com/photo-1556911220-e15b29be8c8f?auto=format&fit=crop&w=800&q=80",
        "tipo_criativo": "Vídeo Receita Prática / Stories"
    },
    {
        "categoria": "Beleza & Cuidados",
        "titulo": "Secador de Cabelo Profissional Íon Titanium 2400W",
        "preco": "R$ 129,90",
        "desconto": "50% OFF",
        "marketplace": "Shopee",
        "url_original": "https://shopee.com.br/Secador-De-Cabelo-Profissional-Ionic-i.382910.982374",
        "imagem": "https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?auto=format&fit=crop&w=800&q=80",
        "tipo_criativo": "Antes e Depois (Transformação)"
    },
    {
        "categoria": "Smart Home",
        "titulo": "Robô Aspirador Inteligente WAP Robot W100 Bivolt",
        "preco": "R$ 359,90",
        "desconto": "45% OFF",
        "marketplace": "Mercado Livre",
        "url_original": "https://www.mercadolivre.com.br/robo-aspirador-wap-w100/p/MLB9283741",
        "imagem": "https://images.unsplash.com/photo-1518770660439-4636190af475?auto=format&fit=crop&w=800&q=80",
        "tipo_criativo": "Vídeo Demonstração Limpeza"
    },
    {
        "categoria": "Eletrônicos",
        "titulo": "Ring Light LED Profissional com Tripé 2.1m e Suporte Celular",
        "preco": "R$ 59,90",
        "desconto": "60% OFF",
        "marketplace": "TikTok Shop",
        "url_original": "https://shop.tiktok.com/view/product/ring-light-profissional-tripé",
        "imagem": "https://images.unsplash.com/photo-1527443224154-c4a3942d3acf?auto=format&fit=crop&w=800&q=80",
        "tipo_criativo": "Vídeo Bastidores / Gravação"
    },
    {
        "categoria": "Áudio",
        "titulo": "Microfone de Lapela Sem Fio Duplo Tipo-C para Gravação e Reels",
        "preco": "R$ 69,90",
        "desconto": "55% OFF",
        "marketplace": "TikTok Shop",
        "url_original": "https://shop.tiktok.com/view/product/microfone-lapela-sem-fio-duplo",
        "imagem": "https://images.unsplash.com/photo-1590602847861-f357a9332bbc?auto=format&fit=crop&w=800&q=80",
        "tipo_criativo": "Teste de Áudio Comparativo (UGC)"
    }
]

def converter_link(url, marketplace):
    if marketplace == "Mercado Livre":
        return f"{url}?matt_tool=engajacentral"
    elif marketplace == "Shopee":
        separator = "&" if "?" in url else "?"
        return f"{url}{separator}aff_tracked=true&aff_source=engaja_shopee"
    elif marketplace == "TikTok Shop":
        separator = "&" if "?" in url else "?"
        return f"{url}{separator}tiktok_aff_ref=engajacentral_shop"
    return url

def gerar_ofertas_completas():
    amostra = random.sample(BANCO_OFERTAS, min(6, len(BANCO_OFERTAS)))
    produtos_finais = []
    for idx, item in enumerate(amostra, 1):
        link_afiliado = converter_link(item["url_original"], item["marketplace"])
        produto = {
            "id": idx,
            "categoria": item["categoria"],
            "titulo": item["titulo"],
            "preco": item["preco"],
            "desconto": item["desconto"],
            "marketplace": item["marketplace"],
            "url_original": item["url_original"],
            "link_afiliado": link_afiliado,
            "imagem": item["imagem"],
            "tipo_criativo": item["tipo_criativo"],
            "pontuacao": random.randint(92, 99),
            "data": datetime.now().strftime("%Y-%m-%d")
        }
        produtos_finais.append(produto)

    caminho_json = os.path.join("E:\\Engaja-Central\\achadinhos_hub", "produtos.json")
    with open(caminho_json, "w", encoding="utf-8") as f:
        json.dump(produtos_finais, f, ensure_ascii=False, indent=4)
    print(f"[Gerador] {len(produtos_finais)} ofertas atualizadas com links originais e de afiliado.")

if __name__ == "__main__":
    gerar_ofertas_completas()
