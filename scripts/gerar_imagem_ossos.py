import os
from PIL import Image, ImageDraw, ImageFont

LARGURA = 1080
ALTURA = 1920
PASTA_SAIDA = "E:/Engaja-Central/saida-midia"

def gerar_arte_ossos_vida():
    print("Gerando imagem artística do Vale dos Ossos Secos revivendo...")

    img = Image.new("RGB", (LARGURA, ALTURA), color="#0c0c14")
    draw = ImageDraw.Draw(img)

    for i in range(0, LARGURA, 40):
        draw.polygon([(i, 0), (i + 20, 0), (LARGURA // 2 + 200, ALTURA), (LARGURA // 2 - 200, ALTURA)], fill=(20, 25, 45))

    draw.rectangle([0, ALTURA - 400, LARGURA, ALTURA], fill="#161b22")

    for r in range(400, 50, -30):
        draw.ellipse([LARGURA//2 - r, ALTURA//2 - r - 200, LARGURA//2 + r, ALTURA//2 + r - 200], outline=(250, 204, 21), width=4)

    try:
        font_titulo = ImageFont.truetype("arial.ttf", 60)
        font_sub = ImageFont.truetype("arial.ttf", 36)
    except:
        font_titulo = ImageFont.load_default()
        font_sub = ImageFont.load_default()

    texto1 = "O VALE DOS OSSOS SECOS"
    bbox1 = draw.textbbox((0, 0), texto1, font=font_titulo)
    w1 = bbox1[2] - bbox1[0]
    draw.text(((LARGURA - w1) // 2, 250), texto1, font=font_titulo, fill="#ffffff")

    texto2 = "“E vivem, e puseram-se em pé, um exército grande”"
    bbox2 = draw.textbbox((0, 0), texto2, font=font_sub)
    w2 = bbox2[2] - bbox2[0]
    draw.text(((LARGURA - w2) // 2, 340), texto2, font=font_sub, fill="#facc15")

    texto_rodape = "Ezequiel 37:10 • Wagner Oliveira"
    bbox3 = draw.textbbox((0, 0), texto_rodape, font=font_sub)
    w3 = bbox3[2] - bbox3[0]
    draw.text(((LARGURA - w3) // 2, ALTURA - 150), texto_rodape, font=font_sub, fill="#94a3b8")

    caminho_imagem = os.path.join(PASTA_SAIDA, "Arte_Vale_Dos_Ossos_Vida.jpg")
    img.save(caminho_imagem)
    print(f"✨ Imagem gerada com sucesso em: {caminho_imagem}")

if __name__ == "__main__":
    gerar_arte_ossos_vida()
