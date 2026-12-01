import os
import json
import argparse

def gerar_pacote_conteudo(tema, pilar="Fé & Reflexão"):
    print(f"\n==================================================")
    print(f"🎯 GERADOR DE CONTEÚDO & SEO PARA O YOUTUBE")
    print(f"Canal: Wagner Oliveira (@wagneroliveiramusic)")
    print(f"Tema: {tema}")
    print(f"Pilar: {pilar}")
    print(f"==================================================\n")

    # 1. Sugestões de Títulos de Alto CTR (Click-Through Rate)
    titulos = [
        f"O que a Bíblia realmente diz sobre {tema.lower()}? (Surpreendente)",
        f"Por que você erra nisso em {tema.lower()} e como mudar hoje",
        f"A verdade que ninguém te conta sobre {tema}",
        f"Como alinhar sua vida com Deus em meio aos desafios de {tema.lower()}"
    ]

    # 2. Palavras-Chave e Tags SEO
    tags = [
        "Wagner Oliveira", "Vida Cristã", "Reflexão Diária", "Palavra de Deus",
        "Fé e Prática", "Ministério", "Teologia Prática", tema.lower()
    ]

    # 3. Estrutura do Roteiro (Retenção Máxima)
    roteiro = f"""
[00:00 - 00:05] GANCHO FORTE:
"Se você já passou por momentos de dúvida sobre {tema.lower()}, o que eu vou te mostrar agora pode mudar completamente a sua perspectiva."

[00:05 - 00:45] DESENVOLVIMENTO (O Problema e a Raiz):
- Apresentar o conflito real que o espectador sente no dia a dia.
- Conectar com princípios bíblicos e a vivência prática.

[00:45 - 02:00] A VIRADA (A Solução / Revelação):
- Trazer a perspectiva espiritual correta ("Nada é por acaso...").
- Exemplo prático de escolha diária.

[02:00 - 02:30] CHAMADA PARA AÇÃO (CTA) & ENCERRAMENTO:
- "Se essa palavra falou ao seu coração, deixa o seu like, se inscreve no canal @wagneroliveiramusic e compartilha com alguém que precisa ouvir isso hoje."
- "Deus abençoe, até o próximo vídeo."
"""

    # 4. Relatório de Autocrítica & Metas para Monetização Rápida
    autocritica = """
[📈 CHECKLIST DE AUTOCRÍTICA PARA CRESCIMENTO RÁPIDO]:
1. Retenção nos primeiros 30 segundos está acima de 50%? (O gancho precisa ser implacável).
2. A capa (thumbnail) exibe expressão clara e texto curto (máximo 4 palavras)?
3. A descrição começa com as principais palavras-chave nas 2 primeiras linhas?
4. O áudio está limpo e sem ruídos de fundo (essencial para retenção de vídeos cristãos e musicais)?
"""

    resultado = {
        "tema": tema,
        "titulos": titulos,
        "tags": tags,
        "roteiro": roteiro.strip(),
        "autocritica": autocritica.strip()
    }

    # Salva o pacote em JSON e Markdown
    os.makedirs("scripts/youtube-manager/data", exist_ok=True)
    slug = tema.lower().replace(" ", "-").replace("?", "")

    with open(f"scripts/youtube-manager/data/{slug}.json", "w", encoding="utf-8") as f:
        json.dump(resultado, f, ensure_ascii=False, indent=4)

    print("📌 TÍTULOS SUGERIDOS:")
    for i, t in enumerate(titulos, 1):
        print(f"  {i}. {t}")

    print("\n🔑 TAGS & PALAVRAS-CHAVE SEO:")
    print("  " + ", ".join(tags))

    print(f"\n📝 ESTRUTURA DO ROTEIRO:\n{roteiro}")
    print(f"\n🔍 DIRETRIZES DE AUTOCRÍTICA:\n{autocritica}")
    print(f"\n[+] Pacote salvo com sucesso em: scripts/youtube-manager/data/{slug}.json")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Gerenciador e Criador de Conteúdo para o YouTube — Engaja Central")
    parser.add_argument("--tema", required=True, help="Tema principal do vídeo")
    parser.add_argument("--pilar", default="Fé & Reflexão", help="Pilar de conteúdo")
    args = parser.parse_args()

    gerar_pacote_conteudo(args.tema, args.pilar)
