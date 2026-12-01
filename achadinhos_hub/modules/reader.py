import os

def ler_links_entrada(caminho_arquivo="achadinhos_hub/output/entrada_links.txt"):
    """
    Lê o arquivo de texto contendo os links crus colados pelo usuário.
    """
    if not os.path.exists(caminho_arquivo):
        # Cria um arquivo de exemplo se não existir
        os.makedirs(os.path.dirname(caminho_arquivo), exist_ok=True)
        with open(caminho_arquivo, "w", encoding="utf-8") as f:
            f.write("# Cole seus links aqui embaixo (um por linha)\n")
            f.write("https://www.mercadolivre.com.br/exemplo-produto\n")
            f.write("https://shopee.com.br/exemplo-produto\n")
        print(f"[Leitor] Arquivo de entrada criado em: {caminho_arquivo}. Cole seus links nele!")
        return []

    links = []
    with open(caminho_arquivo, "r", encoding="utf-8") as f:
        for linha in f:
            linha = linha.strip()
            # Ignora linhas vazias ou comentários
            if linha and not linha.startswith("#"):
                links.append(linha)
                
    return links
