# Central Engaja

Painel único das redes: agenda em trilhas (semana) e mês, fila de produção (ideia → publicado), desempenho, receitas e contas.
O agendamento nas redes continua sendo feito pelo Claude (Meta Business Suite, TikTok Studio, YouTube Studio):
coloque a publicação em **Pronto p/ agendar** e clique em **Pedir ao Claude** (copia o pedido para colar no chat).

- Abrir no PC de casa: http://localhost:5600
- De outro computador (Tailscale): http://100.125.214.50:5600
- Ligar manualmente: dois cliques em `iniciar-central.cmd` (liga sozinho ao entrar no Windows pelo atalho na pasta Inicializar).
- Dados: `dados/*.json` (cada alteração guarda cópia em `dados/_historico`, últimas 60 por arquivo).
- Artes: o campo "Arquivo da arte" é o caminho dentro de E:\Engaja-Central (ex.: `producao/Smart Care/2026-11-16/meme-anos90.png`).
- Servidor: `server.py` (só Python padrão, sem instalar nada). Porta: variável CENTRAL_PORTA (padrão 5600).

Substitui: Engaja-Empresas-Backend/Frontend (não funcionavam: caminho D:, erro de código, publicação no Instagram errada, dependia da OpenAI paga) e o Painel das Redes do claude.ai.
