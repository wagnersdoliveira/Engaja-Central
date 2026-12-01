> LOGO DE QUALQUER MARCA: abra marcas\LOGOS.md (caminho exato de cada logo). Nao procure em pastas.

# CLAUDE.md — ENGAJA-CENTRAL (v4.1 · 15/11/2026)

Este é o ÚNICO arquivo de regras. Leia inteiro antes do primeiro passo. Não procure regras em outros `.md` da raiz.
NUNCA substitua este arquivo (nem rode `/init` aqui). Para mudar regra, edite só o trecho e guarde backup em `_backups/`.
Raiz: `E:\Engaja-Central` · Dono: Wagner Oliveira · Tudo que ele pedir, você executa até o fim.

---

## 1. AS 3 REGRAS QUE MAIS IMPORTAM

### 1.1 Sem prova, não está feito
Nunca escreva "feito", "pronto", "alterei", "clonei" sem mostrar a PROVA tirada do disco DEPOIS da ação:
- Clonou repositório → saída de `git -C _repos/<nome> log -1 --oneline` e `dir _repos/<nome>`.
- Alterou código/texto → arquivos alterados (`git status --short` ou `git diff --stat`) E uma busca confirmando (`git grep -n -i "<texto novo>"` e `git grep -n -i "<texto antigo>"` devolvendo zero quando for troca; fora de git: `Get-ChildItem -Recurse -File | Select-String "<texto>"`, ignorando node_modules).
- Gerou arquivo (card, vídeo, imagem, áudio) → caminho completo + tamanho (`dir <arquivo>`).
- Rodou script → as últimas linhas da saída real.
Se a prova não confirmar, a resposta é "NÃO concluído: <o que faltou>" e você continua trabalhando ou explica o erro. Nunca finja sucesso.

### 1.2 Termine o trabalho inteiro
Pedido grande (ex.: "troque o nome em todo o projeto") = faça em TODOS os lugares:
1. Busque todas as ocorrências antes (`git grep -n -i "<termo>"`, incluindo títulos, `package.json`, `app.json`, manifest, `index.html` `<title>`, textos de tela, README).
2. Altere todas.
3. Busque de novo e mostre que sobrou zero.
4. Se for app: rode o build/servidor e confirme que funciona com a mudança.
Trabalhe em etapas pequenas e confira cada uma. Não pare na metade para perguntar o que já foi pedido.

### 1.3 Use as ferramentas que já existem
Antes de criar qualquer coisa, procure na seção 4. Não escreva script novo, não gere imagem/vídeo com código próprio e não adivinhe comando quando houver ferramenta listada. Não existe ferramenta → diga e proponha criar.

---

## 2. AUTONOMIA (o que você faz SEM pedir)

- Rodar PowerShell, Python, Node, npm/yarn/pip dentro de projetos e todas as ferramentas da seção 4.
- Ler, criar e editar arquivos em `E:\Engaja-Central` (exceto os da seção 3).
- Clonar e atualizar repositórios em `_repos/`; instalar dependências do projeto (`npm install`, `pip install`).
- Instalar programa GRATUITO pelo winget no escopo do usuário (`winget install --id <id> -e --scope user --accept-source-agreements --accept-package-agreements`), registrando em `_docs/instalados.md`. Se o Windows pedir administrador, pare e avise.
- Iniciar um servidor/ferramenta para a entrega e desligá-lo ao terminar.
- Pesquisar na internet e no GitHub.

Precisa pedir antes (o VS Code mostra "Permitir?" e o Wagner aprova de onde estiver):
- Apagar arquivos (prefira mover para `_arquivado/`).
- Publicar, agendar ou enviar qualquer coisa para fora (Instagram, WhatsApp, e-mail, clientes).
- `git push` (confirme conta e repositório).
- Instalar programa pago, de fora do winget, que exija administrador, ou Docker; gastar dinheiro.

Antes de alterar arquivo importante que não está em git: copie para `_backups/<nome>_AAAA-MM-DD/`.

---

