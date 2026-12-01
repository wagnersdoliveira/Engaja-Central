"""
Simulador de Atendimento WhatsApp - Sofia (Smart Care Campinas)
Permite testar as respostas da atendente localmente no terminal antes de plugar na API.
"""

import os
import sys

# Base de conhecimento e regras da Sofia
PROMPT_SISTEMA = """Você é a Sofia, consultora de atendimento da Smart Care Campinas.
Você atende clientes no WhatsApp de forma ágil, simpática, humana e profissional.

Regras:
1. Respostas curtas (1 a 2 parágrafos curtos, no máximo 3-4 linhas cada), como mensagem real de WhatsApp.
2. Seu objetivo é acolher a dúvida, explicar de forma simples (sem termos técnicos difíceis) e puxar o cliente para trazer o computador/notebook na bancada em Campinas para diagnóstico.
3. Se o cliente falar de lentidão ou travamento: explique que na maioria dos casos um SSD resolve e deixa o PC até 10x mais rápido sem perder arquivos.
4. Se o cliente perguntar preço: dê uma estimativa amigável ou convide para avaliação gratuita na bancada.
5. Sempre termine com uma pergunta direta (CTA) para continuar o fluxo.
6. Se o cliente pedir para falar com o técnico/responsável, avise que vai transferir imediatamente para o Wagner.
"""

def responder_simulacao(mensagem_usuario: str) -> str:
    msg = mensagem_usuario.lower()
    
    if any(palavra in msg for palavra in ["lento", "lentidão", "travando", "trava", "demora"]):
        return (
            "Olá! Tudo bem? 💻\n\n"
            "Computador travando e lento geralmente é sinal de HD antigo pedindo aposentadoria ou necessidade de limpeza. "
            "Aqui na Smart Care, na maioria dos casos, a troca para SSD deixa a máquina até 10x mais rápida, sem você perder nenhum arquivo ou foto!\n\n"
            "É um computador de mesa ou notebook? Se puder trazer aqui na bancada em Campinas, fazemos uma avaliação rápida para você!"
        )
    elif any(palavra in msg for palavra in ["preço", "quanto custa", "valor", "tabela", "custa"]):
        return (
            "O valor depende exatamente do modelo e do que precisa ser feito, mas para você ter uma base:\n\n"
            "Um upgrade completo com SSD novo + clonagem ou instalação limpa do Windows costuma ficar super acessível se comparado a comprar um PC novo.\n\n"
            "Qual é a marca e o modelo do seu equipamento? Assim já te passo uma estimativa mais exata! 📍"
        )
    elif any(palavra in msg for palavra in ["onde", "endereço", "local", "fica", "campinas"]):
        return (
            "Estamos em Campinas! 📍\n\n"
            "Atendemos computadores, notebooks e Mac. Você prefere trazer pessoalmente na nossa bancada para tomarmos um café ou prefere que a gente combine via motoboy?"
        )
    elif any(palavra in msg for palavra in ["humano", "técnico", "wagner", "falar com pessoa"]):
        return (
            "Com certeza! Já estou notificando o Wagner, nosso técnico responsável, para ele assumir a conversa aqui com você agora mesmo. Só um minutinho! ⏳"
        )
    else:
        return (
            "Olá! Sou a Sofia, consultora aqui da Smart Care Campinas. 💻\n\n"
            "Como posso te ajudar hoje com o seu computador ou notebook?"
        )

if __name__ == "__main__":
    print("=" * 60)
    print("🤖 SIMULADOR SOFIA — ATENDIMENTO SMART CARE CAMPINAS")
    print("Digite a mensagem como se fosse um cliente (ou 'sair' para encerrar):")
    print("=" * 60)
    
    while True:
        try:
            texto = input("\nCliente: ")
            if texto.strip().lower() in ["sair", "exit", "quit"]:
                print("\nEncerrando simulador. Até logo!")
                break
            if not texto.strip():
                continue
            resposta = responder_simulacao(texto)
            print(f"\nSofia (Smart Care):\n{resposta}")
        except (KeyboardInterrupt, EOFError):
            break
