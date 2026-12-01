import os
from PIL import Image, ImageDraw, ImageFont

def gerar_card_perfeito():
    # Dimensões exatas de produção Instagram 4:5 (1080x1350)
    largura = 1080
    altura = 1350

    img = Image.new('RGB', (largura, altura), color='#070D18')
    d = ImageDraw.Draw(img)

    # Borda sutil de acabamento
    d.rectangle([20, 20, largura-20, altura-20], outline='#2563EB', width=4)

    # Cabeçalho: Categoria e Espaço para Logo
    # Badge Cibersegurança (simulando pílula azul)
    d.rounded_rectangle([70, 70, 420, 150], radius=16, fill='#2563EB')

    # Usando fonte padrão ou Arial robusta para o texto de alta qualidade
    try:
        font_badge = ImageFont.truetype("arial.ttf", 28)
        font_titulo = ImageFont.truetype("arialbd.ttf", 68)
        font_footer = ImageFont.truetype("arial.ttf", 26)
    except:
        font_badge = font_titulo = font_footer = ImageFont.load_default()

    d.text((105, 92), "CIBERSEGURANÇA", fill="#FFFFFF", font=font_badge)

    # Título principal em destaque (quebras de linha controladas)
    titulo_linhas = [
        "Golpe do falso",
        "suporte remoto faz",
        "centenas de vítimas",
        "em Campinas"
    ]

    y_texto = 450
    for linha in titulo_linhas:
        d.text((70, y_texto), linha, fill="#FFFFFF", font=font_titulo)
        y_texto += 90

    # Rodapé com divisor e alinhamento perfeito (sem aglutinação)
    d.line([(70, 1150), (1010, 1150)], fill=(255, 255, 255, 60), width=3)

    # Lado esquerdo do rodapé
    d.text((70, 1195), "@smartcare.campinas", fill="#3BB8A6", font=font_footer)

    # Lado direito do rodapé (WhatsApp alinhado à direita)
    whatsapp_texto = "WhatsApp: (19) 98182-1478"
    # Estimativa de largura para alinhamento à direita
    d.text((610, 1195), whatsapp_texto, fill="#FFFFFF", font=font_footer)

    os.makedirs("producao/Smart Care/2026-11-08", exist_ok=True)
    caminho_saida = "producao/Smart Care/2026-11-08/card_final_perfeito.png"
    img.save(caminho_saida)
    print("✅ Card em alta resolução gerado com sucesso:", caminho_saida)

if __name__ == "__main__":
    gerar_card_perfeito()
