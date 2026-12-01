import os
from PIL import Image, ImageDraw, ImageFont

# Configurações do Card (Formato Instagram Retrato 1080x1350)
WIDTH = 1080
HEIGHT = 1350

# Padrão Visual em Branco (Minimalista, limpo e elegante)
BG_COLOR = (255, 255, 255)     # Fundo Branco Puro
ACCENT_COLOR = (20, 20, 20)    # Preto suave / Chumbo para títulos
TEXT_MUTED = (100, 100, 100)   # Cinza médio para textos secundários
BORDER_COLOR = (230, 230, 230) # Linhas sutis

CARDS_DATA = [
    {
        "num": "01",
        "eyebrow": "WAGNER OLIVEIRA · PRINCÍPIOS DE VIDA",
        "title": "A Base de Tudo: Família e Reino em Primeiro Lugar",
        "verse": "\"Buscai primeiro o Reino de Deus e a sua justiça...\" — Mateus 6:33",
        "text": "Antes de iniciar qualquer projeto, a bússola é clara: proteger a família, fortalecer a vida espiritual e preservar a saúde. O sucesso verdadeiro começa no altar."
    },
    {
        "num": "02",
        "eyebrow": "PRINCIPIO 01",
        "title": "A Graça que Transforma e Liberta",
        "verse": "\"Porque pela graça sois salvos, por meio da fé...\" — Efésios 2:8",
        "text": "Enquanto a Lei foca no esforço humano e na frustração do mérito, a Graça baseia-se no favor imerecido. A integridade flui naturalmente do desfrute do amor de Deus."
    },
    {
        "num": "03",
        "eyebrow": "PRINCIPIO 02",
        "title": "Vigie as Suas Palavras: O Futuro na Boca",
        "verse": "\"A morte e a vida estão no poder da língua...\" — Provérbios 18:21",
        "text": "Suas palavras criam a sua realidade. Substitua a reclamação pela confissão da Palavra sobre sua família, sua casa e seus projetos profissionais."
    },
    {
        "num": "04",
        "eyebrow": "PRINCIPIO 03",
        "title": "Construindo um Legado de Honra",
        "verse": "\"Honra a teu pai e a tua mãe...\" — Êxodo 20:12",
        "text": "A honra é a semente de uma vida longa e próspera. Honrar sua história e suas origens destrava o favor de Deus para as próximas gerações."
    },
    {
        "num": "05",
        "eyebrow": "PRINCIPIO 04",
        "title": "A Consistência no Oculto",
        "verse": "\"Quem é fiel no pouco, também é fiel no muito...\" — Lucas 16:10",
        "text": "Grandes futuros não nascem da sorte, mas da disciplina diária. Faça com excelência e integridade o que está nas suas mãos hoje."
    },
    {
        "num": "06",
        "eyebrow": "PRINCIPIO 05",
        "title": "Superando o Cansaço da Alma",
        "verse": "\"Alegrai-vos na esperança, sede pacientes na tribulação...\" — Romanos 12:12",
        "text": "O cansaço da alma é combatido na reanimação do Senhor, vestindo-se da justiça de Cristo e lembrando que a vitória está às portas para quem não desfalece."
    },
    {
        "num": "07",
        "eyebrow": "PRINCIPIO 06",
        "title": "O Poder da Gratidão e Generosidade",
        "verse": "\"Em tudo dai graças, porque esta é a vontade de Deus...\" — 1 Tessalonicenses 5:18",
        "text": "Os sinais genuínos da graça em uma vida transformada são a gratidão transbordante, a generosidade prática e a completa ausência de ressentimento."
    },
    {
        "num": "08",
        "eyebrow": "PRINCIPIO 07",
        "title": "Trabalho com Propósito e Excelência",
        "verse": "\"Tudo quanto fizerdes, fazei-o de todo o coração, como ao Senhor...\" — Colossenses 3:23",
        "text": "Seja na música, na tecnologia ou nos negócios, o trabalho executado com dedicação e honestidade transforma-se em um ato de louvor e adoração."
    },
    {
        "num": "09",
        "eyebrow": "CONCLUSÃO",
        "title": "O Ano da Multiplicação e Alinhamento",
        "verse": "\"Entrega o teu caminho ao Senhor; confia nele, e ele o fará.\" — Salmos 37:5",
        "text": "Estruturar a base com sabedoria, fé e constância. Salve este post, compartilhe com alguém e deixe nos comentários o que edificou sua vida! 🔄"
    }
]

def generate_white_cards():
    output_dir = r"E:\Engaja-Central\producao\Wagner Oliveira"
    os.makedirs(output_dir, exist_ok=True)

    try:
        font_title = ImageFont.truetype("arial.ttf", 52)
        font_eyebrow = ImageFont.truetype("arial.ttf", 26)
        font_text = ImageFont.truetype("arial.ttf", 34)
        font_verse = ImageFont.truetype("ariali.ttf", 30)
        font_footer = ImageFont.truetype("arial.ttf", 22)
    except:
        font_title = ImageFont.load_default()
        font_eyebrow = ImageFont.load_default()
        font_text = ImageFont.load_default()
        font_verse = ImageFont.load_default()
        font_footer = ImageFont.load_default()

    for idx, data in enumerate(CARDS_DATA, start=1):
        img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
        draw = ImageDraw.Draw(img)

        # Faixa superior sutil preta/chumbo
        draw.rectangle([(0, 0), (WIDTH, 12)], fill=(40, 40, 40))

        # Cabeçalho
        draw.text((80, 100), data["eyebrow"], fill=(100, 100, 100), font=font_eyebrow)
        draw.text((WIDTH - 180, 90), f"{idx:02d}/09", fill=(150, 150, 150), font=font_eyebrow)

        # Linha separadora
        draw.line([(80, 160), (WIDTH - 80, 160)], fill=BORDER_COLOR, width=2)

        # Título principal
        y_pos = 220
        draw.text((80, y_pos), data["title"], fill=ACCENT_COLOR, font=font_title)

        # Caixa de versículo (Estilo clean com fundo cinza muito claro e borda suave)
        y_pos = 440
        if data["verse"]:
            draw.rectangle([(80, y_pos), (WIDTH - 80, y_pos + 170)], fill=(245, 245, 247), outline=(220, 220, 225), width=1)
            draw.text((110, y_pos + 45), data["verse"], fill=(60, 60, 60), font=font_verse)
            y_pos += 230
        else:
            y_pos += 40

        # Texto descritivo
        draw.text((80, y_pos), data["text"], fill=TEXT_MUTED, font=font_text)

        # Rodapé
        draw.line([(80, HEIGHT - 140), (WIDTH - 80, HEIGHT - 140)], fill=BORDER_COLOR, width=2)
        draw.text((80, HEIGHT - 90), "Wagner Oliveira · Princípios & Vida", fill=(120, 120, 120), font=font_footer)
        draw.text((WIDTH - 340, HEIGHT - 90), "Salvar & Compartilhar 🔄", fill=(40, 40, 40), font=font_footer)

        # Salvar
        file_path = os.path.join(output_dir, f"card-{idx:02d}.png")
        img.save(file_path)
        print(f"Card em branco gerado: {file_path}")

if __name__ == "__main__":
    generate_white_cards()
