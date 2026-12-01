# Documentação do Sistema de Agendamento e Publicação Automática (Smart Care & Engaja)

## Visão Geral
O fluxo de publicação do Wagner opera através do ecossistema local e da API do Meta Scheduler (`OmniRoute/meta-scheduler-api`). 

### Papéis e Regras
- **IA (Antigravity):** Gera as peças visuais (`.png`), monta as legendas estratégicas, cadastra no banco/sistema (`scheduler.db` / scripts de automação) e agenda os posts nos horários otimizados.
- **Wagner:** Faz a aprovação final (nada é publicado ou agendado definitivamente sem o crivo do Wagner).

## Como Funciona o Fluxo Técnico
1. **Geração da Arte:** Criada via Python/Pillow nos padrões de feed (`1080x1350px`) salvos em `marcas/<marca>/entregas/`.
2. **Criação da Legenda:** Textos estruturados com Gancho na 1ª linha, Corpo direto e CTA voltada para conversão (WhatsApp no caso da Smart Care).
3. **Agendamento Automático via API Local:**
   - O sistema utiliza scripts de automação na pasta `OmniRoute/meta-scheduler-api/` (ex: `criar_posts_engaja.py`, `postar_agora.py`).
   - Os posts são disparados para a API local (porta 8001) conectada ao Meta Scheduler para postagem no Instagram e cross-post no Facebook.
4. **Horários de Publicação:**
   - **Manhã cedo:** até 07:15 (ideal para donos de negócios e público executivo/doméstico visualizarem no início do dia).
   - **Horário comercial:** Janelas entre 10:00 e 17:00 quando aplicável.

## Comandos Principais
- `python postar_agora.py` — Cria e dispara post imediato com delay de segurança.
- `python criar_posts_engaja.py` — Automatiza a criação do lote semanal na API do scheduler.
