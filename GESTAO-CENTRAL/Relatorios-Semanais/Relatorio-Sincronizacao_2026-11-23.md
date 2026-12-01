# Relatório de Sincronização Semanal — Engaja Central

**Semana:** 16/11 a 23/11/2026 · **Executado em:** 24/11/2026 · **Por:** Claude (Cowork)
**Regras seguidas:** nada apagado, movido ou sobrescrito; vídeos e músicas não copiados; cópia nova só em caminho que não existia; nenhum arquivo existente foi alterado (por isso nenhum backup em `_backups/` foi necessário nesta rodada).

## Resumo

| Item | Quantidade |
|---|---|
| Arquivos criados ou alterados na semana (conteúdo do Engaja, sem código de terceiros e caches) | 1.393 |
| — documentos, código e dados novos (criados na semana) | 581 |
| — documentos, código e dados atualizados (criados antes, alterados na semana) | 13 |
| — mídia (163 vídeos, 241 áudios, 395 imagens/legendas) — só contada, não copiada | 799 |
| Por empresa | PMG 22 · ENGAJA-EMPRESAS 18 · FASHION-STORE 119 · SMART-CARE 89 · WAGNER-OLIVEIRA 617 · O-PODER-DA-GRACA 84 · NA-MIRA-DE-CAMPINAS 0 · geral/infra 444 |
| Arquivos ignorados na listagem (repositórios de terceiros em `_repos`, caches do `_uv`, `.claude`, `node_modules` etc.) | 129.764 |
| Copiados do Google Drive para o Engaja Central | 11 (8 PDFs/PNGs + 3 Google Docs salvos como .md) |
| Memórias do Claude exportadas | 1 arquivo consolidado (37 arquivos de memória) |
| Conflitos / duas versões | 3 |
| Decisões pendentes suas | 6 |

## 1. Copiado do Google Drive para o Engaja Central

Todos os arquivos binários foram copiados do Google Drive para desktop (`G:\Meu Drive`) e conferidos por hash (MD5 idêntico ao original). Os Google Docs não existem como arquivo no PC (no Drive aparecem só atalhos `.gdoc`), então o conteúdo foi lido pelo conector do Drive e salvo como `.md`. Os originais continuam no Drive.

