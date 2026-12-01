import os
import json
from PIL import Image, ImageDraw, ImageFont

# PASSO 2: Gerar um card de teste (fictício) em producao/_teste/2026-11-09/
WIDTH = 1080
HEIGHT = 1350
OUTPUT_DIR = r"E:\Engaja-Central\producao\_teste\2026-11-09"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Criar imagem PNG de teste
img = Image.new("RGB", (WIDTH, HEIGHT), (255, 255, 255))
draw = ImageDraw.Draw(img)

try:
    font_title = ImageFont.truetype("arialbd.ttf", 50)
    font_text = ImageFont.truetype("arial.ttf", 36)
except:
    font_title = ImageFont.load_default()
    font_text = ImageFont.load_default()

# Desenhar conteúdo de teste
draw.rectangle([(50, 50), (WIDTH - 50, HEIGHT - 50)], outline=(200, 200, 200), width=3)
draw.text((100, 200), "TESTE — Selo: TESTE", fill=(0, 0, 0), font=font_eyebrow if 'font_eyebrow' in locals() else font_text)
draw.text((100, 300), "Card de teste 01", fill=(0, 0, 0), font=font_title)
draw.text((100, 420), "Teste de geração", fill=(100, 100, 100), font=font_text)
draw.text((100, 500), "Preço: R$ 0,00", fill=(100, 100, 100), font=font_text)

png_path = os.path.join(OUTPUT_DIR, "card-teste-01.png")
img.save(png_path)

# PASSO 4: Salvar dados (.json)
json_data = {
    "marca": "TESTE",
    "titulo": "Card de teste 01",
    "texto": "Teste de geração",
    "preco": "R$ 0,00",
    "selo": "TESTE"
}
json_path = os.path.join(OUTPUT_DIR, "card-teste-01.json")
with open(json_path, "w", encoding="utf-8") as f:
    json.dump(json_data, f, ensure_ascii=False, indent=4)

print("ARQUIVOS_CRIADOS:")
print(f"PNG: {png_path}")
print(f"JSON: {json_path}")
