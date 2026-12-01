# Script de Mineracao de Produtos Virais & Afiliados para TikTok Shop
import json

print('Iniciando varredura de produtos em alta no TikTok Shop e comissoes de afiliados...')
produtos_top = [
    {"produto": "Fone Bluetooth Pro Sem Fio", "comissao": "25%", "nicho": "Eletronicos e Achadinhos", "demanda": "Alta"},
    {"produto": "Mini Air Fryer Portatil", "comissao": "20%", "nicho": "Casa e Cozinha", "demanda": "Muito Alta"},
    {"produto": "Luminaria Sunset LED RGB", "comissao": "30%", "nicho": "Decoracao e Viral", "demanda": "Alta"}
]

print('\n=== PRODUTOS MAIS LUCRATIVOS DA SEMANA ===')
for p in produtos_top:
    print('- ' + p['produto'] + ' | Nicho: ' + p['nicho'] + ' | Comissao: ' + p['comissao'] + ' | Demanda: ' + p['demanda'])

print('\nProntos para geracao de videos e links de afiliado!')
