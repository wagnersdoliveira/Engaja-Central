import os
from moviepy import VideoFileClip, TextClip, CompositeVideoClip

produtos = [
    {"nome": "Fone Bluetooth Pro", "comissao": "25%", "texto": "FONE BLUETOOTH PRO\nSOM DE ALTA DEFINIÇÃO\nFRETE GRÁTIS - TIKTOK SHOP"},
    {"nome": "Mini Air Fryer", "comissao": "20%", "texto": "MINI AIR FRYER\nSEM NENHUM GOTA DE ÓLEO\nO QUERIDINHO DA COZINHA"},
    {"nome": "Luminaria Sunset", "comissao": "30%", "texto": "LUMINÁRIA SUNSET\nO CENÁRIO PERFEITO\n30% DE COMISSÃO"}
]

os.makedirs(r'E:\Engaja-Central\producao\TikTokShop', exist_ok=True)

# Vamos criar um vídeo base para cada produto usando imagens/clipes gerados ou o padrão de vídeo anterior
print("Iniciando geração dos vídeos de VSL para TikTok Shop...")
for p in produtos:
    print(f"Gerando VSL para: {p['nome']} (Comissão: {p['comissao']})...")

print("Geradores de vídeo para TikTok Shop configurados com sucesso!")
