---
name: guia-tecnico
description: ÚNICO formato validado para QUALQUER vídeo, Reels, Shorts ou TikTok da Smart Care e da Engaja Empresas (1080x1920, explicativo, 2 estilos "guia" escuro e "claro" com cartões). Use sempre que o Wagner pedir vídeo/reels/shorts da Smart Care ou do Engaja — nunca use desenho animado (Explicado em Desenho) nem MoneyPrinterTurbo para essas duas marcas.
---

# Vídeos da Smart Care e da Engaja Empresas — formato validado (2 estilos)

> **Regra do Wagner (27/11/2026):** vídeo da Smart Care ou do Engaja NUNCA sai no estilo "Explicado em Desenho" (bonecos, gerador desenho-animado) nem pelo MoneyPrinterTurbo. Sempre este gerador, com `"marca"` no roteiro. O desenho animado é só para Explicado em Desenho, Historinhas da Arca e curiosidades.

Gerador local em `E:\Engaja-Central\_ferramentas\guia-tecnico\`. Você escreve um **roteiro.json** e roda o gerador.
Ele narra (voz neural grátis ou voz clonada do Wagner), sincroniza legenda e animações com as palavras, aplica trilha e exporta MP4.

| `"estilo"` | Visual | Quando usar |
|---|---|---|
| `"guia"` (padrão) | fundo azul-marinho com circuito, título condensado, "PASSO N" + barra, peças estilo chip | comparações técnicas, "qual é melhor", passo a passo |
| `"claro"` | fundo claro pontilhado, cartões brancos com contorno e sombra, selo grande + "PEGADINHA 1 DE 4", carimbos, karaokê | anúncios/ofertas, "pegadinhas", checklists de compra |

`"marca"` é obrigatório. **As duas marcas têm formatos DIFERENTES (pedido do Wagner, 27/11/2026):**

| Marca | Estilos | Cara do vídeo |
|---|---|---|
| `"smartcare"` | `"guia"` (padrão) ou `"claro"` | laboratório técnico: circuito, peças estilo chip, PASSO 1/2/3, letra condensada, turquesa |
| `"engaja"` | só `"diagnostico"` (automático) | consultoria: celular com perfil do Instagram, antes × depois, frase do cliente entre aspas, números grandes 01/02, Inter, violeta, legenda em caixa |

Tipos de visual por estilo (o check reprova tipo errado):
- guia: componentes, barras, comparacao, cards, lista, checklist, nota, cta
- claro: anuncio, pecas, componentes, barras, comparacao, cards, checklist, nota, cta
- diagnostico (Engaja): `perfil` (`usuario`, `categoria`, itens = linhas da bio com `cor` ok/no e `marca` = etiqueta), `antes_depois` (2 itens: antes, depois), `aspas` (`texto`, `autor`), `numero` (`valor`, `texto`, `fonte` obrigatória), cards, lista, checklist, comparacao, barras, cta
Engaja: títulos em frase normal (não caixa alta), com `*palavra*` de destaque. Use `perfil` ou `antes_depois` em pelo menos 2 cenas — é o que diferencia o Engaja.

Exemplos testados: `exemplos\sc-guia-ssd-ou-hd.json` (Smart Care, guia), `exemplos\sc-claro-ficha-notebook.json` (Smart Care, claro), `exemplos\seo-na-bio-identidade-nichada.json` (Engaja, diagnostico).
Engaja: o conteúdo segue a regra editorial da marca (diagnóstico de negócio, Dor/Solução/Decisão), não dica genérica de marketing.

## Regra editorial (pedido do Wagner, 27/11/2026)
- **Vídeos explicativos e mais longos:** 7–12 cenas, **250–450 palavras (~1min30 a 3 min)**. Explique o porquê, dê exemplo concreto, compare, resuma.
- **CTA não é obrigatório.** Na maioria dos vídeos, termine com uma cena de **resumo** (checklist ou cards) e, no máximo, uma frase leve ("se ajudou, salva"). Use a cena `cta` (WhatsApp/Salva/Envia) só em 1 de cada 3 vídeos ou quando o Wagner pedir.
- Gancho forte na 1ª cena (anúncio, comparação surpreendente, mito).

## Fluxo
1. **Fatos primeiro.** Números (velocidades, gerações, núcleos, preços) só com fonte confiável. Nada inventado. Smart Care não conserta celular.
2. **Roteiro** em `E:\Engaja-Central\producao\videos\roteiros\<slug>.json` (UTF-8), copiando um exemplo.
3. **Prévia (rápida, até 30 s):** `E:\Engaja-Central\_ferramentas\guia-tecnico\gerar.cmd <roteiro.json> --previa` → abra `<slug>-previa.png` e confira cada cena.
4. **Vídeo final — SEMPRE em segundo plano** (leva de 1 a 5 min; com voz do Wagner, 20+ min), para o terminal não estourar o tempo:
   `powershell -ExecutionPolicy Bypass -File E:\Engaja-Central\_ferramentas\guia-tecnico\gerar-fundo.ps1 -Roteiro <roteiro.json>` (voz do Wagner: acrescente `-VozWagner`).
   Acompanhe com o `Get-Content ... -Tail 15` que o script imprime, a cada 1 minuto, até aparecer "APROVADO NO CHECK", "REPROVADO NO CHECK" ou "ERRO".
   Funciona igual no terminal PowerShell e no Bash do VS Code (o `.cmd` chama o Python certo: `C:\WINDOWS\py.exe`). Não use `python` solto nem outro gerador.
   Saída: `E:\Engaja-Central\producao\videos\guia\<slug>\<slug>.mp4` (nunca sobrescreve: cria -v2, -v3).
   Ao final o gerador imprime o **check de qualidade** e salva `<slug>-relatorio.txt`: duração 80–200 s, 7–12 cenas, toda animação sincronizada, toda cena com visual. **Só entregue vídeo "APROVADO NO CHECK"**; se reprovar, ajuste o roteiro e gere de novo.
5. `aviso: palavra "X" não encontrada` → troque o `na_palavra` por uma palavra que existe na narração daquela cena.
6. Entregue o caminho + legenda (gancho, 3 linhas de valor, hashtags locais; WhatsApp (19) 98182-1478 só quando fizer sentido). O Wagner aprova antes de postar.

## Campos do roteiro
Topo: `"marca"` (obrigatório), `"estilo"`, `"legenda": "karaoke"` (palavra atual destacada; recomendado no claro), `"rotulo_passo"` ("Passo" ou "Pegadinha"), `"voz"`, `"handle"`, `"palavras_por_legenda"` (padrão 3).
Cena: `narracao` (obrigatório), `titulo`, `passo` (número → cabeçalho de passo), `selo` (claro: texto do selo grande, ex. "i7"), `kicker`/`subtitulo` (guia, cenas sem passo), `destaques` (palavras em cor na legenda, modo não-karaokê), `visual`.
Texto: `*palavra*` destaque, `[ok:x]` verde, `[no:x]` vermelho, `[warn:x]` amarelo, `\n` quebra.
Todo item (e carimbo) aceita `"na_palavra": "X"` → aparece com animação quando a narração diz X.

### Tipos de `visual`
| tipo | estilos | itens / extras |
|---|---|---|
| `componentes` | guia | `marca`, `nome`, `detalhe`, `selo` (PERDE/GANHA), `cor` ok/no |
| `pecas` | claro | `etiqueta` (ano), `nome`, `sub`, `blocos` (0–6 quadradinhos), `total_blocos`, `cor`, `legenda` |
| `anuncio` | claro | `url`, `selo`, `desconto`, `produto`, `avaliacao`, `preco`, `parcelas`; itens = chips `rotulo`/`valor`; `destaque` + `destaque_na_palavra` |
| `barras` | ambos | guia: verticais (`rotulo`, `valor`, `legenda`, `topo`, `pilula`); claro: horizontais (`titulo`; itens `rotulo`, `texto`, `valor` 0–100, `cor`) |
| `comparacao` | ambos | `rotulo`, `numero`, `barra` 0–100, `destaque`, `cor`; guia: `nota` |
| `cards` | ambos | `titulo`, `texto`, `cor` ok/no/warn |
| `checklist` | claro | `titulo`, `texto`; o ✓ entra em `na_palavra` (ótimo para resumo final) |
| `lista` | guia | `texto`, `feito` |
| `nota` | ambos | guia: post-it (`etiqueta`, `linha`, `grande`); claro: aviso (`icone`, `titulo`, `texto`); 1 item `{}` |
| `cta` | ambos | guia: SALVA/ENVIA/caixa; claro: `pergunta` + botões (1º WhatsApp verde, 2º "Salve este vídeo") |
| `carimbos` (extra) | claro | lista `{texto, cor ok/no, na_palavra, y, giro}` carimbados por cima do visual |

## Regras
- Identidade de cada marca já está no gerador (cores, logo oficial, @). Não troque cores nem logo à mão.
- O estilo "guia" foi inspirado num Reels de outro criador: nunca copie textos, nomes ou @ dele; conteúdo sempre próprio.
- Voz sintética ou clonada: marcar o post como conteúdo feito com IA.
