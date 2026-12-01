# Mapa da Engaja Central — marcas, sistema e VS Code

> Versão de 28/11/2026. Resumo para consulta rápida (do Wagner e das IAs).
> Regras completas: `CLAUDE.md` (VS Code) e `AGENTS.md` (bot do Telegram). Logos: `marcas/LOGOS.md`. Identidade de cada marca: `marcas/<Marca>/guia.md`.

---

## 1. O que é a Engaja Central

A pasta `E:\Engaja-Central` (PC de casa) é o **centro de operação de todas as marcas**. Ali ficam a identidade de cada marca, os geradores de cards e vídeos, a produção que espera aprovação e a memória dos assistentes.

| Pasta | Para que serve |
|---|---|
| `marcas/` | guia, logo, calendário e histórico de cada marca (só leitura para as IAs) |
| `producao/` | tudo o que é criado, aguardando aprovação do Wagner (`producao/<marca>/AAAA-MM-DD/`) |
| `producao/videos/roteiros/` | roteiros dos vídeos (`.json`) |
| `_ferramentas/` | geradores: cards, vídeos, voz clonada, Brave de automação, entregador de cards |
| `ENGAJA-EMPRESAS/` | venda de cards, prospecção e pastas dos clientes (ex.: `clientes/daya-cornieri/`) |
| `_docs/` | guias e procedimentos |
| `_backups/` / `_arquivado/` | cópias de segurança (nada é apagado, é movido para cá) |
| `memory/` | anotações diárias do bot do Telegram |
| `.agents/skills/` → `.claude/skills/` | habilidades das IAs (o Cowork grava na primeira; o VS Code lê a segunda) |

**Regras que valem para tudo:**
- Nada é publicado sem a aprovação do Wagner.
- Marcas não se misturam: a PMG nunca aparece em Engaja, Smart Care, Fashion ou nos perfis pessoais, e vice-versa.
- Nada de número, cliente, preço ou resultado inventado.
- Voz clonada só a do Wagner. Conteúdo com voz sintética ou clonada é marcado como IA.
- Sem prova no disco, não está feito.

---

## 2. Quem faz o quê (os 3 assistentes)

| Assistente | Onde | Melhor para |
|---|---|---|
| **Claude no Cowork** (app) | celular ou computador, com acesso ao PC e ao navegador | planejar, analisar, configurar perfis, agendar no Business Suite e no YouTube, criar e corrigir ferramentas |
| **Claude no VS Code** | PC de casa, pasta Engaja-Central aberta | produzir em volume: cards, vídeos, roteiros, código, sites |
| **Bot do Telegram** (OpenClaw) | Telegram, 24 h | pedidos rápidos de onde estiver: mandar card, anotar ideia, ver agenda, revisão da noite |

---

## 3. As marcas

### 3.1 Carreira — PMG (prioridade profissional)
| Marca | Papel | Regras |
|---|---|---|
| **PMG Group** | institucional: empresas, cultura, pessoas, visão | não virar vitrine de produto |
| **PMG Flexo** | comercial: flexografia, clichês, precisão, atendimento | nunca "mais barato"; nada técnico sem fundamento |
| **PMG Narrow** | comercial: rótulos e impressão estreita | qualidade, confiabilidade, experiência do cliente |
| **Tizza Tecnologia** | tecnologia e soluções | posicionamento próprio |
| **VP Filmes** | mercado próprio | não misturar com as outras |
Pasta: `marcas/PMG Group - Marketing (Claude)/`. A PMG nunca é citada nas outras marcas nem usada como portfólio.

### 3.2 Engaja Empresas — agência (@engajaempresas)
- **O que é:** agência de marketing para pequenos negócios. Hoje vende **cards profissionais para o Instagram**: 1 card R$ 39 · 5 por R$ 149 · 10 por R$ 249 · Perfil 2027 R$ 197 · mensal (12 cards + 4 stories) R$ 397. Atendimento 100% online.
- **Contato:** WhatsApp (19) 98182-1478.
- **Identidade:** navy `#11152A` + violeta `#8B5CF6`/`#A78BFA`, fonte Inter, logo Engaja.
- **Conteúdo:** diagnóstico de negócio, não dica genérica. Semana: segunda = Dor, quarta = Solução, sexta = Decisão.
- **Vídeos:** gerador `guia-tecnico`, estilo **"diagnostico"** (celular com perfil, antes × depois, aspas). Nunca desenho animado.
- **Clientes atendidos pela Engaja:**
  - **Fashion Store Campinas** (@fashion_store_campinas): loja local (Boticário + moda íntima). WhatsApp (19) 97129-8930. Preço só do ciclo vigente.
  - **Daya Cornieri** (@dayacornieri): manicure e pedicure. Tudo escrito como mensagem do Wagner para ela. Bio sem gel nem alongamento. Paleta vinho/rosa/nude. Posts ter e sex 19h. Página no portfólio Engaja do Business Suite. Arquivos em `ENGAJA-EMPRESAS/clientes/daya-cornieri/`.

