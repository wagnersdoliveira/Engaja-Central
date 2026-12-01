import os
import pyperclip

def copiar_legenda_clipboard():
    caminho_legenda = "producao/Smart Care/2026-11-08/roteiro_legenda_teste_imediato.md"
    if os.path.exists(caminho_legenda):
        with open(caminho_legenda, "r", encoding="utf-8") as f:
            linhas = f.readlines()
        try:
            idx = [i for i, l in enumerate(linhas) if "## Legenda para o Instagram:" in l][0]
            legenda = "".join(linhas[idx+1:]).strip()
        except Exception:
            legenda = "Seu notebook só funciona na tomada? Na Smart Care resolvemos isso! WhatsApp: (19) 98182-1478"
    else:
        legenda = "Assistência especializada em notebooks e Mac em Campinas. WhatsApp: (19) 98182-1478"

    try:
        pyperclip.copy(legenda)
        print("SUCESSO: A legenda do post de teste foi copiada para a sua área de transferência (Ctrl+V)!")
    except Exception as e:
        print(f"Erro ao copiar para o clipboard: {e}")
        print("\nAqui está o texto para copiar manualmente:\n")
        print(legenda)

if __name__ == "__main__":
    copiar_legenda_clipboard()