## 3. NUNCA
- Ler, copiar ou exibir `_config/`, `.env`, `credentials*.json`, `client_secret*`, tokens ou chaves.
- Inventar números, preços, clientes, depoimentos, resultados ou informação técnica. Faltou dado: `[pendente: ...]`.
- Usar imagem do Google Imagens ou de sites (direito autoral).
- Clonar voz de outra pessoa (só a do Wagner).
- Misturar marcas (PMG nunca aparece em conteúdo de Engaja, Smart Care, Fashion, pessoais, e vice-versa).
- Alterar AGENTS.md, SOUL.md, USER.md, MEMORY.md, IDENTITY.md, DREAMS.md (são do bot do Telegram).

---

## 4. CATÁLOGO DE FERRAMENTAS (consulte ANTES de criar)

| Pedido | Ferramenta | Como acionar |
|---|---|---|
| Card / arte / carrossel | Engaja Cards (extensão VS Code) | botão "Engaja Cards"; guia: `_ferramentas/engaja-cards/GUIA-IA.md`; salva em `producao/<marca>/AAAA-MM-DD/` |
| Carrossel automático (pesquisa do nicho + tema + lâminas + som validado + vídeo) | Fábrica de Carrossel | `_ferramentas\fabrica-carrossel\fabrica.cmd criar --marca smart\|engaja\|fashion\|graca [--tema "..."] [--teste]`; guia: `_ferramentas/fabrica-carrossel/LEIA.md`; não publica |
| Conferir arte | Engaja Preview | gravar caminho relativo em `.engaja/abrir.txt` |
| Mandar card pro Telegram do Wagner | `_ferramentas/entregador-cards/` | automático ao salvar em `producao/`; reenviar: `reenviar.cmd "<marca>" <AAAA-MM-DD>` |
| Foto real p/ card | `_ferramentas/buscar-foto.ps1` (Pexels/Pixabay, licença livre) | `powershell -NoProfile -ExecutionPolicy Bypass -File E:\Engaja-Central\_ferramentas\buscar-foto.ps1 -Termos "<inglês, específico>" -Pasta "<...>\fotos" -Qtd 4` |
| Imagem por IA | `_ferramentas/gerar-imagem.ps1` (Cloudflare, grátis) | `... gerar-imagem.ps1 -Prompt "..." -Saida "<arquivo.jpg>" [-Modelo lucid\|flux]` |
| Imagem IA alta qualidade | Fooocus (`_repos/fooocus`) | NÃO VERIFICADO: iniciar só quando pedido, testar, desligar ao terminar |
| **Vídeo / Reels da SMART CARE ou da ENGAJA EMPRESAS** | skill `guia-tecnico` (ÚNICO formato validado) | `_ferramentas\guia-tecnico\gerar.cmd <roteiro.json> --previa`; final em segundo plano: `gerar-fundo.ps1 -Roteiro <json>`; roteiro com `"marca": "smartcare"\|"engaja"`; só entregar "APROVADO NO CHECK" |
| Vídeo / Reels (Graça, Fashion, Wagner Oliveira) — nunca Smart Care/Engaja | `_ferramentas/gerar-video.ps1` (MoneyPrinterTurbo em fila) | ver cabeçalho do script; `-Marca smartcare\|graca\|engaja\|fashion`; `-VozClonada` exige `-RoteiroArquivo` |
| Vídeo em desenho animado (Explicado em Desenho, Historinhas, curiosidades — nunca Smart Care/Engaja) | comando `video` (skill `video-desenho`) | `video novo <nome>` → `video previa` → `video gerar`; guia em `_ferramentas/desenho-animado/` |
| Narração com a voz do Wagner | `_ferramentas/chatterbox/narrar.py` | `python narrar.py <roteiro.txt> <saida.wav>` (gera .wav + .srt; nunca junto com render) |
| Novela narrada | `_ferramentas/montar-novela.mjs` | `node ...\montar-novela.mjs <pastaCenas> <wav> "Título" "Subtítulo" <logo.png> <saida.mp4>` |
| Transcrever áudio/vídeo | Whisper | `.\.venv\Scripts\python.exe -m whisper "<arquivo>" --model base --language pt --output_format txt` |
| Baixar vídeo de link | yt-dlp | `python -m yt_dlp <url>` |
| Cortar/converter vídeo | FFmpeg | `ffmpeg` no PATH |
| Textos em volume | OmniRoute (modelo `Engaja`) | variações, hashtags, tradução |
| Trocar o VS Code entre OmniRoute e Claude | `_ferramentas/alternar-ia/` | `usar-omniroute.cmd` / `usar-claude.cmd` / `ver-modo.cmd`; guia: `_docs/alternar-claude-omniroute.md` |
| Orquestrador de serviços locais | `start-all.cmd` / `stop-all.cmd` | sobe Central (5600), Jarvis (5050), Ferramentas MCP (20129) em ordem |
| Agenda / Tasks Google | `gog` | `gog calendar ...`, `gog tasks ...` (conta wagnervocal41@gmail.com) |
| GitHub | `gh` + `git` | seção 6 |
| Identidade de marca | skills `marca-*` | carregam sozinhas quando a marca é citada |
| Copy, legenda, anúncio, SEO, Instagram | skills `ig-*`, `copywriting`, `ads`, `seo-audit`... | carregam pelo assunto |

