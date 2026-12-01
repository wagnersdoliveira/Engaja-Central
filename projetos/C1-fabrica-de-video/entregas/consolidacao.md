---
name: fabrica-de-video-consolidacao
description: Relatório de consolidação do Projeto C1 - Fábrica de Vídeo
---

# Entrega: Projeto C1 — Fábrica de Vídeo

- **Data:** 2026-11-16
- **Status:** **CONSOLIDADO**

## Matriz de Ferramentas de Vídeo (Engaja-Central):
1. **Reels e Vídeos Curtos Verticais (Narrados / Legendados):**
   - **Ferramenta Principal:** `_ferramentas/gerar-video.ps1` integrado ao **MoneyPrinterTurbo** (porta 8501 OK).
   - **Alternativa Animação 2D (Estilo Curiosidades):** Skill `video-desenho` (`_ferramentas/desenho-animado/`).
2. **Narração com a Voz do Wagner:**
   - **Ferramenta:** `_ferramentas/chatterbox/narrar.py` (gera áudio `.wav` e legendas `.srt`).
3. **Vídeos de Marca com Animação / UI Motion:**
   - **Repositório:** `_repos/hyperframes` (Porta 3006; iniciar sob demanda).
4. **Análise de Vídeos e Referências:**
   - Ferramenta `/watch` (watch-video) para análise de Reels e referências externas.

## Decisões Operacionais:
- *scroll-world* e geração 3D avançada ficam reservados para projetos de alto orçamento (como PMG) devido ao custo de processamento.
- O pipeline padrão para o Instagram das marcas utiliza MoneyPrinterTurbo + Chatterbox + Engaja Cards.

## Registro:
- Salvo em `projetos/C1-fabrica-de-video/entregas/consolidacao.md`.
