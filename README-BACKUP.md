# README-BACKUP.md — Backup do Projeto Engaja-Central

Backup completo gerado em 13/11/2026.

## 1. Lista de Pastas e sua Função
- `.agents/`: Configurações e definições de agentes.
- `.claude/`: Configurações e memórias do Claude Code / SDK.
- `.continue/`: Configurações da extensão Continue.
- `.engaja/`: Arquivos temporários e de controle do ecossistema Engaja.
- `.vscode/`: Configurações do ambiente VS Code.
- `_arquivado/`: Arquivos e pastas arquivadas/antigas.
- `_backups/`: Backups incrementais anteriores.
- `_browser_profile/`: Perfil de navegador para automações.
- `_config/`: Configurações globais do sistema.
- `_docs/`: Documentação e procedimentos operacionais.
- `_ferramentas/`: Scripts utilitários e ferramentas (engaja-cards, buscar-foto, gerar-imagem, etc.).
- `_instalar/`: Instaladores e dependências locais.
- `_repos/`: Repositórios externos clonados (MoneyPrinterTurbo, Fooocus, Whisper, etc.).
- `_testes/`: Scripts e arquivos de teste.
- `achadinhos_hub/`: Hub de achadinhos e produtos.
- `bot-telegram/`: Bot do Telegram para automações.
- `database/`: Bancos de dados locais (SQLite, etc.).
- `engaja-empresas/` / `Engaja-Empresas-Backend/` / `Engaja-Empresas-Frontend/`: Módulos do Engaja Empresas.
- `Engaja-Extension/`: Extensão do VS Code para Engaja Cards.
- `OmniRoute/` / `OmniRoute-Kit/`: Roteador e integração de modelos de IA.
- `Sistemas-Dev5/`: Sistemas de desenvolvimento da Dev5.
- `ferramentas/` & `ferramentas-inovadoras/`: Utilitários gerais.
- `marcas/`: Identidades visuais, logos, calendários e histórico de cada marca (Engaja, Smart Care, Grassa, etc.).
- `memory/`: Memória persistente do agente.
- `pmg-flexo-site/`: Site da PMG Flexo.
- `producao/`: Arquivos gerados e prontos para publicação (cards, vídeos, imagens).
- `prontos/`: Conteúdos finalizados.
- `saida-midia/`: Saídas geradas por scripts de vídeo/áudio.
- `scheduler/`: Agendadores de tarefas.
- `scripts/`: Scripts de automação geral.
- `ui/`: Interfaces de usuário e painéis.

## 2. Dependências Necessárias
- **Node.js** (v18+ recomendado) com npm.
- **Python** (3.10+) com pip, virtualenv (`.venv`).
- **FFmpeg** e **FFprobe** instalados e no PATH do sistema.
- **Git** para controle de versão.

## 3. Variáveis de Ambiente (.env) Esperadas
O projeto utiliza arquivos `.env` em pastas específicas (como nos backends e ferramentas) contendo chaves de API, credenciais de banco de dados e tokens de acesso. *Nunca compartilhe arquivos `.env` públicos.*

## 4. Comandos para Rodar o Projeto
- Para instalar dependências Node: `npm install` (na raiz e nos subprojetos necessários).
- Para instalar dependências Python: `pip install -r requirements.txt` e uso de `.venv`.
- Para iniciar ferramentas específica, consulte os guias em `_docs/` e `_ferramentas/`.

## 5. Credenciais / APIs que Precisam ser Configuradas
- Chaves de API para geração de imagem (Cloudflare / Flux / Pexels / Pixabay).
- Credenciais da Google Calendar / Tasks (`client_secret.json`).
- Tokens de acesso para bots e automações (Telegram, Instagram, etc.).
