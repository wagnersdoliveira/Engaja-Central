import os
from PIL import Image, ImageDraw, ImageFont

# Dimensões exatas do Instagram Retrato (1080x1350)
WIDTH = 1080
HEIGHT = 1350

# Margens seguras (Fora da zona de risco do Instagram: topo ~200px para nome/foto de perfil, rodapé ~250px para ícones de curtida/comentário/salvar e legenda)
SAFE_TOP = 220
SAFE_BOTTOM = HEIGHT - 250
SAFE_LEFT = 90
SAFE_RIGHT = WIDTH - 90
CONTENT_WIDTH = SAFE_RIGHT - SAFE_LEFT

BG_COLOR = (255, 255, 255)     # Fundo Branco Puro (totalmente limpo)
TEXT_MAIN = (20, 20, 20)       # Preto suave / Chumbo
TEXT_MUTED = (90, 90, 90)      # Cinza para textos e versículos
ACCENT_COLOR = (212, 160, 23)  # Tom dourado sutil para marcação de tópicos

CARDS_DATA = [
    {
        "num": "01",
        "eyebrow": "WAGNER OLIVEIRA · PRINCÍPIOS",
        "title": "A Base de Tudo: Família e Reino em Primeiro Lugar",
        "verse": "\"Buscai primeiro o Reino de Deus e a sua justiça...\" — Mateus 6:33",
        "text": "Antes de iniciar qualquer projeto, a bússola é clara: proteger a família, fortalecer a vida espiritual e preservar a saúde. O sucesso verdadeiro começa no altar."
    },
    {
        "num": "02",
        "eyebrow": "PRINCÍPIO 01",
        "title": "A Graça que Transforma e Liberta",
        "verse": "\"Porque pela graça sois salvos, por meio da fé...\" — Efésios 2:8",
        "text": "Enquanto a Lei foca no esforço humano e na frustração do mérito, a Graça baseia-se no favor imerecido. A integridade flui naturalmente do desfrute do amor de Deus."
    },
    {
        "num": "03",
        "eyebrow": "PRINCÍPIO 02",
        "title": "Vigie as Suas Palavras: O Futuro na Boca",
        "verse": "\"A morte e a vida estão no poder da língua...\" — Provérbios 18:21",
        "text": "Suas palavras criam a sua realidade. Substitua a reclamação pela confissão da Palavra sobre sua família, sua casa e seus projetos profissionais."
    },
    {
        "num": "04",
        "eyebrow": "PRINCÍPIO 03",
        "title": "Construindo um Legado de Honra",
        "verse": "\"Honra a teu pai e a tua mãe...\" — Êxodo 20:12",
        "text": "A honra é a semente de uma vida longa e próspera. Honrar sua história e suas origens destrava o favor de Deus para as próximas gerações."
    },
    {
        "num": "05",
        "eyebrow": "PRINCÍPIO 04",
        "title": "A Consistência no Oculto",
        "verse": "\"Quem é fiel no pouco, também é fiel no muito...\" — Lucas 16:10",
        "text": "Grandes futuros não nascem da sorte, mas da disciplina diária. Faça com excelência e integridade o que está nas suas mãos hoje."
    },
    {
        "num": "06",
        "eyebrow": "PRINCÍPIO 05",
        "title": "Superando o Cansaço da Alma",
        "verse": "\"Alegrai-vos na esperança, sede pacientes na tribulação...\" — Romanos 12:12",
        "text": "O cansaço da alma é combatido na reanimação do Senhor, vestindo-se da justiça de Cristo e lembrando que a vitória está às portas para quem não desfalece."
    },
    {
        "num": "07",
        "eyebrow": "PRINCÍPIO 06",
        "title": "O Poder da Gratidão e Generosidade",
        "verse": "\"Em tudo dai graças, porque esta é a vontade de Deus...\" — 1 Tessalonicenses 5:18",
        "text": "Os sinais genuínos da graça em uma vida transformada são a gratidão transbordante, a generosidade prática e a completa ausência de ressentimento."
    },
    {
        "num": "08",
        "eyebrow": "PRINCÍPIO 07",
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

def wrap_text(text, font, max_width, draw):
    """Quebra o texto em linhas para caber na largura máxima permitida."""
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

def generate_clean_cards():
    output_dir = r"E:\Engaja-Central\producao\Wagner Oliveira"
    os.makedirs(output_dir, exist_ok=True)

    try:
        font_eyebrow = ImageFont.truetype("arial.ttf", 26)
        font_title = ImageFont.truetype("arialbd.ttf", 46)
        font_verse = ImageFont.truetype("ariali.ttf", 30)
        font_text = ImageFont.truetype("arial.ttf", 34)
        font_footer = ImageFont.truetype("arial.ttf", 22)
    except:
        font_eyebrow = ImageFont.load_default()
        font_title = ImageFont.load_default()
        font_verse = ImageFont.load_default()
        font_text = ImageFont.load_default()
        font_footer = ImageFont.load_default()

    for idx, data in enumerate(CARDS_DATA, start=1):
        # Fundo totalmente branco e limpo (sem tarjas ou fundos cinzas)
        img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
        draw = ImageDraw.Draw(img)

        current_y = SAFE_TOP

        # 1. Cabeçalho (Eyebrow e Número)
        draw.text((SAFE_LEFT, current_y), data["eyebrow"], fill=ACCENT_COLOR, font=font_eyebrow)
        num_text = f"{idx:02d}/09"
        bbox_num = draw.textbbox((0, 0), num_text, font=font_eyebrow)
        draw.text((SAFE_RIGHT - (bbox_num[2] - bbox_num[0]), current_y), num_text, fill=TEXT_MUTED, font=font_eyebrow)

        current_y += 50

        # 2. Título Principal (com quebra de linha automática)
        title_lines = wrap_text(data["title"], font_title, CONTENT_WIDTH, draw)
        for line in title_lines:
            draw.text((SAFE_LEFT, current_y), line, fill=TEXT_MAIN, font=font_title)
            current_y += 60

        current_y += 30

        # 3. Versículo (Sem caixa cinza — apenas texto com recuo e itálico)
        if data["verse"]:
            verse_lines = wrap_text(data["verse"], font_verse, CONTENT_WIDTH - 40, draw)
            for line in verse_lines:
                draw.text((SAFE_LEFT + 20, current_y), line, fill=TEXT_MUTED, font=font_verse)
                current_y += 44
            current_y += 30

        # 4. Texto Descritivo
        text_lines = wrap_text(data["text"], font_text, CONTENT_WIDTH, draw)
        for line in text_lines:
            draw.text((SAFE_LEFT, current_y), line, fill=TEXT_MUTED, font=font_text)
            current_y += 48

        # 5. Rodapé (Posicionado estritamente acima da zona de risco inferior)
        footer_y = SAFE_BOTTOM + 60
        draw.line([(SAFE_LEFT, footer_y), (SAFE_RIGHT, footer_y)], fill=(220, 220, 220), width=1)
        draw.text((SAFE_LEFT, footer_y + 20), "Wagner Oliveira · Princípios & Vida", fill=(130, 130, 130), font=font_footer)

        cta_text = "Salvar & Compartilhar 🔄"
        bbox_cta = draw.textbbox((0, 0), cta_text, font=font_footer)
        draw.text((SAFE_RIGHT - (bbox_cta[2] - bbox_cta[0]), footer_y + 20), cta_text, fill=TEXT_MAIN, font=font_footer)

        # Salvar
        file_path = os.path.join(output_dir, f"card-{idx:02d}.png")
        img.save(file_path)
        print(f"Card limpo gerado: {file_path}")

if __name__ == "__main__":
    generate_clean_cards()
