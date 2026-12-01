def converter_link_mercadolivre(link_produto):
    """
    Módulo Mercado Livre: O programa de afiliados do Mercado Livre (Afilados ML)
    exige a conversão de links normais para links rastreáveis de afiliado.
    Esta função aplica o padrão de tracking ou constrói a URL de afiliado.
    """
    print(f"[Mercado Livre] Convertendo link: {link_produto}")
    
    # Exemplo de estrutura de link de afiliado do Mercado Livre (Parceiros)
    # tag de afiliado de exemplo: ?matt_tool=12345678
    tag_afiliado = "?matt_tool=engajacentral"
    
    if "?" in link_produto:
        link_afiliado = f"{link_produto}&{tag_afiliado}"
    else:
        link_afiliado = f"{link_produto}{tag_afiliado}"
        
    return link_afiliado

def extrair_ofertas_mercadolivre():
    print("[Mercado Livre] Buscando ofertas da vitrine...")
    produto = {
        "titulo": "Notebook Gamer Acer Nitro 5 Intel Core i5",
        "preco": "R$ 4.299,00",
        "link_original": "https://www.mercadolivre.com.br/exemplo-notebook",
        "marketplace": "Mercado Livre"
    }
    produto["link_afiliado"] = converter_link_mercadolivre(produto["link_original"])
    return [produto]
