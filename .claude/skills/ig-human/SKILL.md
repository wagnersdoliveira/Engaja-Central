---
name: ig-human
description: Humaniza um texto com cara de IA (legenda, roteiro, resposta), deixando no tom natural da marca sem mudar os fatos. Use quando o Wagner pedir /ig-human, "tira a cara de IA", "deixa mais natural" ou revisar um texto antes de postar.
---

# /ig-human — Humanizador

Leia antes `.claude/skills/ig-base/SKILL.md` (tom da marca).

## Sinais de texto de IA para remover

- Abertura genérica: "No mundo de hoje", "Você já parou para pensar", "Descubra".
- Tríades decorativas ("rápido, prático e eficiente") e adjetivos vazios ("incrível", "poderoso", "revolucionário").
- Travessão em excesso, frases todas do mesmo tamanho, "Além disso", "Vale ressaltar", "Em suma".
- Emoji no começo de cada linha, listas em tudo, pergunta retórica no fim.
- Promessas vagas ("transforme seu negócio").

## Como reescrever

- Frases de tamanhos diferentes. Algumas bem curtas.
- Palavras do dia a dia de Campinas e do público da marca.
- Um detalhe concreto (o produto, a situação, o bairro, o horário) vale mais que três adjetivos.
- Primeira pessoa quando a marca fala como gente (Wagner, Fashion Store). Neutro em notícia (Na Mira).
- **Não muda fatos, números, preços nem promessas.** Se o original inventou algo, troque por `[COLCHETES]` e avise.

## Entrega

1. Texto reescrito, pronto para colar.
2. Lista curta do que mudou (no máximo 5 itens).
