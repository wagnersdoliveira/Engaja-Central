# Banco de Dados Local (Legado / Protótipos)

Esta pasta contém persistências em JSON dos protótipos anteriores (Engaja Hub e OmniHub).

## Situação Atual (Novembro/2026)
- **Painel oficial em produção:** Central Engaja (`central/server.py`), com dados em `central/dados/*.json` (`publicacoes.json`, `contas.json`, `metricas.json`, `receitas.json`) e histórico automático em `central/dados/_historico/`.
- **`afiliados.json`:** Estrutura legada de afiliados; substituído pelos dados consolidados na Central Engaja.
- **`tiktok.json`:** Configuração legada de contas TikTok; contas ativas estão agora em `central/dados/contas.json`.
- **`omnihub_automation.json`:** Fila do protótipo Hermes Engine (automação prévia).
- **`db.js`:** Helper do `server.js` legado (que ouvia na porta 3000 e foi redirecionado para 3090).

Estes arquivos são mantidos aqui para referência histórica, sem consumo ativo pelo ecossistema principal.
