def formatar_mensagem(produto):
    """
    Módulo de Formatação: Transforma os dados brutos em uma mensagem pronta
    para envio no Telegram, WhatsApp ou salvamento em .txt.
    """
    marketplace = produto.get("marketplace", "Oferta Imperdivel")
    titulo = produto.get("titulo", "Produto em Destaque")
    preco = produto.get("preco", "Confira no link")
    link = produto.get("link_afiliado", produto.get("link_original", "#"))
    
    # Removendo emojis complexos para evitar erro de encoding no Windows (cp1252)
    mensagem = f"""[ACHADINHO IMPERDIVEL] ({marketplace})

Produto: {titulo}

Preco: {preco}

Garanta o seu com desconto aqui:
{link}

#achadinhos #promocao #ofertas
--------------------------------------------------
"""
    return mensagem

def salvar_em_txt(mensagens, caminho_arquivo="achadinhos_hub/output/ofertas_formatadas.txt"):
    with open(caminho_arquivo, "w", encoding="utf-8") as f:
        for msg in mensagens:
            f.write(msg + "\n")
    print(f"[Formatador] Mensagens salvas com sucesso em: {caminho_arquivo}")