| Destino | Arquivo | Origem no Drive | Tamanho |
|---|---|---|---|
| `ENGAJA-EMPRESAS\prospeccoes\Lisa Tafarel - Ateliê\` | Lisa Tafarel - proposta visual.pdf | pasta "Lisa Tafarel - Ateliê" | 594 KB |
| `ENGAJA-EMPRESAS\prospeccoes\Lisa Tafarel - Ateliê\` | Lisa Tafarel - ficha de prospecção.md | Google Doc "Lisa Tafarel — ficha de prospecção" (18/11) | texto |
| `ENGAJA-EMPRESAS\prospeccoes\Pontual Veículos - Adelcio\` | Pontual Veículos - ficha de prospecção.md | Google Doc "Pontual Veículos — ficha de prospecção" (18/11) | texto |
| `ENGAJA-EMPRESAS\prospeccoes\Pontual Veículos - Adelcio\` | Pontual - amostra carro da semana.png | pasta "Pontual Veículos - Adelcio" | 1,3 MB |
| `ENGAJA-EMPRESAS\mockups\Millenium Odontologia\` | Millenium Odontologia - mockup Instagram.pdf | pasta "Millenium Odontologia - Dra. Bruna" | 1,1 MB |
| `ENGAJA-EMPRESAS\mockups\Millenium Odontologia\` | [antigo] Millenium Odontologia - mockup Instagram (sem prints).pdf | idem | 805 KB |
| `ENGAJA-EMPRESAS\mockups\Camp-Lux\` | Camp-Lux - mockup Instagram.pdf | pasta "Camp-Lux" | 1,3 MB |
| `ENGAJA-EMPRESAS\mockups\Camp-Lux\` | [antigo] Camp-Lux - mockup Instagram (sem prints).pdf | idem | 939 KB |
| `DOCUMENTACAO\` | CloudFlow.pdf | raiz do Meu Drive (20/11) | 45 KB |
| `DOCUMENTACAO\` | ferramentas-disponiveis.pdf | `Meu Drive\02 Engaja & Marcas\` (20/11) | 6 KB |
| `O-PODER-DA-GRACA\` | Posso orar.md | Google Doc "Posso orar" (20/11) | texto |
| `GESTAO-CENTRAL\Memorias-Claude\` | memorias-claude_2026-11-24.md | memória do Claude (projeto + conta) | texto |

## 2. Conflitos e versões duplicadas (as duas foram mantidas)

1. **ferramentas-disponiveis.pdf** — existem duas versões diferentes:
   - `E:\Engaja-Central\ferramentas-disponiveis.pdf` (raiz, 5,7 KB, alterado em 22/11 16:11, gerado pelo `gerar_pdf.py`) — **não foi tocado**;
   - `E:\Engaja-Central\DOCUMENTACAO\ferramentas-disponiveis.pdf` (cópia do Drive, 6,2 KB, 20/11).
   O conteúdo não é igual (hash diferente). A da raiz é mais nova. Na raiz também estão `ferramentas-disponiveis.md` (20/11) e `.b64` (20/11).
2. **Mockups Millenium e Camp-Lux** — cada um tem a versão atual e a "[antigo] ... (sem prints)". As duas foram copiadas, como pedido.
3. **Camp-Lux mockup duplicado no Drive** — `Camp-Lux_-_mockup_Instagram.pdf` (raiz do Meu Drive) é idêntico (mesmo hash) a `Camp-Lux\Camp-Lux - mockup Instagram.pdf`. Copiei só uma vez para não criar arquivo repetido. Nada foi apagado no Drive.

## 3. O que precisa de decisão sua

1. **Estrutura de pastas.** As pastas que você citou (`PMG`, `FASHION-STORE`, `SMART-CARE`, `WAGNER-OLIVEIRA`, `O-PODER-DA-GRACA`, `NA-MIRA-DE-CAMPINAS`, `DOCUMENTACAO`, `GESTAO-CENTRAL`) **não existiam** no Engaja Central. Hoje cada marca está em `marcas\<Marca>\` e `producao\<Marca>\`, e a documentação em `_docs\`. A única que já existia é `engaja-empresas\` (o Windows não diferencia maiúsculas: `ENGAJA-EMPRESAS` é a mesma pasta, que tinha só `hunoff-method.md`).
   Criei apenas `ENGAJA-EMPRESAS\prospeccoes` e `\mockups`, `DOCUMENTACAO`, `O-PODER-DA-GRACA` e `GESTAO-CENTRAL` para cumprir o pedido. Decida se:
   - (a) mantém essa estrutura nova em maiúsculas e migramos tudo para ela aos poucos; ou
   - (b) volta ao padrão atual (`marcas\Engaja Empresas\`, `marcas\O Poder da Graça\`, `_docs\`) e eu movo os arquivos desta sincronização para lá (precisa da sua autorização para mover).
   Manter as duas estruturas ao mesmo tempo gera duplicidade.
2. **Itens que estão só no Drive e não foram pedidos** (não copiei):
   - "Millenium Odontologia — ficha de prospecção" e "Camp-Lux — ficha de prospecção" (Google Docs, 18/11);
   - "Millenium — amostra post prevenção.png" e "Camp-Lux — amostra post avaliação.png".
   Quer que entrem também? (A Camp Lux fechou com outra pessoa; pode ir para um arquivo morto.)
3. **Mockup da Pontual em PDF** (6,8 MB) não está no Drive nem no PC — ficou só no chat de 18/11. Se ainda for útil, peça que eu gere de novo.
4. **CloudFlow.pdf** é material da PMG/Tizza. Ficou em `DOCUMENTACAO\` do Engaja Central (pasta pessoal). Confirme se pode ficar aí ou se vai para uma área só da PMG.
5. **ferramentas-disponiveis.pdf**: qual versão vale? (ver conflito 1)
6. **Memórias do Claude**: exportei a memória (37 arquivos) num arquivo só. Os 103 documentos do projeto do Claude (pasta `claude/` do projeto) **não** foram exportados — são muitos e já estão no claude.ai. Se quiser cópia local também, eu exporto na próxima rodada.

## 4. Ignorados de propósito

- **Vídeos e músicas**: nada copiado (regra da tarefa e seu pedido de deixar as músicas fora). Na listagem abaixo eles aparecem só contados por pasta.
- **Código de terceiros e caches** (129.764 arquivos): `_repos\` (repositórios clonados do GitHub: remotion, open-interpreter, Stirling-PDF, cline etc.), `_ferramentas\_uv-cache` e `_uv-python`, `.claude\`, `OpenBot\OpenBot\`, `node_modules`, `.venv`, `__pycache__`, `.git`, `_backups`, `memory\`. Lista resumida no fim.
- **Na Mira de Campinas**: nada criado ou alterado na semana.

## 5. Avisos encontrados na varredura

- Um `ffmpeg` incompleto (sem codificador de vídeo H.264) entrou no PATH do PC em `C:\Users\wagne\.raea\bin\` (instalado junto com o repositório `_repos\raea`). Scripts que chamam `ffmpeg` sem caminho completo — como o gerador de desenho da tarefa de domingo — podem falhar. Os scripts do Vivo para Louvar e o `yt-dlp` já usam o ffmpeg completo. Sugestão: corrigir o gerador também (é uma alteração de arquivo — faço com backup se você autorizar).
- Na raiz do Engaja Central há arquivos soltos da semana (`plano-agentes-*.html`, `roteiro-tecnico-fashion-store.html`, `teste-piloto-fashion-store.html`, `instalar-*.ps1`, `transcricao_audio.txt`, `audio_para_transcrever.wav`). Não mexi; sugiro organizá-los numa próxima rodada.

## 6. Criados e alterados na semana, por empresa

Critério: "novo" = criado entre 16 e 23/11; "atualizado" = criado antes de 16/11 e alterado na semana. Classificação automática pelo nome da pasta/arquivo (ex.: "Historinhas da Arca", "Vivo para Louvar" e "Explicado em Desenho" entram em WAGNER-OLIVEIRA). Mídia aparece contada por pasta.

### PMG (22 arquivos)

| Situação | Arquivo | Criado | Alterado | Tamanho |
|---|---|---|---|---|
| novo | `producao\PMG FLEXO\2026-11-17\card_pmg_flexo_solidos_lavados.html` | 2026-11-17 08:35 | 2026-11-17 08:29 | 141 KB |
| novo | `producao\PMG-Flexo\2026-11-17\artes\por-que-o-preto-sai-lavado.json` | 2026-11-17 08:30 | 2026-11-17 08:30 | 0 KB |
| novo | `producao\PMG-Flexo\2026-11-17\briefing-card-flexo.md` | 2026-11-17 08:31 | 2026-11-17 08:31 | 2 KB |
| novo | `producao\PMG-Flexo\2026-11-17\card-densidade-solidos-story.html` | 2026-11-17 08:40 | 2026-11-17 08:40 | 141 KB |
| novo | `producao\PMG-Flexo\2026-11-17\card-densidade-solidos.html` | 2026-11-17 08:29 | 2026-11-17 08:29 | 141 KB |
| novo | `producao\PMG-Narrow\2026-11-17\artes\microtextos-rotulos-premium.json` | 2026-11-17 08:30 | 2026-11-17 08:30 | 0 KB |
| novo | `producao\PMG-Narrow\2026-11-17\briefing-card-narrow.md` | 2026-11-17 08:31 | 2026-11-17 08:31 | 2 KB |
| novo | `producao\PMG-Narrow\2026-11-17\card-microtextos-rotulos-story.html` | 2026-11-17 08:40 | 2026-11-17 08:40 | 107 KB |
| novo | `producao\PMG-Narrow\2026-11-17\card-microtextos-rotulos.html` | 2026-11-17 08:29 | 2026-11-17 08:29 | 107 KB |
| novo | `producao\videos\2026-11-17_171158_geral_10-000-trabalhos-gravados-em-hrx-pmg-gro.log` | 2026-11-17 17:11 | 2026-11-17 17:21 | 18 KB |
| novo | `producao\videos\roteiros\hrx-10000-pmg-group.txt` | 2026-11-17 17:10 | 2026-11-17 17:10 | 0 KB |

Mídia (resumida por pasta):

- `producao\PMG FLEXO\2026-11-17` — 2 imagem/legenda
- `producao\PMG-Flexo\2026-11-17` — 2 imagem/legenda
- `producao\PMG-Flexo\2026-11-17\artes` — 2 imagem/legenda
- `producao\PMG-Narrow\2026-11-17` — 2 imagem/legenda
- `producao\PMG-Narrow\2026-11-17\artes` — 2 imagem/legenda
- `producao\videos` — 1 vídeo


### ENGAJA-EMPRESAS (18 arquivos)

| Situação | Arquivo | Criado | Alterado | Tamanho |
|---|---|---|---|---|
| atualizado | `marcas\Engaja Empresas\historico.md` | 2026-10-21 09:27 | 2026-11-16 00:34 | 4 KB |
| novo | `marcas\Engaja Empresas\projetos\19-design-agency-showcase\README.md` | 2026-11-16 01:02 | 2026-11-16 01:02 | 0 KB |
| novo | `marcas\Engaja Empresas\projetos\19-design-agency-showcase\index.html` | 2026-11-16 01:02 | 2026-11-16 01:02 | 3 KB |
| novo | `marcas\Engaja Empresas\projetos\20-agente-cacador-creditos\README.md` | 2026-11-16 01:24 | 2026-11-16 01:24 | 1 KB |
| novo | `marcas\Engaja Empresas\projetos\20-agente-cacador-creditos\buscador_creditos.py` | 2026-11-16 01:37 | 2026-11-16 01:37 | 3 KB |
| novo | `marcas\Engaja Empresas\projetos\20-agente-cacador-creditos\creditos_db.md` | 2026-11-16 01:37 | 2026-11-16 01:38 | 1 KB |
| novo | `producao\Engaja Empresas\2026-11-16\card-google-meu-negocio.html` | 2026-11-16 23:51 | 2026-11-16 23:51 | 6 KB |
| novo | `producao\Engaja Empresas\2026-11-16\legenda-google-meu-negocio.md` | 2026-11-16 23:54 | 2026-11-16 23:54 | 1 KB |
| novo | `producao\Engaja Empresas\2026-11-18\card-marketing-digital.html` | 2026-11-18 16:49 | 2026-11-18 16:49 | 3 KB |
| novo | `producao\Engaja Empresas\destaques\roteiro-reel-atendimento.md` | 2026-11-16 01:15 | 2026-11-16 01:15 | 2 KB |
| novo | `producao\Engaja Empresas\destaques\textos-destaques.md` | 2026-11-16 01:14 | 2026-11-16 01:14 | 1 KB |
| novo | `producao\Engaja Empresas\diagnosticos\engajaempresas-2026-11-16.md` | 2026-11-16 00:34 | 2026-11-16 00:34 | 4 KB |

Mídia (resumida por pasta):

- `producao\Engaja Empresas\2026-11-16` — 1 imagem/legenda
- `producao\Engaja Empresas\2026-11-18` — 1 imagem/legenda
- `producao\_teste\prospects` — 4 imagem/legenda


### FASHION-STORE (119 arquivos)

Pastas com muitos arquivos de trabalho (resumidas):

- `producao\_teste\2026-11-20\` — 25 arquivos (25 novos, 0 atualizados): 13 .html, 6 .txt, 4 .md, 2 .json

| Situação | Arquivo | Criado | Alterado | Tamanho |
|---|---|---|---|---|
| novo | `Fashion Store vitrine\index.html` | 2026-11-17 08:39 | 2026-11-17 09:19 | 4 KB |
| novo | `_arquivado\fashion-foto-descartada-2026-11-20\fotos\creditos.txt` | 2026-11-20 09:16 | 2026-11-20 09:16 | 0 KB |
| novo | `base-conhecimento-fashion-store.md` | 2026-11-23 12:09 | 2026-11-23 12:09 | 1 KB |
| novo | `instalar-fashion-bot.ps1` | 2026-11-23 12:09 | 2026-11-23 12:09 | 3 KB |
| novo | `producao\Fashion Store Campinas\2026-11-16\instagram-link-na-bio\ig-achadinho-faixa.html` | 2026-11-16 08:06 | 2026-11-16 08:06 | 2 KB |
| novo | `producao\Fashion Store Campinas\2026-11-16\instagram-link-na-bio\ig-achadinho-legging.html` | 2026-11-16 08:06 | 2026-11-16 08:06 | 2 KB |
| novo | `producao\Fashion Store Campinas\2026-11-16\instagram-link-na-bio\ig-achadinho-oculos.html` | 2026-11-16 08:06 | 2026-11-16 08:06 | 2 KB |
| novo | `producao\Fashion Store Campinas\2026-11-16\instagram-link-na-bio\ig-achadinho-regata.html` | 2026-11-16 08:06 | 2026-11-16 08:06 | 2 KB |
| novo | `producao\Fashion Store Campinas\2026-11-16\instagram-link-na-bio\ig-achadinho-tampa.html` | 2026-11-16 08:06 | 2026-11-16 08:06 | 2 KB |
| novo | `producao\Fashion Store Campinas\2026-11-16\instagram-link-na-bio\ig-achadinho-top.html` | 2026-11-16 08:06 | 2026-11-16 08:06 | 2 KB |
| novo | `producao\Fashion Store Campinas\2026-11-20\card-consciencia-negra.html` | 2026-11-20 09:16 | 2026-11-20 09:16 | 2 KB |
| novo | `producao\Fashion Store Campinas\2026-11-20\fotos2\creditos.txt` | 2026-11-20 09:16 | 2026-11-20 09:16 | 0 KB |
| novo | `producao\Fashion Store Campinas\2026-11-20\legenda-consciencia-negra.txt` | 2026-11-20 09:18 | 2026-11-20 09:18 | 0 KB |
| novo | `producao\_teste\fabrica-fashion\card-fabrica-051227-legenda.txt` | 2026-11-18 05:12 | 2026-11-18 05:12 | 0 KB |
| novo | `producao\_teste\fabrica-fashion\card-fabrica-051227.html` | 2026-11-18 05:12 | 2026-11-18 05:12 | 2 KB |
| novo | `producao\_teste\fabrica-fashion\card-fabrica-051227.json` | 2026-11-18 05:12 | 2026-11-18 05:12 | 0 KB |
| atualizado | `projetos\G1-shopee-fashion-store\LEIA.md` | 2026-11-15 23:20 | 2026-11-16 08:34 | 2 KB |
| novo | `projetos\G1-shopee-fashion-store\entregas\status-g1.md` | 2026-11-16 00:13 | 2026-11-16 00:13 | 1 KB |
| novo | `roteiro-tecnico-fashion-store.html` | 2026-11-23 10:39 | 2026-11-23 10:39 | 13 KB |
| novo | `teste-piloto-fashion-store.html` | 2026-11-23 10:28 | 2026-11-23 10:28 | 10 KB |

Mídia (resumida por pasta):

- `Fashion Store vitrine` — 15 imagem/legenda
- `_arquivado\fashion-foto-descartada-2026-11-20\fotos` — 1 imagem/legenda
- `_ferramentas\fabrica-carrossel\dados\logos-recortados` — 1 imagem/legenda
- `_ferramentas\fabrica-carrossel\sons\_recusados-2026-11-20\fashion` — 6 áudio
- `_ferramentas\fabrica-carrossel\sons\fashion` — 6 áudio
- `producao\Fashion Store Campinas\2026-11-16\instagram-link-na-bio` — 6 imagem/legenda
- `producao\Fashion Store Campinas\2026-11-16\vitrine-fotos` — 6 imagem/legenda
- `producao\Fashion Store Campinas\2026-11-20` — 1 imagem/legenda
- `producao\Fashion Store Campinas\2026-11-20\fotos2` — 1 imagem/legenda
- `producao\_teste\2026-11-20\carrossel-fashion-guia-dany-o-presente-certeiro-de-natal-p` — 7 imagem/legenda, 1 vídeo, 1 áudio
- `producao\_teste\2026-11-20\carrossel-fashion-guia-dany-o-presente-certeiro-de-natal-p\fotos` — 7 imagem/legenda
- `producao\_teste\2026-11-20\carrossel-fashion-guia-dany-o-presente-certeiro-para-mulhe` — 6 imagem/legenda, 1 vídeo, 1 áudio
- `producao\_teste\2026-11-20\carrossel-fashion-guia-dany-o-presente-certeiro-para-mulhe\fotos` — 6 imagem/legenda
- `producao\_teste\fabrica-fashion` — 1 imagem/legenda


### SMART-CARE (89 arquivos)

Pastas com muitos arquivos de trabalho (resumidas):

- `producao\Smart Care\2026-11-16\` — 22 arquivos (22 novos, 0 atualizados): 16 .html, 6 .txt

| Situação | Arquivo | Criado | Alterado | Tamanho |
|---|---|---|---|---|
| atualizado | `OmniRoute\Smart Care\smartcarecampinas-site\index.html` | 2026-11-06 21:55 | 2026-11-17 09:30 | 21 KB |
| novo | `_projetos\agente-whatsapp-smartcare\README.md` | 2026-11-20 17:35 | 2026-11-20 17:35 | 1 KB |
| novo | `_projetos\agente-whatsapp-smartcare\agents\smartcare.md` | 2026-11-20 17:34 | 2026-11-20 17:34 | 2 KB |
| novo | `_projetos\agente-whatsapp-smartcare\scripts\simulador_chat.py` | 2026-11-20 17:35 | 2026-11-20 17:35 | 3 KB |
| novo | `_projetos\agente-whatsapp-smartcare\skills\whatsapp-atendimento\SKILL.md` | 2026-11-20 17:34 | 2026-11-20 17:34 | 2 KB |
| novo | `marcas\Smart Care\projetos\meme-matrix\card_meme.html` | 2026-11-16 10:06 | 2026-11-16 10:06 | 2 KB |
| novo | `producao\Smart Care\2026-11-18\card-fabrica-050956-legenda.txt` | 2026-11-18 05:09 | 2026-11-18 05:09 | 0 KB |
| novo | `producao\Smart Care\2026-11-18\card-fabrica-050956.html` | 2026-11-18 05:09 | 2026-11-18 05:09 | 2 KB |
| novo | `producao\Smart Care\2026-11-18\card-fabrica-050956.json` | 2026-11-18 05:09 | 2026-11-18 05:09 | 1 KB |
| novo | `producao\Smart Care\2026-11-18\card-fabrica-073245-legenda.txt` | 2026-11-18 07:32 | 2026-11-18 07:32 | 0 KB |
| novo | `producao\Smart Care\2026-11-18\card-fabrica-073245.html` | 2026-11-18 07:32 | 2026-11-18 07:32 | 2 KB |
| novo | `producao\Smart Care\2026-11-18\card-fabrica-073245.json` | 2026-11-18 07:32 | 2026-11-18 07:32 | 0 KB |
| novo | `producao\Smart Care\2026-11-18\card-tipos-problema-mascotes.html` | 2026-11-18 05:01 | 2026-11-18 05:01 | 9 KB |
| novo | `producao\Smart Care\2026-11-18\card-tipos-problema.html` | 2026-11-18 04:57 | 2026-11-18 04:57 | 5 KB |
| novo | `producao\Smart Care\2026-11-18\card-tipos-ssd.html` | 2026-11-18 05:02 | 2026-11-18 05:02 | 14 KB |
| novo | `producao\Smart Care\2026-11-22\card-amostral-smartcare.html` | 2026-11-22 20:47 | 2026-11-22 20:47 | 1 KB |
| novo | `producao\Smart Care\2026-11-22\meme-ie-msn-v2.html` | 2026-11-22 16:41 | 2026-11-22 16:33 | 10 KB |
| novo | `producao\Smart Care\2026-11-22\meme-ie-msn.html` | 2026-11-22 16:18 | 2026-11-22 16:41 | 9 KB |

Mídia (resumida por pasta):

- `_ferramentas\fabrica-carrossel\dados\logos-recortados` — 1 imagem/legenda
- `marcas\Smart Care\projetos\meme-matrix` — 1 imagem/legenda
- `producao\Smart Care\2026-11-16` — 9 imagem/legenda, 1 vídeo
- `producao\Smart Care\2026-11-16\fotos` — 8 imagem/legenda
- `producao\Smart Care\2026-11-16\video-carrossel-windows` — 1 áudio, 1 vídeo
- `producao\Smart Care\2026-11-16\video-carrossel-windows\_trabalho` — 8 imagem/legenda
- `producao\Smart Care\2026-11-18` — 5 imagem/legenda
- `producao\Smart Care\2026-11-22` — 9 imagem/legenda
- `producao\Smart Care\2026-11-23` — 2 imagem/legenda
- `producao\Smart Care\youtube` — 3 vídeo


### WAGNER-OLIVEIRA (617 arquivos)

Pastas com muitos arquivos de trabalho (resumidas):

- `producao\videos\desenho\` — 212 arquivos (212 novos, 0 atualizados): 169 .json, 20 .txt, 19 .log, 1 .md, 1 .ps1

| Situação | Arquivo | Criado | Alterado | Tamanho |
|---|---|---|---|---|
| novo | `_docs\MEMORIA-WAGNER-2026-11-17.md` | 2026-11-16 23:25 | 2026-11-16 23:25 | 21 KB |
| novo | `_ferramentas\desenho-animado\biblia.py` | 2026-11-23 12:18 | 2026-11-23 12:18 | 18 KB |
| atualizado | `_ferramentas\desenho-animado\cenas.py` | 2026-11-12 15:49 | 2026-11-23 11:58 | 28 KB |
| novo | `_ferramentas\desenho-animado\lote.ps1` | 2026-11-22 15:38 | 2026-11-22 15:45 | 1 KB |
| novo | `_ferramentas\desenho-animado\teste_biblia.py` | 2026-11-23 11:57 | 2026-11-23 11:57 | 0 KB |
| novo | `marcas\explicado-em-desenho\KIT-PERFIL.md` | 2026-11-16 16:58 | 2026-11-16 16:58 | 2 KB |
| novo | `marcas\explicado-em-desenho\gerar-capas.py` | 2026-11-16 18:08 | 2026-11-16 18:08 | 5 KB |
| novo | `media\inbound\openclaw-staged-52281eed-e96d-42f4-9ff8-d51e938ab95c\.gitignore` | 2026-11-16 10:05 | 2026-11-16 10:05 | 0 KB |
| novo | `producao\Altar Lofi\2026-11-22\plano-completo-altar-lofi.md` | 2026-11-22 21:37 | 2026-11-22 21:37 | 6 KB |
| novo | `producao\Altar Lofi\2026-11-22\plano-mestre-altar-lofi.md` | 2026-11-22 21:42 | 2026-11-22 21:42 | 11 KB |
| novo | `producao\Altar Lofi\2026-11-22\prompts-suno-altar-lofi.txt` | 2026-11-22 21:42 | 2026-11-22 21:42 | 1 KB |
| novo | `producao\Historinhas-da-Arca\marca_arca.py` | 2026-11-23 12:02 | 2026-11-23 12:02 | 1 KB |
| novo | `producao\Vivo-para-Louvar\alinhar.py` | 2026-11-23 22:40 | 2026-11-23 22:40 | 1 KB |
| novo | `producao\Vivo-para-Louvar\audio\Até_o_Amanhecer.letra.json` | 2026-11-23 22:27 | 2026-11-23 22:34 | 11 KB |
| novo | `producao\Vivo-para-Louvar\audio\O_Templo_Aberto.alinhada.json` | 2026-11-23 22:46 | 2026-11-23 22:46 | 3 KB |
| novo | `producao\Vivo-para-Louvar\audio\O_Templo_Aberto.letra.json` | 2026-11-23 22:28 | 2026-11-23 22:39 | 12 KB |
| novo | `producao\Vivo-para-Louvar\audio\Vitória_Já_é_Nossa.alinhada.json` | 2026-11-23 22:46 | 2026-11-23 22:46 | 2 KB |
| novo | `producao\Vivo-para-Louvar\audio\Vitória_Já_é_Nossa.letra.json` | 2026-11-23 22:29 | 2026-11-23 22:46 | 8 KB |
| novo | `producao\Vivo-para-Louvar\corrigir.py` | 2026-11-23 22:46 | 2026-11-23 22:46 | 1 KB |
| novo | `producao\Vivo-para-Louvar\letras\O_Templo_Aberto.txt` | 2026-11-23 22:40 | 2026-11-23 22:40 | 0 KB |
| novo | `producao\Vivo-para-Louvar\letras\Vitória_Já_é_Nossa.txt` | 2026-11-23 22:40 | 2026-11-23 22:40 | 0 KB |
| novo | `producao\Vivo-para-Louvar\marca\fontes\Lora.ttf` | 2026-11-23 22:25 | 2026-11-23 22:25 | 207 KB |
| novo | `producao\Vivo-para-Louvar\render.log` | 2026-11-23 22:47 | 2026-11-23 23:03 | 0 KB |
| novo | `producao\Vivo-para-Louvar\render.ps1` | 2026-11-23 22:47 | 2026-11-23 22:57 | 0 KB |
| novo | `producao\Vivo-para-Louvar\transcrever.err` | 2026-11-23 22:23 | 2026-11-23 22:30 | 0 KB |
| novo | `producao\Vivo-para-Louvar\transcrever.log` | 2026-11-23 22:23 | 2026-11-23 22:46 | 0 KB |
| novo | `producao\Vivo-para-Louvar\transcrever.py` | 2026-11-23 22:23 | 2026-11-23 22:30 | 0 KB |
| novo | `producao\Vivo-para-Louvar\video_letra.py` | 2026-11-23 22:25 | 2026-11-23 22:57 | 6 KB |
| novo | `producao\videos\roteiros\eed-05-gta6-recorde.json` | 2026-11-22 15:41 | 2026-11-22 15:41 | 3 KB |
| novo | `producao\videos\roteiros\eed-06-cop31-sem-acordo.json` | 2026-11-22 15:42 | 2026-11-22 15:42 | 2 KB |
| novo | `producao\videos\roteiros\eed-07-bepicolombo-mercurio.json` | 2026-11-22 15:42 | 2026-11-22 15:42 | 3 KB |
| novo | `producao\videos\roteiros\eed-08-ia-polui.json` | 2026-11-22 15:42 | 2026-11-22 15:42 | 3 KB |
| novo | `producao\videos\roteiros\eed-09-super-el-nino.json` | 2026-11-22 15:42 | 2026-11-22 15:42 | 2 KB |
| novo | `producao\videos\roteiros\eed-10-granizo.json` | 2026-11-22 15:42 | 2026-11-22 15:42 | 2 KB |
| novo | `producao\videos\roteiros\eed-11-ceu-azul.json` | 2026-11-22 15:42 | 2026-11-22 20:14 | 2 KB |
| novo | `producao\videos\roteiros\ha-01-davi-golias.json` | 2026-11-23 12:01 | 2026-11-23 12:09 | 2 KB |
| novo | `producao\videos\roteiros\ha-02-noe-arca.json` | 2026-11-23 12:01 | 2026-11-23 12:01 | 1 KB |
| novo | `producao\videos\roteiros\ha-03-jonas-peixe.json` | 2026-11-23 12:01 | 2026-11-23 12:01 | 1 KB |
| novo | `trabalhos\estrategia-venda-pdf-teclado.md` | 2026-11-16 01:27 | 2026-11-16 01:27 | 3 KB |
| novo | `trabalhos\video_teclado.pt.vtt` | 2026-11-16 01:27 | 2026-11-16 01:27 | 450 KB |

Mídia (resumida por pasta):

- `marcas\Wagner Oliveira\linkedin` — 1 imagem/legenda
- `marcas\explicado-em-desenho` — 1 imagem/legenda
- `marcas\explicado-em-desenho\capas` — 5 imagem/legenda
- `media\inbound\openclaw-staged-52281eed-e96d-42f4-9ff8-d51e938ab95c` — 1 imagem/legenda
- `producao\Historinhas-da-Arca\marca` — 2 imagem/legenda
- `producao\Historinhas-da-Arca\teste-cenas` — 12 imagem/legenda
- `producao\Vivo-para-Louvar\audio` — 4 áudio
- `producao\Vivo-para-Louvar\marca` — 4 imagem/legenda
- `producao\Vivo-para-Louvar\videos\o-templo-esta-aberto` — 5 imagem/legenda, 2 vídeo
- `producao\Vivo-para-Louvar\videos\vitoria-ja-e-nossa` — 4 imagem/legenda, 2 vídeo
- `producao\Wagner Oliveira\2026-11-23` — 2 imagem/legenda
- `producao\videos\desenho\24h-sem-dormir` — 1 imagem/legenda, 2 vídeo
- `producao\videos\desenho\24h-sem-dormir\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\24h-sem-dormir\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\24h-sem-dormir\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\24h-sem-dormir\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\24h-sem-dormir\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\24h-sem-dormir\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\24h-sem-dormir\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\apagao-17-novembro` — 1 imagem/legenda, 1 vídeo
- `producao\videos\desenho\apagao-17-novembro\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\apagao-17-novembro\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\apagao-17-novembro\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\apagao-17-novembro\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\apagao-17-novembro\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\apagao-17-novembro\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\apagao-17-novembro\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\eed-05-gta6-recorde` — 1 imagem/legenda, 2 vídeo
- `producao\videos\desenho\eed-05-gta6-recorde\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\eed-05-gta6-recorde\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\eed-05-gta6-recorde\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\eed-05-gta6-recorde\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\eed-05-gta6-recorde\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\eed-05-gta6-recorde\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\eed-05-gta6-recorde\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\eed-06-cop31-sem-acordo` — 1 imagem/legenda, 2 vídeo
- `producao\videos\desenho\eed-06-cop31-sem-acordo\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\eed-06-cop31-sem-acordo\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\eed-06-cop31-sem-acordo\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\eed-06-cop31-sem-acordo\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\eed-06-cop31-sem-acordo\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\eed-06-cop31-sem-acordo\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\eed-06-cop31-sem-acordo\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\eed-07-bepicolombo-mercurio` — 1 imagem/legenda, 2 vídeo
- `producao\videos\desenho\eed-07-bepicolombo-mercurio\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\eed-07-bepicolombo-mercurio\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\eed-07-bepicolombo-mercurio\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\eed-07-bepicolombo-mercurio\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\eed-07-bepicolombo-mercurio\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\eed-07-bepicolombo-mercurio\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\eed-07-bepicolombo-mercurio\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\eed-08-ia-polui` — 1 imagem/legenda, 2 vídeo
- `producao\videos\desenho\eed-08-ia-polui\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\eed-08-ia-polui\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\eed-08-ia-polui\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\eed-08-ia-polui\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\eed-08-ia-polui\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\eed-08-ia-polui\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\eed-08-ia-polui\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\eed-09-super-el-nino` — 1 imagem/legenda, 2 vídeo
- `producao\videos\desenho\eed-09-super-el-nino\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\eed-09-super-el-nino\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\eed-09-super-el-nino\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\eed-09-super-el-nino\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\eed-09-super-el-nino\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\eed-09-super-el-nino\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\eed-09-super-el-nino\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\eed-10-granizo` — 1 imagem/legenda, 2 vídeo
- `producao\videos\desenho\eed-10-granizo\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\eed-10-granizo\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\eed-10-granizo\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\eed-10-granizo\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\eed-10-granizo\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\eed-10-granizo\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\eed-10-granizo\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\eed-11-ceu-azul` — 1 imagem/legenda, 2 vídeo
- `producao\videos\desenho\eed-11-ceu-azul\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\eed-11-ceu-azul\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\eed-11-ceu-azul\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\eed-11-ceu-azul\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\eed-11-ceu-azul\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\eed-11-ceu-azul\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\eed-11-ceu-azul\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\ha-01-davi-golias` — 3 imagem/legenda, 2 vídeo
- `producao\videos\desenho\ha-01-davi-golias\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\ha-01-davi-golias\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\ha-01-davi-golias\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\ha-01-davi-golias\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\ha-01-davi-golias\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\ha-01-davi-golias\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\ha-01-davi-golias\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\ha-02-noe-arca` — 2 imagem/legenda, 2 vídeo
- `producao\videos\desenho\ha-02-noe-arca\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\ha-02-noe-arca\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\ha-02-noe-arca\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\ha-02-noe-arca\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\ha-02-noe-arca\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\ha-02-noe-arca\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\ha-02-noe-arca\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\ha-03-jonas-peixe` — 2 imagem/legenda, 2 vídeo
- `producao\videos\desenho\ha-03-jonas-peixe\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\ha-03-jonas-peixe\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\ha-03-jonas-peixe\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\ha-03-jonas-peixe\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\ha-03-jonas-peixe\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\ha-03-jonas-peixe\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\ha-03-jonas-peixe\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\internet-24h` — 1 imagem/legenda, 2 vídeo
- `producao\videos\desenho\internet-24h\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\internet-24h\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\internet-24h\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\internet-24h\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\internet-24h\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\internet-24h\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\internet-24h\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\percarbonato-anvisa` — 1 imagem/legenda, 1 vídeo
- `producao\videos\desenho\percarbonato-anvisa\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\percarbonato-anvisa\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\percarbonato-anvisa\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\percarbonato-anvisa\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\percarbonato-anvisa\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\percarbonato-anvisa\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\percarbonato-anvisa\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\sc-kit-video-celular` — 1 imagem/legenda, 1 vídeo
- `producao\videos\desenho\sc-kit-video-celular\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\sc-kit-video-celular\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\sc-kit-video-celular\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\sc-kit-video-celular\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\sc-kit-video-celular\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\sc-kit-video-celular\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\sc-notebook-lento` — 1 imagem/legenda, 1 vídeo
- `producao\videos\desenho\sc-notebook-lento\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\sc-notebook-lento\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\sc-notebook-lento\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\sc-notebook-lento\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\sc-notebook-lento\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\sc-notebook-lento\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\sc-notebook-lento\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\sc-ssd-ou-ram` — 1 imagem/legenda, 1 vídeo
- `producao\videos\desenho\sc-ssd-ou-ram\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\sc-ssd-ou-ram\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\sc-ssd-ou-ram\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\sc-ssd-ou-ram\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\sc-ssd-ou-ram\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\sc-ssd-ou-ram\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\wo-01-quatro-acordes` — 1 imagem/legenda, 3 vídeo
- `producao\videos\desenho\wo-01-quatro-acordes\_trabalho\voz\s0` — 1 áudio
- `producao\videos\desenho\wo-01-quatro-acordes\_trabalho\voz\s1` — 1 áudio
- `producao\videos\desenho\wo-01-quatro-acordes\_trabalho\voz\s2` — 1 áudio
- `producao\videos\desenho\wo-01-quatro-acordes\_trabalho\voz\s3` — 1 áudio
- `producao\videos\desenho\wo-01-quatro-acordes\_trabalho\voz\s4` — 1 áudio
- `producao\videos\desenho\wo-01-quatro-acordes\_trabalho\voz\s5` — 1 áudio
- `producao\videos\desenho\wo-01-quatro-acordes\voz-wagner\s0` — 2 áudio
- `producao\videos\desenho\wo-01-quatro-acordes\voz-wagner\s1` — 2 áudio
- `producao\videos\desenho\wo-01-quatro-acordes\voz-wagner\s2` — 2 áudio
- `producao\videos\desenho\wo-01-quatro-acordes\voz-wagner\s3` — 2 áudio
- `producao\videos\desenho\wo-01-quatro-acordes\voz-wagner\s4` — 2 áudio
- `producao\videos\desenho\wo-01-quatro-acordes\voz-wagner\s5` — 2 áudio
- `producao\videos\desenho\wo-02-achar-o-do` — 1 imagem/legenda, 2 vídeo
- `producao\videos\desenho\wo-02-achar-o-do\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\wo-02-achar-o-do\voz-wagner\s0` — 2 áudio
- `producao\videos\desenho\wo-02-achar-o-do\voz-wagner\s1` — 2 áudio
- `producao\videos\desenho\wo-02-achar-o-do\voz-wagner\s2` — 2 áudio
- `producao\videos\desenho\wo-02-achar-o-do\voz-wagner\s3` — 2 áudio
- `producao\videos\desenho\wo-02-achar-o-do\voz-wagner\s4` — 2 áudio
- `producao\videos\desenho\wo-02-achar-o-do\voz-wagner\s5` — 2 áudio
- `producao\videos\desenho\wo-03-numero-dos-dedos` — 1 imagem/legenda, 2 vídeo
- `producao\videos\desenho\wo-03-numero-dos-dedos\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\wo-03-numero-dos-dedos\voz-wagner\s0` — 2 áudio
- `producao\videos\desenho\wo-03-numero-dos-dedos\voz-wagner\s1` — 2 áudio
- `producao\videos\desenho\wo-03-numero-dos-dedos\voz-wagner\s2` — 2 áudio
- `producao\videos\desenho\wo-03-numero-dos-dedos\voz-wagner\s3` — 2 áudio
- `producao\videos\desenho\wo-03-numero-dos-dedos\voz-wagner\s4` — 2 áudio
- `producao\videos\desenho\wo-03-numero-dos-dedos\voz-wagner\s5` — 2 áudio
- `producao\videos\desenho\wo-04-formula-acorde-maior` — 1 imagem/legenda, 1 vídeo
- `producao\videos\desenho\wo-04-formula-acorde-maior\_trabalho` — 1 áudio, 4 vídeo
- `producao\videos\desenho\wo-04-formula-acorde-maior\voz-wagner\s0` — 2 áudio
- `producao\videos\desenho\wo-04-formula-acorde-maior\voz-wagner\s1` — 2 áudio
- `producao\videos\desenho\wo-04-formula-acorde-maior\voz-wagner\s2` — 2 áudio
- `producao\videos\desenho\wo-04-formula-acorde-maior\voz-wagner\s3` — 2 áudio
- `producao\videos\desenho\wo-04-formula-acorde-maior\voz-wagner\s4` — 2 áudio
- `producao\videos\desenho\wo-04-formula-acorde-maior\voz-wagner\s5` — 2 áudio
- `producao\videos\explicado-em-desenho` — 4 vídeo


### O-PODER-DA-GRACA (84 arquivos)

Pastas com muitos arquivos de trabalho (resumidas):

- `producao\_teste\2026-11-20\` — 26 arquivos (26 novos, 0 atualizados): 14 .html, 6 .txt, 4 .md, 2 .json

| Situação | Arquivo | Criado | Alterado | Tamanho |
|---|---|---|---|---|
| novo | `producao\O Poder da Graça\2026-11-16-teclado-do-zero\estrategia-e-roteiros.md` | 2026-11-16 08:56 | 2026-11-16 08:56 | 2 KB |
| novo | `producao\Vivo-para-Louvar\audio\Tua_Graça_Me_Basta1.alinhada.json` | 2026-11-23 22:46 | 2026-11-23 22:46 | 2 KB |
| novo | `producao\Vivo-para-Louvar\audio\Tua_Graça_Me_Basta1.letra.json` | 2026-11-23 22:29 | 2026-11-23 22:43 | 8 KB |
| novo | `producao\Vivo-para-Louvar\letras\Tua_Graça_Me_Basta1.txt` | 2026-11-23 22:40 | 2026-11-23 22:40 | 0 KB |
| atualizado | `projetos\F1-youtube\graca-fila-shorts.md` | 2026-11-15 22:21 | 2026-11-16 08:34 | 1 KB |

Mídia (resumida por pasta):

- `_ferramentas\fabrica-carrossel\dados\logos-recortados` — 1 imagem/legenda
- `_ferramentas\fabrica-carrossel\sons\_recusados-2026-11-20\graca` — 6 áudio
- `_ferramentas\fabrica-carrossel\sons\graca` — 6 áudio
- `producao\Vivo-para-Louvar\audio` — 2 áudio
- `producao\Vivo-para-Louvar\videos\tua-graca-me-basta` — 4 imagem/legenda, 2 vídeo
- `producao\_teste\2026-11-20\carrossel-graca-deus-ainda-me-ama-quando-eu-falho` — 7 imagem/legenda, 1 vídeo, 1 áudio
- `producao\_teste\2026-11-20\carrossel-graca-deus-ainda-me-ama-quando-eu-falho\fotos` — 1 imagem/legenda
- `producao\_teste\2026-11-20\carrossel-graca-deus-me-ama-mesmo-quando-eu-falho` — 7 imagem/legenda, 1 vídeo, 1 áudio
- `producao\_teste\2026-11-20\carrossel-graca-deus-me-ama-mesmo-quando-eu-falho\fotos` — 1 imagem/legenda
- `producao\videos\Graca\com-trilha` — 6 vídeo
- `producao\videos\Graca\com-trilha\upload-10mb` — 6 vídeo


### NA-MIRA-DE-CAMPINAS (0 arquivos)

Nada criado ou alterado na semana.


### GERAL (infra, ferramentas, raiz) (444 arquivos)

Pastas com muitos arquivos de trabalho (resumidas):

- `\` — 19 arquivos (18 novos, 1 atualizados): 6 .md, 3 .txt, 2 .ps1, 2 .py, 2 .html
- `_ferramentas\fabrica-carrossel\` — 11 arquivos (11 novos, 0 atualizados): 8 .py, 1 .log, 1 .cmd, 1 .md
- `producao\_teste\2026-11-20\` — 55 arquivos (55 novos, 0 atualizados): 34 .html, 11 .txt, 6 .md, 4 .json
- `producao\videos\roteiros\` — 14 arquivos (14 novos, 0 atualizados): 13 .json, 1 .txt

| Situação | Arquivo | Criado | Alterado | Tamanho |
|---|---|---|---|---|
| novo | `OmniRoute\meta-scheduler-api\criar_post_semana.py` | 2026-11-21 08:06 | 2026-11-21 08:06 | 3 KB |
| novo | `OmniRoute\meta-scheduler-api\criar_posts_20_26.py` | 2026-11-21 08:06 | 2026-11-21 08:06 | 6 KB |
| novo | `OmniRoute\meta-scheduler-api\postar_agora.py` | 2026-11-21 08:06 | 2026-11-21 08:06 | 2 KB |
| novo | `Sistemas-Dev5\dist\assets\index-BrimZbDK.js` | 2026-11-16 15:56 | 2026-11-16 15:56 | 358 KB |
| novo | `Sistemas-Dev5\dist\assets\index-CdOiRZmt.css` | 2026-11-16 15:56 | 2026-11-16 15:56 | 52 KB |
| novo | `Sistemas-Dev5\dist\index.html` | 2026-11-16 15:56 | 2026-11-16 15:56 | 1 KB |
| novo | `Sistemas-Dev5\dist\manifest.webmanifest` | 2026-11-16 15:56 | 2026-11-16 15:56 | 0 KB |
| novo | `Sistemas-Dev5\dist\registerSW.js` | 2026-11-16 15:56 | 2026-11-16 15:56 | 0 KB |
| novo | `Sistemas-Dev5\dist\sw.js` | 2026-11-16 15:56 | 2026-11-16 15:56 | 1 KB |
| novo | `Sistemas-Dev5\dist\workbox-9c191d2f.js` | 2026-11-16 15:56 | 2026-11-16 15:56 | 14 KB |
| novo | `_docs\metodologia-bravy-claude-code.md` | 2026-11-20 19:29 | 2026-11-20 19:29 | 2 KB |
| novo | `_ferramentas\MoneyPrinterTurbo\storage\cache_material_search\5c5d84843afb924d318b4bda7b8f77eff84968ed1fc19357b87b8d92eb3a2d0e.json` | 2026-11-17 17:12 | 2026-11-17 17:12 | 0 KB |
| novo | `_ferramentas\MoneyPrinterTurbo\storage\cache_material_search\746494f09693c93bf270952f60206f9f0f6d54b125874e7d0600d83e22002b27.json` | 2026-11-17 17:12 | 2026-11-17 17:12 | 0 KB |
| novo | `_ferramentas\MoneyPrinterTurbo\storage\tasks\7c438842-1b3b-4d7f-82a6-c9aa5e1a66ef\script.json` | 2026-11-17 17:13 | 2026-11-17 17:13 | 4 KB |
| atualizado | `_ferramentas\MoneyPrinterTurbo\webui.log` | 2026-11-03 20:37 | 2026-11-21 04:04 | 3 KB |
| novo | `_ferramentas\chatterbox\instalar.log` | 2026-11-22 00:05 | 2026-11-22 00:09 | 9 KB |
| novo | `_ferramentas\chatterbox\narrar_blocos.py` | 2026-11-22 00:09 | 2026-11-22 00:09 | 2 KB |
| atualizado | `_ferramentas\coach\coach.log` | 2026-11-15 22:10 | 2026-11-23 22:00 | 0 KB |
| atualizado | `_ferramentas\entregador-cards\entregador.log` | 2026-11-15 21:19 | 2026-11-23 22:26 | 14 KB |
| atualizado | `_ferramentas\entregador-cards\enviados.txt` | 2026-11-15 21:19 | 2026-11-23 22:26 | 24 KB |
| novo | `_ferramentas\fabrica-cards\LEIA.md` | 2026-11-18 05:13 | 2026-11-18 07:42 | 2 KB |
| novo | `_ferramentas\fabrica-cards\bot-token.txt` | 2026-11-18 07:23 | 2026-11-18 07:23 | 0 KB |
| novo | `_ferramentas\fabrica-cards\fabrica-telegram.py` | 2026-11-18 05:12 | 2026-11-18 07:41 | 4 KB |
| novo | `_ferramentas\fabrica-cards\fabricar.py` | 2026-11-18 05:09 | 2026-11-18 07:40 | 16 KB |
| novo | `_ferramentas\fabrica-cards\ligar-bot.cmd` | 2026-11-18 05:13 | 2026-11-18 05:13 | 0 KB |
| novo | `_ferramentas\fabrica-cards\tessdata\por.traineddata` | 2026-11-18 05:07 | 2026-11-18 05:07 | 1936 KB |
| novo | `_ferramentas\fabrica-carrossel\config\formatos.json` | 2026-11-20 07:33 | 2026-11-20 07:33 | 1 KB |
| novo | `_ferramentas\fabrica-carrossel\config\marcas.json` | 2026-11-20 07:33 | 2026-11-20 07:50 | 12 KB |
| novo | `_ferramentas\fabrica-carrossel\dados\biblia-acf.json` | 2026-11-20 07:32 | 2026-11-20 07:32 | 3930 KB |
| novo | `_ferramentas\fabrica-carrossel\sons\_recusados-2026-11-20\catalogo.json` | 2026-11-20 07:50 | 2026-11-20 07:50 | 21 KB |
| novo | `_ferramentas\fabrica-carrossel\sons\catalogo.json` | 2026-11-20 08:32 | 2026-11-20 08:32 | 25 KB |
| novo | `_ferramentas\google-engaja\LEIA.md` | 2026-11-16 10:06 | 2026-11-16 10:06 | 0 KB |
| novo | `_ferramentas\google-engaja\refazer-login-google.cmd` | 2026-11-16 10:06 | 2026-11-16 10:06 | 0 KB |
| novo | `_ferramentas\liberar-rede-casa.cmd` | 2026-11-17 20:56 | 2026-11-17 20:56 | 1 KB |
| novo | `_ferramentas\serve_upload_local.py` | 2026-11-22 20:18 | 2026-11-22 20:18 | 0 KB |
| novo | `_ferramentas\start-all.cmd` | 2026-11-21 08:40 | 2026-11-21 08:40 | 2 KB |
| novo | `_ferramentas\verificar-ferramentas.ps1` | 2026-11-16 16:01 | 2026-11-16 16:01 | 2 KB |
| novo | `_ferramentas\vigia-cotas\vigia-cotas.ps1` | 2026-11-17 16:35 | 2026-11-17 16:35 | 4 KB |
| atualizado | `bot-telegram\logs\referencias-copiadas.txt` | 2026-10-28 14:20 | 2026-11-23 06:01 | 27 KB |
| atualizado | `bot-telegram\logs\referencias.log` | 2026-11-05 06:29 | 2026-11-23 06:01 | 26 KB |
| novo | `bot-telegram\sistema-aprovacao\server.js` | 2026-11-21 08:08 | 2026-11-21 08:08 | 2 KB |
| novo | `central\LEIA.md` | 2026-11-16 15:34 | 2026-11-16 15:34 | 1 KB |
| novo | `central\app\index.html` | 2026-11-16 15:34 | 2026-11-16 15:34 | 39 KB |
| novo | `central\dados\contas.json` | 2026-11-16 18:11 | 2026-11-16 18:11 | 2 KB |
| novo | `central\dados\metricas.json` | 2026-11-16 15:34 | 2026-11-16 15:34 | 0 KB |
| novo | `central\dados\publicacoes.json` | 2026-11-16 21:43 | 2026-11-16 21:43 | 21 KB |
| novo | `central\dados\receitas.json` | 2026-11-16 15:34 | 2026-11-16 15:34 | 0 KB |
| novo | `central\iniciar-central.cmd` | 2026-11-16 15:34 | 2026-11-16 15:34 | 0 KB |
| novo | `central\server.py` | 2026-11-21 08:41 | 2026-11-21 08:41 | 8 KB |
| novo | `claude\INDICE.md` | 2026-11-16 00:03 | 2026-11-16 00:03 | 1 KB |
| novo | `claude\decisoes\00-padrao.md` | 2026-11-16 00:03 | 2026-11-16 00:03 | 0 KB |
| novo | `ferramentas\README.md` | 2026-11-19 03:14 | 2026-11-19 03:14 | 12 KB |
| novo | `marcas\LOGOS.md` | 2026-11-16 14:08 | 2026-11-16 14:08 | 1 KB |
| novo | `media\inbound\openclaw-staged-0619f869-672f-49fc-b4f9-1f71c32e3b55\.gitignore` | 2026-11-16 01:23 | 2026-11-16 01:23 | 0 KB |
| novo | `media\inbound\openclaw-staged-069aa881-bf68-4ca2-8e6a-c500d3c67f3d\.gitignore` | 2026-11-19 03:07 | 2026-11-19 03:07 | 0 KB |
| novo | `media\inbound\openclaw-staged-34101c5c-ec06-40ff-80ef-735ad70f681d\.gitignore` | 2026-11-22 21:37 | 2026-11-22 21:37 | 0 KB |
| novo | `media\inbound\openclaw-staged-3aad7f54-1eee-4ccc-9fde-b42830482c82\.gitignore` | 2026-11-22 21:36 | 2026-11-22 21:36 | 0 KB |
| novo | `media\inbound\openclaw-staged-53ae4695-bf56-491e-a58f-3f2af8c627d7\.gitignore` | 2026-11-18 04:56 | 2026-11-18 04:56 | 0 KB |
| novo | `media\inbound\openclaw-staged-58bdeab0-9a9a-4e4f-89df-1e3a7422b31a\.gitignore` | 2026-11-20 19:28 | 2026-11-20 19:28 | 0 KB |
| novo | `media\inbound\openclaw-staged-58bdeab0-9a9a-4e4f-89df-1e3a7422b31a\input-Sem_título---2a453baa-b3f6-4bda-a09f-235a68a7c73d.pdf` | 2026-11-20 19:28 | 2026-11-20 19:28 | 390 KB |
| novo | `media\inbound\openclaw-staged-5bf66931-e93a-4943-b15a-cda4a6c0ea72\.gitignore` | 2026-11-18 14:40 | 2026-11-18 14:40 | 0 KB |
| novo | `media\inbound\openclaw-staged-61883c8d-f8db-4b7e-bb46-6fb0e767bb73\.gitignore` | 2026-11-22 15:23 | 2026-11-22 15:23 | 0 KB |
| novo | `media\inbound\openclaw-staged-7231fa1d-6a16-4316-992b-eb8fe87429d9\.gitignore` | 2026-11-22 15:44 | 2026-11-22 15:44 | 0 KB |
| novo | `media\inbound\openclaw-staged-8fb593d1-698b-4956-854e-be7e3f6ad340\.gitignore` | 2026-11-17 21:53 | 2026-11-17 21:53 | 0 KB |
| novo | `media\inbound\openclaw-staged-967c1b63-1da4-4e44-9fe1-80ed8961c85f\.gitignore` | 2026-11-18 15:18 | 2026-11-18 15:18 | 0 KB |
| novo | `media\inbound\openclaw-staged-9babcc4e-24f6-4c53-b20b-2ce96d988088\.gitignore` | 2026-11-20 16:19 | 2026-11-20 16:19 | 0 KB |
| novo | `media\inbound\openclaw-staged-9c476cf4-7aae-4919-b277-7b717fa3ae62\.gitignore` | 2026-11-16 22:51 | 2026-11-16 22:51 | 0 KB |
| novo | `media\inbound\openclaw-staged-9ce4c8fa-18b9-44bc-88ad-57bee38c2713\.gitignore` | 2026-11-17 21:53 | 2026-11-17 21:53 | 0 KB |
| novo | `media\inbound\openclaw-staged-9dbcf35a-1400-42f7-8cda-f3e700ac82d0\.gitignore` | 2026-11-19 03:29 | 2026-11-19 03:29 | 0 KB |
| novo | `media\inbound\openclaw-staged-a5bcf10d-097d-4fc4-8fba-ab79c5f7f511\.gitignore` | 2026-11-23 05:59 | 2026-11-23 05:59 | 0 KB |
| novo | `media\inbound\openclaw-staged-b0412d09-ca95-4d58-a491-f2245c98d2ad\.gitignore` | 2026-11-21 20:20 | 2026-11-21 20:20 | 0 KB |
| novo | `media\inbound\openclaw-staged-b0412d09-ca95-4d58-a491-f2245c98d2ad\input-Sem_título_2---8d0f402d-5c5a-4765-a0d8-226441df5152.pdf` | 2026-11-21 20:20 | 2026-11-21 20:20 | 390 KB |
| novo | `media\inbound\openclaw-staged-cc415054-7b3d-4671-8549-dc852e532de0\.gitignore` | 2026-11-22 00:26 | 2026-11-22 00:26 | 0 KB |
| novo | `media\inbound\openclaw-staged-d57f4744-57a3-4647-8676-89ca544478ed\.gitignore` | 2026-11-18 22:46 | 2026-11-18 22:46 | 0 KB |
| novo | `media\inbound\openclaw-staged-dafa9801-eea2-43f4-8201-a6979b1cb2a5\.gitignore` | 2026-11-18 04:27 | 2026-11-18 04:27 | 0 KB |
| novo | `media\inbound\openclaw-staged-e8dfc85f-19b3-4352-8d4e-0af0aa7aeba7\.gitignore` | 2026-11-18 04:16 | 2026-11-18 04:16 | 0 KB |
| novo | `media\inbound\openclaw-staged-f2893356-35d7-473f-96dc-b11b1b14295c\.gitignore` | 2026-11-20 16:19 | 2026-11-20 16:19 | 0 KB |
| novo | `media\inbound\openclaw-staged-ff51d80a-edf2-4e8b-93ac-3a8ca4b4dbaa\.gitignore` | 2026-11-22 21:36 | 2026-11-22 21:36 | 0 KB |
| novo | `producao\_teste\2026-11-16\card-windows-01-capa.html` | 2026-11-16 22:03 | 2026-11-16 22:04 | 4 KB |
| novo | `producao\_teste\2026-11-16\card-windows-02-administrador.html` | 2026-11-16 22:03 | 2026-11-16 22:04 | 4 KB |
| novo | `producao\_teste\2026-11-16\card-windows-03-dism.html` | 2026-11-16 22:03 | 2026-11-16 22:04 | 4 KB |
| novo | `producao\_teste\2026-11-16\card-windows-04-sfc.html` | 2026-11-16 22:03 | 2026-11-16 22:04 | 4 KB |
| novo | `producao\_teste\2026-11-16\card-windows-05-winget.html` | 2026-11-16 22:03 | 2026-11-16 22:04 | 4 KB |
| novo | `producao\_teste\2026-11-16\card-windows-06-mrt.html` | 2026-11-16 22:03 | 2026-11-16 22:04 | 4 KB |
| novo | `producao\_teste\2026-11-16\card-windows-07-resumo.html` | 2026-11-16 22:03 | 2026-11-16 22:04 | 4 KB |
| novo | `producao\_teste\fabrica-engaja\card-fabrica-051235-legenda.txt` | 2026-11-18 05:12 | 2026-11-18 05:12 | 0 KB |
| novo | `producao\_teste\fabrica-engaja\card-fabrica-051235.html` | 2026-11-18 05:12 | 2026-11-18 05:12 | 2 KB |
| novo | `producao\_teste\fabrica-engaja\card-fabrica-051235.json` | 2026-11-18 05:12 | 2026-11-18 05:12 | 0 KB |
| novo | `producao\_teste\fabrica-engaja\card-fabrica-051307-legenda.txt` | 2026-11-18 05:13 | 2026-11-18 05:13 | 0 KB |
| novo | `producao\_teste\fabrica-engaja\card-fabrica-051307.html` | 2026-11-18 05:13 | 2026-11-18 05:13 | 2 KB |
| novo | `producao\_teste\fabrica-engaja\card-fabrica-051307.json` | 2026-11-18 05:13 | 2026-11-18 05:13 | 0 KB |
| novo | `producao\_teste\fabrica-smart\card-fabrica-074132-legenda.txt` | 2026-11-18 07:41 | 2026-11-18 07:41 | 0 KB |
| novo | `producao\_teste\fabrica-smart\card-fabrica-074132.html` | 2026-11-18 07:41 | 2026-11-18 07:41 | 2 KB |
| novo | `producao\_teste\fabrica-smart\card-fabrica-074132.json` | 2026-11-18 07:41 | 2026-11-18 07:41 | 1 KB |
| novo | `projetos\A2-segundo-cerebro\entregas\implementacao.md` | 2026-11-16 00:03 | 2026-11-16 00:03 | 0 KB |
| novo | `projetos\B1-kits-de-marca\entregas\status-kits.md` | 2026-11-16 00:08 | 2026-11-16 00:08 | 1 KB |
| novo | `projetos\B3-qualidade-de-design\entregas\relatorio.md` | 2026-11-16 00:10 | 2026-11-16 00:10 | 0 KB |
| novo | `projetos\C1-fabrica-de-video\entregas\consolidacao.md` | 2026-11-16 00:11 | 2026-11-16 00:11 | 1 KB |
| novo | `projetos\D1-metodo-de-trabalho-vscode\entregas\relatorio.md` | 2026-11-16 00:11 | 2026-11-16 00:11 | 0 KB |
| novo | `projetos\F1-youtube\entregas\status-f1.md` | 2026-11-16 00:12 | 2026-11-16 00:12 | 1 KB |
| novo | `projetos\F1-youtube\referencias\video-claude-code-BMA.txt` | 2026-11-16 13:51 | 2026-11-16 13:51 | 28 KB |
| novo | `projetos\F1-youtube\referencias\video-ganhar-poucos-inscritos.txt` | 2026-11-16 13:51 | 2026-11-16 13:49 | 13 KB |
| novo | `projetos\F1-youtube\referencias\video-monetizar-antes-1000.txt` | 2026-11-16 13:51 | 2026-11-16 13:51 | 41 KB |
| atualizado | `projetos\INDICE.md` | 2026-11-15 23:20 | 2026-11-16 15:45 | 4 KB |

Mídia (resumida por pasta):

- `` — 1 áudio
- `_ferramentas\MoneyPrinterTurbo\storage\cache_videos` — 4 vídeo
- `_ferramentas\MoneyPrinterTurbo\storage\tasks\7c438842-1b3b-4d7f-82a6-c9aa5e1a66ef` — 1 áudio, 2 vídeo, 1 imagem/legenda
- `_ferramentas\fabrica-cards\entrada` — 1 imagem/legenda
- `_ferramentas\fabrica-carrossel\dados\logos-recortados` — 1 imagem/legenda
- `_ferramentas\fabrica-carrossel\sons\_recusados-2026-11-20\engaja` — 6 áudio
- `_ferramentas\fabrica-carrossel\sons\_recusados-2026-11-20\smart` — 6 áudio
- `_ferramentas\fabrica-carrossel\sons\engaja` — 6 áudio
- `_ferramentas\fabrica-carrossel\sons\smart` — 6 áudio
- `entrada\referencias\2026-11-16` — 3 imagem/legenda
- `entrada\referencias\2026-11-17` — 11 imagem/legenda
- `entrada\referencias\2026-11-18` — 20 imagem/legenda
- `entrada\referencias\2026-11-19` — 2 imagem/legenda
- `entrada\referencias\2026-11-20` — 18 imagem/legenda
- `entrada\referencias\2026-11-22` — 23 imagem/legenda
- `entrada\referencias\2026-11-23` — 1 imagem/legenda
- `media\inbound\openclaw-staged-0619f869-672f-49fc-b4f9-1f71c32e3b55` — 1 imagem/legenda
- `media\inbound\openclaw-staged-069aa881-bf68-4ca2-8e6a-c500d3c67f3d` — 1 imagem/legenda
- `media\inbound\openclaw-staged-34101c5c-ec06-40ff-80ef-735ad70f681d` — 10 imagem/legenda
- `media\inbound\openclaw-staged-3aad7f54-1eee-4ccc-9fde-b42830482c82` — 1 imagem/legenda
- `media\inbound\openclaw-staged-53ae4695-bf56-491e-a58f-3f2af8c627d7` — 1 imagem/legenda
- `media\inbound\openclaw-staged-5bf66931-e93a-4943-b15a-cda4a6c0ea72` — 1 imagem/legenda
- `media\inbound\openclaw-staged-61883c8d-f8db-4b7e-bb46-6fb0e767bb73` — 3 imagem/legenda
- `media\inbound\openclaw-staged-7231fa1d-6a16-4316-992b-eb8fe87429d9` — 1 áudio
- `media\inbound\openclaw-staged-8fb593d1-698b-4956-854e-be7e3f6ad340` — 1 imagem/legenda
- `media\inbound\openclaw-staged-967c1b63-1da4-4e44-9fe1-80ed8961c85f` — 1 imagem/legenda
- `media\inbound\openclaw-staged-9babcc4e-24f6-4c53-b20b-2ce96d988088` — 8 imagem/legenda
- `media\inbound\openclaw-staged-9c476cf4-7aae-4919-b277-7b717fa3ae62` — 1 imagem/legenda
- `media\inbound\openclaw-staged-9ce4c8fa-18b9-44bc-88ad-57bee38c2713` — 10 imagem/legenda
- `media\inbound\openclaw-staged-9dbcf35a-1400-42f7-8cda-f3e700ac82d0` — 1 imagem/legenda
- `media\inbound\openclaw-staged-a5bcf10d-097d-4fc4-8fba-ab79c5f7f511` — 1 imagem/legenda
- `media\inbound\openclaw-staged-cc415054-7b3d-4671-8549-dc852e532de0` — 9 imagem/legenda
- `media\inbound\openclaw-staged-d57f4744-57a3-4647-8676-89ca544478ed` — 4 imagem/legenda
- `media\inbound\openclaw-staged-dafa9801-eea2-43f4-8201-a6979b1cb2a5` — 7 imagem/legenda
- `media\inbound\openclaw-staged-e8dfc85f-19b3-4352-8d4e-0af0aa7aeba7` — 6 imagem/legenda
- `media\inbound\openclaw-staged-f2893356-35d7-473f-96dc-b11b1b14295c` — 10 imagem/legenda
- `media\inbound\openclaw-staged-ff51d80a-edf2-4e8b-93ac-3a8ca4b4dbaa` — 1 áudio
- `producao\_teste\2026-11-16` — 7 imagem/legenda
- `producao\_teste\2026-11-16\fotos` — 1 imagem/legenda
- `producao\_teste\2026-11-20\carrossel-engaja-seu-cliente-procura-seu-servico-no-googl` — 7 imagem/legenda, 1 vídeo, 1 áudio
- `producao\_teste\2026-11-20\carrossel-engaja-seu-cliente-procura-seu-servico-no-googl\fotos` — 1 imagem/legenda
- `producao\_teste\2026-11-20\carrossel-engaja-seu-cliente-procura-sua-empresa-no-googl\fotos` — 1 imagem/legenda
- `producao\_teste\2026-11-20\carrossel-engaja-voce-ainda-esta-esperando-o-cliente-vir-v2` — 7 imagem/legenda, 1 vídeo, 1 áudio
- `producao\_teste\2026-11-20\carrossel-engaja-voce-ainda-esta-esperando-o-cliente-vir-v2\fotos` — 1 imagem/legenda
- `producao\_teste\2026-11-20\carrossel-engaja-voce-ainda-esta-esperando-o-cliente-vir\fotos` — 1 imagem/legenda
- `producao\_teste\2026-11-20\carrossel-smart-notebook-nao-liga-testes-rapidos-antes-d` — 5 imagem/legenda, 1 vídeo, 1 áudio
- `producao\_teste\2026-11-20\carrossel-smart-notebook-nao-liga-testes-rapidos-antes-d\fotos` — 1 imagem/legenda
- `producao\_teste\fabrica-engaja` — 2 imagem/legenda
- `producao\_teste\fabrica-smart` — 2 imagem/legenda
- `producao\videos\roteiros\wo-01-quatro-acordes` — 1 imagem/legenda, 1 vídeo
- `producao\videos\roteiros\wo-01-quatro-acordes\_trabalho` — 1 áudio, 4 vídeo


### Ignorados na listagem (código de terceiros, caches e ambientes)

- `_ferramentas\_uv-cache` — 31067 arquivos
- `_repos\remotion` — 14783 arquivos
- `_repos\open-interpreter` — 8721 arquivos
- `_repos\server` — 8697 arquivos
- `_repos\Stirling-PDF` — 8652 arquivos
- `_repos\anytype-ts` — 7108 arquivos
- `_repos\raea` — 6207 arquivos
- `_repos\anthropic-cybersecurity-skills` — 4532 arquivos
- `_repos\cline` — 4470 arquivos
- `_repos\codebase-memory-mcp` — 3721 arquivos
- `_repos\openviking` — 3487 arquivos
- `_repos\continue` — 3058 arquivos
- `_repos\OpenDevin` — 2897 arquivos
- `_repos\scientific-agent-skills` — 2446 arquivos
- `_ferramentas\_uv-python` — 2313 arquivos
- `_repos\OpenMontage` — 2285 arquivos
- `_repos\notebooklm-py` — 2227 arquivos
- `_repos\AdGuardHome` — 1908 arquivos
- `_repos\graphify` — 1264 arquivos
- `_repos\claude-task-master` — 1254 arquivos
- `_repos\Graft` — 1081 arquivos
- `_repos\syncthing` — 945 arquivos
- `_repos\claude-code-router` — 895 arquivos
- `_repos\claude-quickstarts` — 767 arquivos
- `_repos\aider` — 691 arquivos
- (total ignorado: 129764 arquivos)