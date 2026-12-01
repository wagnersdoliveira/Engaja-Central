import sys
import os

# Adiciona o diretório atual ao path para importação
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from modules.reader import ler_links_entrada
from modules.mercadolivre import converter_link_mercadolivre
from modules.formatter import formatar_mensagem, salvar_em_txt

def processar_links_brutos():
    print("========================================")
    print("    ACHADINHOS HUB — PROCESSADOR        ")
    print("========================================")
    
    # 1. Lê os links do arquivo de entrada
    caminho_entrada = "achadinhos_hub/output/entrada_links.txt"
    links = ler_links_entrada(caminho_entrada)
    
    if not links:
        print(f"[Aviso] Nenhum link encontrado em '{caminho_entrada}'. Por favor, adicione links e rode novamente.")
        return
        
    print(f"[Processador] {len(links)} links encontrados para processamento.\n")
    
    produtos_processados = []
    
    # 2. Identifica o marketplace e converte o link
    for link in links:
        marketplace = "Desconhecido"
        link_final = link
        
        if "mercadolivre.com" in link or "mercadolivre.br" in link:
            marketplace = "Mercado Livre"
            link_final = converter_link_mercadolivre(link)
        elif "shopee.com" in link:
            marketplace = "Shopee"
            # Aqui aplicamos sua tag de afiliado da Shopee se necessário
            link_final = f"{link}&aff_tracked=true" if "?" in link else f"{link}?aff_tracked=true"
        elif "tiktok.com" in link:
            marketplace = "TikTok Shop"
        else:
            marketplace = "Achados Web"
            
        produto = {
            "titulo": f"Produto em Destaque ({marketplace})",
            "preco": "Confira no link",
            "link_original": link,
            "link_afiliado": link_final,
            "marketplace": marketplace
        }
        produtos_processados.append(produto)
        
    # 3. Formata as mensagens
    mensagens_formatadas = []
    for prod in produtos_processados:
        msg = formatar_mensagem(prod)
        mensagens_formatadas.append(msg)
        print(msg)
        
    # 4. Salva no arquivo de saída
    salvar_em_txt(mensagens_formatadas)
    
    print("========================================")
    print(" PROCESSAMENTO CONCLUÍDO COM SUCESSO!   ")
    print("========================================")

if __name__ == "__main__":
    processar_links_brutos()