### 3.3 Smart Care Campinas (@smartcare.campinas)
- **O que é:** suporte técnico de computadores, notebooks e Mac (Windows, macOS e Linux), remoto e presencial em Campinas e região. **Não conserta celular.**
- **Oferta:** diagnóstico R$ 49 (abatido) · conserto rápido R$ 89 · otimização R$ 149 · formatação R$ 279 · plano mensal R$ 99.
- **Renda extra:** afiliado Mercado Livre e Amazon (links nos vídeos e na vitrine).
- **Canais:** Instagram, Facebook, YouTube @SmartCareCampinas, Perfil da Empresa no Google (falta verificar).
- **Identidade:** azul-marinho `#0D1A2C` + turquesa `#18D0E0`, logo branco no escuro.
- **Vídeos:** gerador `guia-tecnico`, estilo **"guia"** (circuito, chips, PASSO 1/2/3) ou **"claro"** (estilo "4 pegadinhas"). Nunca desenho animado.

### 3.4 Pessoal e música
| Marca | Onde | O que é |
|---|---|---|
| **Wagner Oliveira** (@wagneroliveiramusic) | Instagram, TikTok, YouTube | música, dicas de teclado; leva para a apostila **"Teclado do Zero ao Louvor"** na Kiwify; posts "Notas" (estilo tweet) |
| **Marca pessoal IA** | LinkedIn | IA aplicada ao marketing (separada das outras) |
| **Vivo para Louvar** (@vivoparalouvar) | YouTube | canções gospel próprias, com letra |

### 3.5 Ministério e canais de conteúdo
| Marca | Onde | O que é | Gerador |
|---|---|---|---|
| **O Poder da Graça** (@opoderda_graca · YouTube @opoderdagracaemcristojesus) | IG, YouTube | vídeos bíblicos; versículo sempre conferido na fonte | desenho ou MoneyPrinterTurbo |
| **Historinhas da Arca** (@historinhasdaarcakids) | YouTube | histórias bíblicas infantis em desenho; marcar "feito para crianças" | desenho animado |
| **Explicado em Desenho** (@explicadoemdesenho) | TikTok | curiosidades explicadas em desenho | desenho animado |
| **Detalhe Escondido** (@detalheescondidobr) | YouTube | detalhes do GTA 6; imagens só próprias ou trechos curtos de trailer oficial | (a definir) |
| **Na Mira de Campinas** | YouTube | notícias locais, sempre com fonte e data | parado |
| **TST-Modão** | YouTube | — | sem postagens recentes |

---

## 4. Qual gerador de vídeo usar

| Marca | Gerador | Como |
|---|---|---|
| Smart Care | `guia-tecnico` estilo "guia" ou "claro" | `_ferramentas\guia-tecnico\gerar.cmd <roteiro.json> --previa` → vídeo final com `gerar-fundo.ps1 -Roteiro <json>` |
| Engaja Empresas | `guia-tecnico` estilo "diagnostico" | igual ao de cima, com `"marca": "engaja"` |
| Explicado em Desenho, Historinhas, curiosidades | desenho animado (`video-desenho`) | `video novo` → `video previa` → `video gerar` |
| Graça, Fashion, Wagner Oliveira | desenho animado ou MoneyPrinterTurbo | conforme o pedido |
| Pôr a voz do Wagner num vídeo pronto | `voz-wagner` | `voz_wagner.py <video> --transcrever` → revisar → `--dublar` |

Padrão dos vídeos da Smart Care e do Engaja: explicativos, 1min30 a 3 min, 7 a 12 cenas, resumo no fim. Chamada para WhatsApp só em 1 de cada 3 vídeos. Só entregar com **"APROVADO NO CHECK"** no relatório.

---

## 5. O VS Code

O Claude do VS Code trabalha dentro da pasta Engaja-Central e segue o `CLAUDE.md` (regras + catálogo de ferramentas). As **skills** em `.claude\skills\` ensinam cada tarefa.

**Principais skills:**
| Skill | Faz |
|---|---|
| `guia-tecnico` | vídeos da Smart Care e do Engaja (formato validado) |
| `video-desenho` | vídeos em desenho animado (só para as marcas de curiosidade/infantil) |
| `voz-wagner` | coloca a voz clonada do Wagner em vídeo pronto |
| `notas-wagner` | posts "Notas" do Wagner |
| `brave-logado` | controla o Brave de automação com as contas logadas |
| `marca-*` | identidade de cada marca (carregam sozinhas) |
| `ig-*`, `copywriting`, `texto-natural`... | legendas, carrosséis, textos sem cara de IA |

**Como pedir (exemplos):**
- "Faz um vídeo explicativo da Smart Care sobre formatar PC lento."
- "Faz um vídeo do Engaja sobre bio que não vende."
- "Cria 5 cards da Fashion Store com as fotos da pasta X."
- "No Brave, abre o YouTube Studio da Smart Care e me mostra as estatísticas."

**Manutenção:**
- Skill nova ou atualizada → dois cliques em `E:\Engaja-Central\copiar-skills.cmd` e reabrir o chat do Claude.
- Brave de automação → `_ferramentas\brave-debug\Abrir Brave Automacao.cmd` (contas logadas uma vez; nunca digitar senha pela IA).
- Alternar a IA do VS Code entre Claude e OmniRoute → `_ferramentas\alternar-ia\`.

---

## 6. Rotina de postagens

- Google Agenda: lembrete **"📅 Postagens de hoje"** às 07h25 em cada dia com post agendado e **"🎬 Repor fila"** quando a fila de um canal está acabando.
- Agendamento: Meta Business Suite (Instagram + Facebook juntos) e YouTube Studio (cada canal no menu da conta).
- Antes de agendar, conferir o que já está programado para não repetir data.
