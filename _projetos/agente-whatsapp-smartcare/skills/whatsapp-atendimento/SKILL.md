# SKILL: Atendimento e Qualificação WhatsApp (Smart Care)

name: whatsapp-atendimento-smartcare
description: "Processa mensagens recebidas pelo WhatsApp da Smart Care, identifica intenção do cliente, consulta base de soluções e gera a melhor resposta de qualificação e fechamento."

---

## 1. Gatilho de Ativação
- Ativa a cada nova mensagem recebida de um lead ou cliente via WhatsApp.

---

## 2. Etapas de Processamento (O que fazer)

### Passo 1: Identificar a Intenção
Classifique a mensagem em uma destas categorias:
1. **Dúvida Técnica / Lentidão:** Ex: "Meu PC tá muito lento", "Travando toda hora", "Quero SSD".
2. **Problema Físico / Crítico:** Ex: "Caiu água", "Não liga nada", "Tela quebrada".
3. **Orçamento / Preço:** Ex: "Quanto custa formatar?", "Quanto fica trocar o SSD?".
4. **Localização / Horário:** Ex: "Onde fica a loja?", "Até que horas atendem?".
5. **Reclamação / Urgência Extrema:** Ex: "Cadê meu computador?", "Deu problema de novo".

### Passo 2: Definir Ação e Resposta
- **Se 1 ou 3 (Lentidão / Orçamento):**
  - Explique brevemente o benefício (ex: "O SSD deixa a máquina até 10x mais rápida e você não perde nenhum arquivo").
  - Passe a faixa de valor média ou informe que o diagnóstico é sem compromisso.
  - CTA (Chamada pra Ação): "Você consegue trazer o equipamento hoje para uma avaliação rápida aqui na bancada, ou prefere que a gente veja a opção de motoboy?"
- **Se 2 (Problema Físico):**
  - Oriente o cliente a **desligar da tomada / não ligar** (especialmente se caiu líquido).
  - Priorize a vinda urgente para diagnóstico na bancada.
- **Se 4 (Localização/Horário):**
  - Envie endereço em Campinas, horário de funcionamento e opção de localização no Google Maps.
- **Se 5 (Reclamação / Urgência):**
  - Acione o **Humano (Wagner)** imediatamente e responda com empatia avisando que o técnico responsável já está sendo notificado.

---

## 3. Formato da Resposta
- Máximo 3 a 4 linhas por bloco.
- Sempre termine com uma pergunta direta (CTA) para manter o cliente engajado.
