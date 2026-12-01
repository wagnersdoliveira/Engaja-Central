# Projeto Piloto: Agente WhatsApp Smart Care Campinas

Este projeto implementa o padrão de arquitetura de **Agentes Autônomos de WhatsApp** (baseado no método da Bravy / Claude Code), adaptado para o nosso ecossistema **Engaja-Central**.

## 📁 Estrutura de Pastas

```text
_projetos/agente-whatsapp-smartcare/
├── README.md                           # Visão geral e guia de execução
├── agents/
│   └── smartcare.md                    # Definição do Agente: Persona (Sofia), regras de ouro, catálogo
├── skills/
│   └── whatsapp-atendimento/
│       └── SKILL.md                    # Manual operacional: intenção, triagem, qualificação e CTA
└── scripts/
    └── simulador_chat.py               # Script de teste interativo para validar o atendimento
```

---

## 🚀 Como Testar Localmente

Abra o terminal na pasta do projeto e rode:

```bash
python E:\Engaja-Central\_projetos\agente-whatsapp-smartcare\scripts\simulador_chat.py
```

### Casos de Teste Sugeridos:
1. **Lentidão / Travamento:** `"Oi, meu computador tá travando muito e lento, o que pode ser?"`
2. **Preço / Orçamento:** `"Quanto custa pra colocar um SSD?"`
3. **Endereço / Local:** `"Onde fica a loja de vocês em Campinas?"`
4. **Falar com Humano:** `"Preciso falar direto com o técnico"`

---

## 💼 Como Vender esse Modelo para Clientes (Engaja Empresas)
1. **Público-alvo:** Clínicas, contabilidades, advogados, assistências técnicas e comércios locais.
2. **Setup:** R$ 1.500 a R$ 2.500 (personalização do `agent.md`, regras da `SKILL.md` e conexão via QR Code).
3. **Recorrência mensal:** R$ 350 a R$ 600/mês para monitoramento, suporte e servidor.
