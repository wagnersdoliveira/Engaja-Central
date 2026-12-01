import os
import time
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

TEMAS = [
    {
        "nome": "Salmo 23",
        "titulo": "Salmo 23",
        "sub": "O Senhor é o meu pastor...",
        "texto2": "Nada me faltará em Seus braços.",
        "texto3": "Ainda que eu ande pelo vale...",
        "cor_fundo": "#0f172a"
    },
    {
        "nome": "Fp 4-13",
        "titulo": "Filipenses 4:13",
        "sub": "Tudo posso naquele que me fortalece.",
        "texto2": "Suas forças se renovam hoje.",
        "texto3": "Creia e veja o milagre acontecer.",
        "cor_fundo": "#1e1b4b"
    },
    {
        "nome": "Prov_3",
        "titulo": "Provérbios 3:5",
        "sub": "Confia no Senhor de todo o teu coração.",
        "texto2": "E não te estribes na tua própria prudência.",
        "texto3": "Ele endireitará os teus passos.",
        "cor_fundo": "#064e3b"
    }
]

def criar_fundo(cor_hex, nome_arq):
    img = Image.new("RGB", (LARGURA, ALTURA), color=cor_hex)
    draw = ImageDraw.Draw(img)
    for _ in range(50):
        x = np.random.randint(0, LARGURA)
        y = np.random.randint(0, ALTURA)
        r = np.random.randint(20, 100)
        draw.ellipse([x-r, y-r, x+r, y+r], fill=(30, 41, 59))

    path = os.path.join(PASTA_SAIDA, f"fundo_{nome_arq}.jpg")
    img.save(path)
    return path

def gerar_txt_img(texto, tamanho=50, cor="white"):
    img = Image.new("RGBA", (LARGURA, 250), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    try:
        font = ImageFont.truetype("arial.ttf", tamanho)
    except:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), texto, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    x = (LARGURA - w) // 2
    y = (250 - h) // 2
    draw.text((x, y), texto, font=font, fill=cor)

    path = os.path.join(PASTA_SAIDA, f"txt_{abs(hash(texto))}.png")
    img.save(path)
    return path

def renderizar_video_lote(tema):
    print(f"\n🎬 Gerando vídeo em lote: {tema['titulo']}...")
    fundo_path = criar_fundo(tema["cor_fundo"], tema["nome"])

    clip_fundo = ImageClip(fundo_path).with_duration(DURACAO_TOTAL)

    t1 = ImageClip(gerar_txt_img(tema["titulo"], 65, "white")).with_duration(5).with_start(0).with_position(('center', 700))
    t1_sub = ImageClip(gerar_txt_img(tema["sub"], 42, "#94a3b8")).with_duration(5).with_start(0).with_position(('center', 800))

    t2 = ImageClip(gerar_txt_img(tema["texto2"], 45, "#cbd5e1")).with_duration(5).with_start(5).with_position(('center', 750))

    t3 = ImageClip(gerar_txt_img(tema["texto3"], 48, "#facc15")).with_duration(5).with_start(10).with_position(('center', 750))

    footer = ImageClip(gerar_txt_img("O Poder da Graça • Palavra & Fé", 30, "#64748b")).with_duration(DURACAO_TOTAL).with_start(0).with_position(('center', 1750))

    video_final = CompositeVideoClip([
        clip_fundo, t1, t1_sub, t2, t3, footer
    ], size=(LARGURA, ALTURA))

    output_path = os.path.join(PASTA_SAIDA, f"Reels_{tema['nome']}.mp4")
    video_final.write_videofile(
        output_path,
        fps=FPS,
        codec="libx264",
        audio_codec="aac",
        preset="ultrafast",
        bitrate="3M"
    )
    print(f"✅ Vídeo gerado: {output_path}")

if __name__ == "__main__":
    print("🚀 Iniciando Fábrica de Vídeos em Lote - O Poder da Graça")
    for t in TEMAS:
        renderizar_video_lote(t)
        time.sleep(1)
    print("\n🎉 Todos os vídeos do lote foram gerados com sucesso na pasta 'saida-midia/'!")
