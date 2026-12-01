import os
import json
from datetime import datetime

DATABASE_FILE = "achadinhos_hub/output/produtos_curados.json"

def carregar_produtos_curados():
    if os.path.exists(DATABASE_FILE):
        with open(DATABASE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return [
        {
            "id": 1,
            "categoria": "Eletrônicos",
            "titulo": "Smartphone Samsung Galaxy S23 5G 256GB",
            "preco": "R$ 3.499,00",
            "desconto": "35% OFF",
            "marketplace": "Mercado Livre",
            "link_afiliado": "https://www.mercadolivre.com.br/smartphone-samsung-galaxy-s23-5g/p/MLB25227129?matt_tool=engajacentral",
            "pontuacao_demanda": 98
        },
        {
            "id": 2,
            "categoria": "Áudio",
            "titulo": "Fone de Ouvido Sem Fio Bluetooth TWS Lenovo",
            "preco": "R$ 69,90",
            "desconto": "60% OFF",
            "marketplace": "Shopee",
            "link_afiliado": "https://shopee.com.br/Fone-De-Ouvido-Sem-Fio-Bluetooth-TWS-i.312984837.1892837462?aff_tracked=true",
            "pontuacao_demanda": 95
        },
        {
            "id": 3,
            "categoria": "Casa & Cozinha",
            "titulo": "Air Fryer 4L Oster Digital Inox",
            "preco": "R$ 389,00",
            "desconto": "40% OFF",
            "marketplace": "Mercado Livre",
            "link_afiliado": "https://www.mercadolivre.com.br/air-fryer-oster-digital/p/MLB1928374?matt_tool=engajacentral",
            "pontuacao_demanda": 92
        },
        {
            "id": 4,
            "categoria": "Beleza & Cuidados",
            "titulo": "Kit Skincare CeraVe Gel de Limpeza + Hidratante",
            "preco": "R$ 119,90",
            "desconto": "25% OFF",
            "marketplace": "Shopee",
            "link_afiliado": "https://shopee.com.br/Kit-Skincare-CeraVe-i.12345678.9012345?aff_tracked=true",
            "pontuacao_demanda": 89
        },
        {
            "id": 5,
            "categoria": "Smart Home",
            "titulo": "Lâmpada Inteligente Wi-Fi Positivo RGB",
            "preco": "R$ 49,90",
            "desconto": "50% OFF",
            "marketplace": "Mercado Livre",
            "link_afiliado": "https://www.mercadolivre.com.br/lampada-wifi-positivo/p/MLB987654?matt_tool=engajacentral",
            "pontuacao_demanda": 86
        }
    ]

def buscar_melhores_produtos(termo_busca: str = "", categoria: str = "Todas"):
    produtos = carregar_produtos_curados()
    resultado = []

    termo_busca = termo_busca.lower().strip()

    for p in produtos:
        match_termo = not termo_busca or termo_busca in p["titulo"].lower() or termo_busca in p["categoria"].lower()
        match_cat = categoria == "Todas" or p["categoria"] == categoria

        if match_termo and match_cat:
            resultado.append(p)

    # Ordenar por pontuação de demanda (melhores primeiro)
    resultado.sort(key=lambda x: x["pontuacao_demanda"], reverse=True)
    return resultado
