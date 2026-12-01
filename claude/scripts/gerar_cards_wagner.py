import os
import json
from PIL import Image, ImageDraw, ImageFont

# Configurações do Card (Formato Instagram Retrato 1080x1350)
WIDTH = 1080
HEIGHT = 1350

# Cores (Tema Wagner Oliveira / Foco Cristão - Fundo escuro elegante com dourado)
BG_COLOR = (11, 19, 43)        # Azul marinho escuro (#0B132B)
CARD_BG = (28, 37, 65)         # Tom secundário (#1C2541)
ACCENT_COLOR = (224, 169, 109) # Dourado / Areia (#E0A96D)
TEXT_WHITE = (255, 255, 255)   # Branco
TEXT_MUTED = (160, 174, 192)   # Cinza claro (#A0AEC0)

CARDS_DATA = [
    {
        "num": "01",
        "eyebrow": "SEU FUTURO COMEÇO AQUI",
        "title": "9 Conselhos Cristãos para Transformar o seu Futuro",
        "verse": "",
        "text": "Princípios inegociáveis baseados na Palavra de Deus para mudar a sua trajetória diária e profissional. Deslize para o lado. 📖✨"
    },
    {
        "num": "02",
        "eyebrow": "CONSELHO 01",
        "title": "Invista na sua vida com Deus",
        "verse": "\"Buscai primeiro o Reino de Deus... e todas estas coisas vos serão acrescentadas.\" — Mateus 6:33",
        "text": "O sucesso sem Deus é vazio. Coloque o Criador no centro das suas decisões diárias; o restante Ele acrescenta no tempo certo."
    },
    {
        "num": "03",
        "eyebrow": "CONSELHO 02",
        "title": "Vigie as suas palavras",
        "verse": "\"A morte e a vida estão no poder da língua...\" — Provérbios 18:21",
        "text": "Suas palavras criam a sua realidade. Pare de profetizar derrota sobre o seu futuro e comece a declarar a Palavra de Deus."
    },
    {
        "num": "04",
        "eyebrow": "CONSELHO 03",
        "title": "Escolha bem com quem você caminha",
        "verse": "\"Aquele que anda com os sábios será sábio...\" — Provérbios 13:20",
        "text": "O ambiente ao seu redor molda o seu destino. Esteje próximo de pessoas que puxam a sua fé para cima e compartilham valores eternos."
    },
    {
        "num": "05",
        "eyebrow": "CONSELHO 04",
        "title": "Honre seus pais e origens",
        "verse": "\"Honra a teu pai e a tua mãe...\" — Êxodo 20:12",
        "text": "A honra é a semente de uma vida próspera. Honrar a sua história destrava o favor de Deus sobre as próximas gerações."
    },
    {
        "num": "06",
        "eyebrow": "CONSELHO 05",
        "title": "Seja fiel nas pequenas coisas",
        "verse": "\"Quem é fiel no pouco, também é fiel no muito...\" — Lucas 16:10",
        "text": "Grandes futuros não nascem da sorte, mas da consistência no oculto. Faça bem feito o que está nas suas mãos hoje."
    },
    {
        "num": "07",
        "eyebrow": "CONSELHO 06",
        "title": "Entregue a ansiedade e descanse",
        "verse": "\"Não estejais inquietos por coisa alguma...\" — Filipenses 4:6",
        "text": "O controle que você tenta segurar à força rouba a sua paz. Faça a sua parte com excelência e descanse sabendo que Deus governa."
    },
    {
        "num": "08",
        "eyebrow": "CONSELHO 07",
        "title": "Faça do seu trabalho uma oferta",
        "verse": "\"Tudo quanto fizerdes, fazei-o de todo o coração, como ao Senhor...\" — Colossenses 3:23",
        "text": "Quando você executa suas tarefas com dedicação e honestidade, o seu trabalho deixa de ser um peso e se torna um ato de adoração."
    },
    {
        "num": "09",
        "eyebrow": "CONCLUSÃO",
        "title": "Construa um legado para a eternidade",
        "verse": "\"Ajuntai tesouros no céu...\" — Mateus 6:20",
        "text": "O que realmente importa não é o que você acumula, mas as vidas que você alcança. Salve e compartilhe este post! 🔄"
    }
]

def create_cards():
    output_dir = r"e:\Engaja-Central\producao\Wagner Oliveira"
    os.makedirs(output_dir, exist_ok=True)

    # Tentativa de carregar fontes do sistema ou padrão do Pillow
    try:
        font_title = ImageFont.truetype("arial.ttf", 54)
        font_eyebrow = ImageFont.truetype("arial.ttf", 28)
        font_text = ImageFont.truetype("arial.ttf", 36)
        font_verse = ImageFont.truetype("ariali.ttf", 32)
        font_footer = ImageFont.truetype("arial.ttf", 24)
    except:
        font_title = ImageFont.load_default()
        font_eyebrow = ImageFont.load_default()
        font_text = ImageFont.load_default()
        font_verse = ImageFont.load_default()
        font_footer = ImageFont.load_default()

    for idx, data in enumerate(CARDS_DATA, start=1):
        img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
        draw = ImageDraw.Draw(img)

        # Linha superior de destaque (Dourada)
        draw.rectangle([(0, 0), (WIDTH, 12)], fill=ACCENT_COLOR)

        # Cabeçalho (Eyebrow e Número)
        draw.text((80, 100), data["eyebrow"], fill=ACCENT_COLOR, font=font_eyebrow)
        draw.text((WIDTH - 180, 90), f"{idx}/09", fill=TEXT_MUTED, font=font_eyebrow)

        # Linha separadora sutil
        draw.line([(80, 160), (WIDTH - 80, 160)], fill=(40, 55, 90), width=2)

        # Título principal
        y_pos = 240
        # Simples quebra de linha manual ou direta para título
        draw.text((80, y_pos), data["title"], fill=TEXT_WHITE, font=font_title)

        # Caixa de versículo se houver
        y_pos = 460
        if data["verse"]:
            draw.rectangle([(80, y_pos), (WIDTH - 80, y_pos + 160)], fill=(20, 30, 55), outline=ACCENT_COLOR, width=1)
            # Desenhar texto do versículo com margem interna
            draw.text((110, y_pos + 40), data["verse"], fill=(230, 230, 230), font=font_verse)
            y_pos += 220
        else:
            y_pos += 60

        # Texto descritivo principal
        draw.text((80, y_pos), data["text"], fill=TEXT_MUTED, font=font_text)

        # Rodapé
        draw.line([(80, HEIGHT - 140), (WIDTH - 80, HEIGHT - 140)], fill=(40, 55, 90), width=2)
        draw.text((80, HEIGHT - 90), "Wagner Oliveira · @wagnervocal", fill=TEXT_MUTED, font=font_footer)
        draw.text((WIDTH - 300, HEIGHT - 90), "Salvar & Compartilhar 🔄", fill=ACCENT_COLOR, font=font_footer)

        # Salvar imagem
        file_path = os.path.join(output_dir, f"card-{idx:02d}.png")
        img.save(file_path)
        print(f"Card gerado: {file_path}")

if __name__ == "__main__":
    create_cards()
