import json
import os
from datetime import datetime

DATABASE_FILE = "database/afiliados.json"

def init_db():
    os.makedirs("database", exist_ok=True)
    if not os.path.exists(DATABASE_FILE):
        data = {
            "afiliados": [],
            "cliques": [],
            "conversoes": []
        }
        with open(DATABASE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

def carregar_dados():
    init_db()
    with open(DATABASE_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def salvar_dados(data):
    with open(DATABASE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def cadastrar_afiliado(nome, codigo, contato):
    db = carregar_dados()
    for af in db["afiliados"]:
        if af["codigo"].lower() == codigo.lower():
            print(f"Erro: O codigo de afiliado '{codigo}' ja existe.")
            return False

    novo = {
        "id": len(db["afiliados"]) + 1,
        "nome": nome,
        "codigo": codigo.upper(),
        "contato": contato,
        "criado_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    db["afiliados"].append(novo)
    salvar_dados(db)
    print(f"Afiliado '{nome}' cadastrado com sucesso com o codigo '{codigo.upper()}'!")
    return True

def registrar_clique(codigo):
    db = carregar_dados()
    afiliado_encontrado = next((af for af in db["afiliados"] if af["codigo"].upper() == codigo.upper()), None)

    if not afiliado_encontrado:
        print(f"Aviso: Codigo de afiliado '{codigo}' nao encontrado.")
        return False

    novo_clique = {
        "codigo": codigo.upper(),
        "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    db["cliques"].append(novo_clique)
    salvar_dados(db)
    print(f"Clique registrado para o afiliado: {codigo.upper()}")
    return True

def registrar_conversao(codigo, valor):
    db = carregar_dados()
    afiliado_encontrado = next((af for af in db["afiliados"] if af["codigo"].upper() == codigo.upper()), None)

    if not afiliado_encontrado:
        print(f"Erro: Codigo de afiliado '{codigo}' nao encontrado.")
        return False

    val_float = float(valor)
    nova_conversao = {
        "codigo": codigo.upper(),
        "valor": val_float,
        "data": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    db["conversoes"].append(nova_conversao)
    salvar_dados(db)
    print(f"Conversao de R$ {val_float:.2f} registrada para o afiliado: {codigo.upper()}!")
    return True

def relatorio():
    db = carregar_dados()
    print("\n" + "="*50)
    print(" RELATORIO DO SISTEMA DE AFILIADOS — ENGAJA")
    print("="*50)

    if not db["afiliados"]:
        print("Nenhum afiliado cadastrado ainda.")
        return

    for af in db["afiliados"]:
        cod = af["codigo"]
        cliques = sum(1 for c in db["cliques"] if c["codigo"] == cod)
        conversoes = [conv for conv in db["conversoes"] if conv["codigo"] == cod]
        total_vendas = len(conversoes)
        faturamento_total = sum(conv["valor"] for conv in conversoes)

        print(f"\nAfiliado: {af['nome']} (Codigo: {cod})")
        print(f"   Contatos: {af['contato']}")
        print(f"   Cliques rastreados: {cliques}")
        print(f"   Vendas realizadas: {total_vendas}")
        print(f"   Faturamento gerado: R$ {faturamento_total:.2f}")
    print("\n" + "="*50)

if __name__ == "__main__":
    import sys
    init_db()
    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
        if cmd == "cadastrar" and len(sys.argv) == 5:
            cadastrar_afiliado(sys.argv[2], sys.argv[3], sys.argv[4])
        elif cmd == "clique" and len(sys.argv) == 3:
            registrar_clique(sys.argv[2])
        elif cmd == "venda" and len(sys.argv) == 4:
            registrar_conversao(sys.argv[2], sys.argv[3])
        elif cmd == "relatorio":
            relatorio()
        else:
            print("Uso incorreto. Comandos disponiveis:")
            print("  python scripts/afiliados.py cadastrar <nome> <codigo> <contato>")
            print("  python scripts/afiliados.py clique <codigo>")
            print("  python scripts/afiliados.py venda <codigo> <valor>")
            print("  python scripts/afiliados.py relatorio")
    else:
        relatorio()