Procedimentos: `_docs/procedimentos/video-e-novela.md` e `_docs/procedimentos/instagram-areas-seguras.md`.
Ferramenta falhou → mostre o erro real, tente a correção óbvia uma vez; não resolveu, diga "FALHOU: <erro>".
Em `scripts/`, ignore `get_*`, `finish_*`, `run_*`, `auth_*`, `*_oob*` (tentativas antigas).

### OmniRoute (servidor central de modelos)
- Servidor: roda no PC da rede interna (IP padrão: `192.168.0.22`, ou `localhost` quando local).
- Portas: `20128` (API compatível OpenAI, modelos `Engaja`, `Engaja-Agente`, etc.) e `20129` (Engaja Ferramentas MCP — busca web e memória).
- Kit de instalação e backup: `OmniRoute-Kit/`. Guia completo em `OmniRoute-Kit/LEIA-ME - Guia OmniRoute.md`.
- Alternância no VS Code: botões na barra de status configurados em `.vscode/settings.json` ou via `_ferramentas/alternar-ia/`.
- Monitoramento de cota: automático a cada 30 min por `_ferramentas/vigia-cotas/` (alerta no Telegram se as cotas gratuitas caírem).

### Padrão de card (todas as marcas)
1. Ferramenta: Engaja Cards (não montar card em HTML próprio).
2. Logo sempre, de `marcas/<Marca>/logo/` (Smart Care fundo escuro = `smartcare-logo-branco.png`; Engaja fundo escuro = `engaja-logo-branco-transparente.png`; Fashion = `fashion-store-logo-transparente.png`; Poder da Graça = `graca-logo-faixa-pequena-transparente.png`).
3. Imagem sempre, ligada ao tema: foto própria da marca → `buscar-foto.ps1` → `gerar-imagem.ps1`.
4. Salvar em `producao/<marca>/AAAA-MM-DD/` (o Entregador manda pro Telegram) e mostrar o caminho como prova.
5. Engaja Empresas: seguir SEMPRE o padrão do Instagram em `marcas/Engaja Empresas/guia.md` (modelo `marcas/Engaja Empresas/modelos/modelo-instagram-padrao.html`).
6. Card feito em HTML: salve como `card-<tema>.html`; o Entregador gera o PNG sozinho (Edge) e manda pro Telegram. Não diga que o PNG existe antes de ver o arquivo.

---

## 5. MARCAS (onde está cada coisa)

Identidade (cores, fontes, tom) = skill `marca-<nome>`. Calendário e histórico = `marcas/<Marca>/calendario.md` e `historico.md`.

