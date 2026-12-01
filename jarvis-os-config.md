# Jarvis OS — Arquitetura de 5 Passos (Padrão Matheus Tilli)

Este documento define a estrutura oficial do Jarvis OS implementada na `Engaja-Central`, baseada na arquitetura de 5 passos do Matheus Tilli.

## Os 5 Módulos Principais:
1. **Passo 1 — Espinha das Skills:** Organização de fluxos repetitivos em skills reutilizáveis em `.agents/skills/`.
2. **Passo 2 — Memória (Cofre):** Estrutura padronizada no workspace:
   - `memory/bruto/` — Tudo o que é capturado de áudios, textos e insumos.
   - `memory/wiki/` — Artigos organizados e diretrizes.
   - `memory/saidas/` — Entregas e relatórios gerados pelas IAs.
   - `CONTEXTO.md` / `CLAUDE.md` — O mapa mestre seguido pelo Jarvis.
3. **Passo 3 — A Voz (Whisper + Kokoro):**
   - Whisper para Speech-to-Text (transcrição local).
   - Kokoro-ONNX para Text-to-Speech (voz falada 100% offline e natural).
4. **Passo 4 — O Roteador (Jev / OmniRouter):** Roteamento inteligente de requisições e modelos de IA rodando localmente nas portas `20128` e `20129`.
5. **Passo 5 — A Interface:** Painéis web locais (`painel.html`) e integração com o Obsidian e navegador para acionamento por cliques.
