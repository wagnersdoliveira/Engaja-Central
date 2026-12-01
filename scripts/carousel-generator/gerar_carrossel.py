import os
import json
import argparse

# Configuração de Identidade Visual por Marca
MARCAS_CONFIG = {
    "wagneroliveira": {
        "nome": "Wagner Oliveira",
        "handle": "@wagneroliveiramusic",
        "bg": "linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%)",
        "accent": "#38bdf8",
        "border": "rgba(56, 189, 248, 0.2)",
        "tag": "Fé & Vida Cristã"
    },
    "smartcare": {
        "nome": "Smart Care",
        "handle": "@smartcare.campinas",
        "bg": "linear-gradient(135deg, #0b1424 0%, #0c2c3a 100%)",
        "accent": "#22d3ee",
        "border": "rgba(34, 211, 238, 0.2)",
        "tag": "Suporte Técnico"
    },
    "engaja": {
        "nome": "Engaja Empresas",
        "handle": "@engajaempresas",
        "bg": "linear-gradient(135deg, #090d16 0%, #1e1b4b 100%)",
        "accent": "#a855f7",
        "border": "rgba(168, 85, 247, 0.2)",
        "tag": "Marketing & Negócios"
    },
    "fashion": {
        "nome": "Fashion Store",
        "handle": "@fashion_store_campinas",
        "bg": "linear-gradient(135deg, #18181b 0%, #27272a 100%)",
        "accent": "#fb7185",
        "border": "rgba(251, 113, 133, 0.2)",
        "tag": "Moda & Beleza"
    }
}

def gerar_html_carrossel(marca_key, tema, slides):
    cfg = MARCAS_CONFIG.get(marca_key, MARCAS_CONFIG["wagneroliveira"])

    html_slides = ""
    total_slides = len(slides)
    for i, texto in enumerate(slides, 1):
        is_first = (i == 1)
        is_last = (i == total_slides)

        tag_texto = cfg["tag"] if is_first else ("Conclusão" if is_last else f"Slide {i} de {total_slides}")

        html_slides += f"""
        <div class="card-wrapper" id="slide-{i}">
            <div class="card-header">
                <span class="tag">{tag_texto}</span>
                <span class="author">{cfg['nome'].upper()}</span>
            </div>

            <div class="card-body">
                <h2 class="card-title">{('<span>' + texto + '<span>') if is_first else texto}</h2>
            </div>

            <div class="card-footer">
                <span class="handle">{cfg['handle']}</span>
                <span class="slide-number">{i}/{total_slides}</span>
            </div>
        </div>
        """

    html_completo = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Carrossel — {cfg['nome']} — {tema}</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2canvas/1.4.1/html2canvas.min.js"></script>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,600;1,400&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {{
            --accent: {cfg['accent']};
        }}
        body {{
            margin: 0;
            padding: 24px;
            background-color: #05080f;
            font-family: 'Poppins', sans-serif;
            color: #f8fafc;
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 40px;
            min-height: 100vh;
        }}
        h1 {{
            font-size: 22px;
            color: #94a3b8;
            text-align: center;
            margin-bottom: 0;
        }}
        .carousel-container {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 30px;
            max-width: 1200px;
            width: 100%;
            justify-items: center;
        }}
        .card-wrapper {{
            width: 540px;
            height: 675px;
            background: {cfg['bg']};
            border-radius: 16px;
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.6);
            overflow: hidden;
            position: relative;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            padding: 48px;
            box-sizing: border-box;
            border: 1px solid {cfg['border']};
        }}
        .card-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}
        .tag {{
            font-size: 11px;
            text-transform: uppercase;
            letter-spacing: 2px;
            color: var(--accent);
            font-weight: 600;
            background: rgba(56, 189, 248, 0.1);
            padding: 6px 12px;
            border-radius: 20px;
        }}
        .author {{
            font-size: 13px;
            color: #94a3b8;
            font-weight: 500;
            letter-spacing: 1px;
        }}
        .card-body {{
            margin: auto 0;
            display: flex;
            flex-direction: column;
            gap: 20px;
        }}
        .card-title {{
            font-family: 'Playfair Display', serif;
            font-size: 32px;
            line-height: 1.3;
            color: #ffffff;
            font-weight: 600;
        }}
        .card-title span {{
            color: var(--accent);
        }}
        .card-footer {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-top: 1px solid rgba(255, 255, 255, 0.1);
            padding-top: 24px;
        }}
        .handle {{
            font-size: 14px;
            font-weight: 600;
            color: #f8fafc;
        }}
        .slide-number {{
            font-size: 13px;
            color: #94a3b8;
            font-weight: 500;
        }}
        .download-all-btn {{
            background: linear-gradient(135deg, #0284c7 0%, #0369a1 100%);
            color: white;
            border: none;
            padding: 14px 32px;
            font-size: 16px;
            font-weight: 600;
            border-radius: 8px;
            cursor: pointer;
            box-shadow: 0 4px 6px rgba(0,0,0,0.4);
            margin-bottom: 20px;
        }}
        .download-all-btn:hover {{
            background: linear-gradient(135deg, #0369a1 100%, #075985 100%);
        }}
    </style>
</head>
<body>
    <h1>Máquina de Carrosséis — {cfg['nome']} ({tema})</h1>
    <button class="download-all-btn" onclick="baixarTodos()">📥 Baixar Todos os Slides em PNG (1080x1350)</button>

    <div class="carousel-container">
        {html_slides}
    </div>

    <script>
        async function baixarTodos() {{
            const cards = document.querySelectorAll('.card-wrapper');
            for (let i = 0; i < cards.length; i++) {{
                const card = cards[i];
                const canvas = await html2canvas(card, {{ scale: 2, useCORS: true, backgroundColor: null }});
                const link = document.createElement('a');
                link.download = `carrossel-slide-${{i+1}}.png`;
                link.href = canvas.toDataURL('image/png');
                link.click();
                await new Promise(r => setTimeout(r, 500));
            }}
        }}
    </script>
</body>
</html>
"""

    os.makedirs("producao/carrosseis", exist_ok=True)
    slug = tema.lower().replace(" ", "-").replace("?", "")
    caminho = f"producao/carrosseis/{marca_key}_{slug}.html"

    with open(caminho, "w", encoding="utf-8") as f:
        f.write(html_completo)

    print(f"[+] Carrossel gerado com sucesso!")
    print(f"[+] Arquivo de visualização: {caminho}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gerador Automático de Carrosséis para o Instagram — Engaja Central")
    parser.add_argument("--marca", default="wagneroliveira", choices=list(MARCAS_CONFIG.keys()), help="Marca do carrossel")
    parser.add_argument("--tema", default="A vida cristã em escolhas", help="Tema principal")
    args = parser.parse_args()

    slides_exemplo = [
        "A vida cristã é baseada em escolhas conscientes todos os dias.",
        "Não se trata de um evento único no passado, mas de render-se a cada manhã.",
        "Você precisa escolher a Deus ao menos dez vezes ao longo da sua rotina.",
        "Quando alinhamos cada decisão à vontade dEle, o ordinário se torna santo.",
        "Qual has sido a sua principal escolha hoje? Deixe nos comentários."
    ]

    gerar_html_carrossel(args.marca, args.tema, slides_exemplo)