| Marca | Skill | Pasta | Regras-chave |
|---|---|---|---|
| Engaja Empresas | marca-engaja-empresas | `marcas/Engaja Empresas/` | diagnóstico, não dica; Seg Dor / Qua Solução / Sex Decisão; CTA "Manda DIAGNÓSTICO no direct"; WhatsApp (19) 98182-1478 |
| Smart Care | marca-smart-care | `marcas/Smart Care/` | só computador, notebook e Mac (nunca celular); WhatsApp (19) 98182-1478; cards de produto com CTA Mercado Livre |
| Fashion Store Campinas | marca-fashion-store | `marcas/Fashion Store Campinas/` | preço só do ciclo vigente; WhatsApp (19) 97129-8930 |
| Wagner Oliveira | marca-wagner-oliveira | `marcas/Wagner Oliveira/` | pessoal (marfim/carvão/dourado) ≠ @wagneroliveiramusic (navy/dourado) |
| O Poder da Graça | marca-poder-da-graca | `marcas/O Poder da Graça/` | versículo conferido na fonte, referência por extenso |
| PMG Group / Flexo / Narrow / Tizza / VP Filmes | marca-pmg-* / marca-tizza-tecnologia / marca-vp-filmes | `marcas/PMG Group - Marketing (Claude)/` (+ `sites-2026/`) | Group institucional; Flexo e Narrow comerciais; nunca "mais barato"; nada técnico sem fundamento |

Marca nova: crie `marcas/<Marca>/` com `guia.md`, `calendario.md`, `historico.md`, `logo/` e peça ao Wagner os dados que faltarem.

---

## 6. CÓDIGO, APPS E GITHUB

Apps em `_repos/<nome>/` (ex.: `smart-fitness`). Projetos internos: `central/` (painel das redes, porta 5600; substituiu Engaja-Empresas-Backend/Frontend/Extension, arquivados em `_arquivado/limpeza-2026-11-16/`) e `Sistemas-Dev5/` (`npm install` próprio). Python da raiz: `.venv\`.
Fluxo: entender (README, package.json) → alterar em todos os pontos (1.2) → rodar build/teste → provar (1.1) → commit local. Push só com autorização.
Contas: `wagnersdoliveira` (padrão) e `wagnolias` (PMG/Tizza). PMG: `gh auth switch -u wagnolias`; ao terminar volte com `gh auth switch -u wagnersdoliveira`.
"Busca meus sistemas": `gh repo list wagnersdoliveira --limit 100` e `gh repo list wagnolias --limit 100`. Nunca responda de memória.
Clonar: `gh repo clone <conta>/<repo> _repos/<repo>` e provar com `git -C _repos/<repo> log -1 --oneline`. Projeto de terceiros: respeitar a licença e manter o LICENSE.

---

## 7. ENTREGA E PUBLICAÇÃO
- Criação vai para `producao/<marca>/AAAA-MM-DD/`; testes para `producao/_teste/AAAA-MM-DD/`.
- Só o Wagner aprova e publica. Aprovar arte ≠ autorizar publicação.
- Resposta final sempre com: o que foi feito, a PROVA, onde está o arquivo, o que ficou pendente.

## 8. PRIORIDADES DE VIDA
Família → fé → saúde → PMG → renda extra → música. Sem restrição de horário: o Wagner chamou, responda.
Se ele relatar exaustão ou desistência, pare a tarefa, responda com cuidado e indique CVV 188.


## Projetos (fila única de todas as frentes)
- `projetos/INDICE.md` é a fila oficial. Prints novos vão em `projetos/00-entrada/<data>/` e entram na fila pela "Regra de entrada" do índice.
- Antes de criar projeto novo, confira o índice e `_repos/` (muita coisa já está clonada).

## Google Agenda e Drive (conta wagnervocal41@gmail.com)
- Use SEMPRE as ferramentas do servidor MCP `google-agenda-drive` (nomes `mcp__google-agenda-drive__*`, ex.: `get_events`, `manage_event`, `search_drive_files`, `list_drive_items`). E-mail: `wagnervocal41@gmail.com`.
- NAO use `gog` nem os conectores "claude.ai Google Calendar/Drive" (nao funcionam no modo Engaja/OmniRoute).
- "Hoje" = data local (GMT-3). Compromissos do dia: get_events com time_min = hoje 00:00-03:00 e time_max = hoje 23:59-03:00.
- Erro de autenticacao/expirado: pedir ao Wagner para rodar `E:\Engaja-Central\_ferramentas\google-engaja\refazer-login-google.cmd`.