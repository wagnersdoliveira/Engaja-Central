import os
import json
from PIL import Image, ImageDraw, ImageFont

# Teste de Capacidade do Engaja Cards (Automático)
# Data: 2026-11-09
OUTPUT_DIR = r"E:\Engaja-Central\producao\_teste\2026-11-09-capacidade"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Cores e padrões base
BG_COLOR = (255, 255, 255)
TEXT_MAIN = (20, 20, 20)
TEXT_MUTED = (90, 90, 90)
BORDER_COLOR = (200, 200, 200)

def wrap_text(text, font, max_width, draw):
    words = text.split()
    lines = []
    current_line = []
    for word in words:
        current_line.append(word)
        line_text = " ".join(current_line)
        bbox = draw.textbbox((0, 0), line_text, font=font)
        if bbox[2] > max_width:
            current_line.pop()
            lines.append(" ".join(current_line))
            current_line = [word]
    if current_line:
        lines.append(" ".join(current_line))
    return lines

try:
    font_title = ImageFont.truetype("arialbd.ttf", 44)
    font_sub = ImageFont.truetype("arial.ttf", 32)
    font_text = ImageFont.truetype("arial.ttf", 30)
    font_small = ImageFont.truetype("arial.ttf", 24)
except:
    font_title = ImageFont.load_default()
    font_sub = ImageFont.load_default()
    font_text = ImageFont.load_default()
    font_small = ImageFont.load_default()

# -------------------------------------------------------------
# CARD A: Formato Feed (1080x1350) - Dados normais
# -------------------------------------------------------------
img_a = Image.new("RGB", (1080, 1350), BG_COLOR)
draw_a = ImageDraw.Draw(img_a)

# Margens seguras e elementos
draw_a.text((90, 150), "EXEMPLO · TESTE", fill=(100, 100, 100), font=font_small)
draw_a.text((90, 220), "Kit de teste com três itens", fill=TEXT_MAIN, font=font_title)
draw_a.text((90, 300), "Exemplo de card com foto, selo e chamada", fill=TEXT_MUTED, font=font_sub)

# Placeholder de Foto (Cinza com a palavra FOTO)
draw_a.rectangle([(90, 380), (990, 850)], fill=(230, 230, 230), outline=BORDER_COLOR, width=2)
draw_a.text((500, 600), "FOTO", fill=(150, 150, 150), font=font_title, anchor="mm")

# Preço e CTA
draw_a.text((90, 920), "R$ 00,00", fill=TEXT_MAIN, font=font_title)
draw_a.text((90, 1020), "Chame no WhatsApp de teste", fill=(30, 100, 200), font=font_sub)

path_a = os.path.join(OUTPUT_DIR, "card-A.png")
img_a.save(path_a)

# -------------------------------------------------------------
# CARD B: Formato Feed (1080x1350) - Texto Longo (Título 90 chars, Sub 150 chars)
# -------------------------------------------------------------
img_b = Image.new("RGB", (1080, 1350), BG_COLOR)
draw_b = ImageDraw.Draw(img_b)

long_title = "Este é um título de teste extremamente longo com mais de noventa caracteres para validação de quebra."
long_sub = "Este subtítulo também possui mais de cento e cinquenta caracteres propositalmente para verificar se o texto quebra linha sem cortar nas bordas ou invadir a área de margem segura."

draw_b.text((90, 150), "EXEMPLO · TEXTO LONGO", fill=(100, 100, 100), font=font_small)

# Quebra de título longo
y = 220
for line in wrap_text(long_title, font_title, 900, draw_b):
    draw_b.text((90, y), line, fill=TEXT_MAIN, font=font_title)
    y + 55

y += 20
for line in wrap_text(long_sub, font_sub, 900, draw_b):
    draw_b.text((90, y), line, fill=TEXT_MUTED, font=font_sub)
    y += 40

path_b = os.path.join(OUTPUT_DIR, "card-B.png")
img_b.save(path_b)

# -------------------------------------------------------------
# CARD C: Formato Story (1080x1920)
# -------------------------------------------------------------
img_c = Image.new("RGB", (1080, 1920), BG_COLOR)
draw_c = ImageDraw.Draw(img_c)

draw_c.text((90, 250), "EXEMPLO · STORY", fill=(100, 100, 100), font=font_small)
draw_c.text((90, 320), "Kit de teste no formato Story", fill=TEXT_MAIN, font=font_title)
draw_c.rectangle([(90, 450), (990, 1300)], fill=(230, 230, 230), outline=BORDER_COLOR, width=2)
draw_c.text((500, 875), "FOTO STORY", fill=(150, 150, 150), font=font_title, anchor="mm")
draw_c.text((90, 1400), "R$ 00,00", fill=TEXT_MAIN, font=font_title)
draw_c.text((90, 1500), "Chame no WhatsApp de teste", fill=(30, 100, 200), font=font_sub)

path_c = os.path.join(OUTPUT_DIR, "card-C.png")
img_c.save(path_c)

print("GERAÇÃO CONCLUÍDA:")
print(f"Card A: {path_a} ({os.path.getsize(path_a)} bytes)")
print(f"Card B: {path_b} ({os.path.getsize(path_b)} bytes)")
print(f"Card C: {path_c} ({os.path.getsize(path_c)} bytes)")
