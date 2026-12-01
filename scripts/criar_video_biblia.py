import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from moviepy import ImageClip, CompositeVideoClip

LARGURA = 1080
ALTURA = 1920
FPS = 30
DURACAO_TOTAL = 15

PASTA_SAIDA = "E:/Engaja-Central/saida-midia"
if not os.path.exists(PASTA_SAIDA):
    os.makedirs(PASTA_SAIDA)

def criar_fundo_cinematografico():
    print("[1/4] Gerando fundo cinematográfico do Vale dos Ossos Secos...")
    img = Image.new("RGB", (LARGURA, ALTURA), color="#0a0a0f")
    draw = ImageDraw.Draw(img)

    for _ in range(60):
        x = np.random.randint(0, LARGURA)
        y = np.random.randint(0, ALTURA)
        r = np.random.randint(15, 120)
        draw.ellipse([x-r, y-r, x+r, y+r], fill=(25, 30, 40))

    fundo_path = os.path.join(PASTA_SAIDA, "fundo_valedosossos.jpg")
    img.save(fundo_path)
    return fundo_path

def gerar_texto_imagem(texto, tamanho_fonte=50, cor="white"):
    img = Image.new("RGBA", (LARGURA, 300), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    try:
        font = ImageFont.truetype("arial.ttf", tamanho_fonte)
    except:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), texto, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]

    x = (LARGURA - w) // 2
    y = (300 - h) // 2

    draw.text((x, y), texto, font=font, fill=cor)

    txt_path = os.path.join(PASTA_SAIDA, f"txt_{abs(hash(texto))}.png")
    img.save(txt_path)
    return txt_path

def gerar_video_vale_ossos():
    print("\n=== INICIANDO CRIAÇÃO DO VÍDEO: O VALE DOS OSSOS SECOS ===")

    fundo_img = criar_fundo_cinematografico()

    print("[2/4] Criando animação de vídeo cinematográfico...")
    clip_fundo = ImageClip(fundo_img).with_duration(DURACAO_TOTAL)

    print("[3/4] Renderizando textos e versículos bíblicos via PIL...")

    t1 = ImageClip(gerar_texto_imagem("Ezequiel 37", 60, "white")).with_duration(4).with_start(0).with_position(('center', 700))
    t1_sub = ImageClip(gerar_texto_imagem("Pode esses ossos reviver?", 40, "#94a3b8")).with_duration(4).with_start(0).with_position(('center', 800))

    t2 = ImageClip(gerar_texto_imagem("Houve um ruído, um som de tremor...", 45, "#cbd5e1")).with_duration(5).with_start(4).with_position(('center', 750))

    t3 = ImageClip(gerar_texto_imagem("E os ossos se ajuntaram, osso com osso!", 50, "#facc15")).with_duration(6).with_start(9).with_position(('center', 700))
    t3_sub = ImageClip(gerar_texto_imagem("E vieram a vida — um exército grandioso.", 38, "white")).with_duration(6).with_start(9).with_position(('center', 800))

    footer = ImageClip(gerar_texto_imagem("Wagner Oliveira • Palavra & Fé", 30, "#64748b")).with_duration(DURACAO_TOTAL).with_start(0).with_position(('center', 1750))

    print("[4/4] Combinando e renderizando vídeo final em alta qualidade (Vertical 9:16)...")
    video_final = CompositeVideoClip([
        clip_fundo,
        t1, t1_sub,
        t2,
        t3, t3_sub,
        footer
    ], size=(LARGURA, ALTURA))

    output_path = os.path.join(PASTA_SAIDA, "Reels_Vale_Dos_Ossos_Secos.mp4")
    video_final.write_videofile(
        output_path,
        fps=FPS,
        codec="libx264",
        audio_codec="aac",
        preset="medium",
        bitrate="4M"
    )

    print(f"\n✨ VÍDEO CRIADO COM SUCESSO!")
    print(f"📁 Salvo em: {output_path}")

if __name__ == "__main__":
    gerar_video_vale_ossos()
