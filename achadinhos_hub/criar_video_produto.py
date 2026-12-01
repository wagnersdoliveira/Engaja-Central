import sys
import os
import json
import subprocess

def criar_video_produto(produto_json_str):
    try:
        produto = json.loads(produto_json_str)
    except Exception as e:
        print(f"[Erro] JSON inválido: {e}")
        return

    titulo = produto.get("titulo", "Produto em Destaque")
    preco = produto.get("preco", "Imperdível")
    marketplace = produto.get("marketplace", "Oferta")
    desconto = produto.get("desconto", "Desconto Especial")
    link = produto.get("link_afiliado", "#")

    print("==================================================")
    print("      ACHADINHOS HUB — GERADOR DE VÍDEO / REELS   ")
    print("==================================================")
    print(produto)

    # Cria um arquivo de roteiro para o produto
    pasta_saida = "E:\\Engaja-Central\\achadinhos_hub\\output\\videos"
    os.makedirs(pasta_saida, exist_ok=True)

    nome_arquivo = f"roteiro_{abs(hash(titulo))}.txt"
    caminho_roteiro = os.path.join(pasta_saida, nome_arquivo)

    roteiro_texto = f"""🔥 ATENÇÃO! Olha esse achadinho imperdível no {marketplace}!
{titulo} por apenas {preco}, com {desconto}!
Corra para garantir o seu antes que acabe o estoque. O link com desconto está na bio ou na descrição!
"""

    with open(caminho_roteiro, "w", encoding="utf-8") as f:
        f.write(roteiro_texto)

    print(f"[Gerador de Vídeo] Roteiro criado com sucesso em: {caminho_roteiro}")
    print(f"[Gerador de Vídeo] Status: Pronto para renderização via FFmpeg / MoneyPrinterTurbo.")
    print("==================================================")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        criar_video_produto(sys.argv[1])
    else:
        print("Uso: python criar_video_produto.py '<json_produto>'")
