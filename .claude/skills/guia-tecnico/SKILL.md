---
name: guia-tecnico
description: Cria Reels/Shorts verticais (1080x1920) explicativos da Smart Care em 2 estilos — "guia" (escuro, circuito, PASSO 1/2/3, peças estilo chip) e "claro" (estilo "4 pegadinhas do notebook": fundo claro, cartões com contorno, carimbos, legenda karaokê). Use quando o Wagner pedir vídeo explicativo da Smart Care, "estilo guia", "estilo pegadinhas", "igual ao do notebook" ou vídeo sobre hardware/PC/notebook.
---

# Vídeos explicativos — Smart Care (2 estilos)

Gerador local em `E:\Engaja-Central\_ferramentas\guia-tecnico\`. Você escreve um **roteiro.json** e roda o gerador.
Ele narra (voz neural grátis ou voz clonada do Wagner), sincroniza legenda e animações com as palavras, aplica trilha e exporta MP4.

| `"estilo"` | Visual | Quando usar |
|---|---|---|
| `"guia"` (padrão) | fundo azul-marinho com circuito, título condensado, "PASSO N" + barra, peças estilo chip | comparações técnicas, "qual é melhor", passo a passo |
| `"claro"` | fundo claro pontilhado, cartões brancos com contorno e sombra, selo grande + "PEGADINHA 1 DE 4", carimbos, karaokê | anúncios/ofertas, "pegadinhas", checklists de compra |

Exemplos testados: `exemplos\sc-guia-ssd-ou-hd.json` (guia) e `exemplos\sc-claro-ficha-notebook.json` (claro).

## Regra editorial (pedido do Wagner, 27/11/2026)
- **Vídeos explicativos e mais longos:** 7–12 cenas, **250–450 palavras (~1min30 a 3 min)**. Explique o porquê, dê exemplo concreto, compare, resuma.
- **CTA não é obrigatório.** Na maioria dos vídeos, termine com uma cena de **resumo** (checklist ou cards) e, no máximo, uma frase leve ("se ajudou, salva"). Use a cena `cta` (WhatsApp/Salva/Envia) só em 1 de cada 3 vídeos ou quando o Wagner pedir.
- Gancho forte na 1ª cena (anúncio, comparação surpreendente, mito).

## Fluxo
1. **Fatos primeiro.** Números (velocidades, gerações, núcleos, preços) só com fonte confiável. Nada inventado. Smart Care não conserta celular.
2. **Roteiro** em `E:\Engaja-Central\producao\videos\roteiros\<slug>.json` (UTF-8), copiando um exemplo.
3. **Prévia:** `py E:\Engaja-Central\_ferramentas\guia-tecnico\gerar.py <roteiro.json> --previa` → abra `<slug>-previa.png`.
4. **Vídeo:** mesmo comando sem `--previa` (voz neural). Voz do Wagner: `--voz wagner` (~2 min por cena; rode em segundo plano).
   Saída: `E:\Engaja-Central\producao\videos\guia\<slug>\<slug>.mp4` (nunca sobrescreve: cria -v2, -v3).
5. `aviso: palavra "X" não encontrada` → troque o `na_palavra` por uma palavra que existe na narração daquela cena.
6. Entregue o caminho + legenda (gancho, 3 linhas de valor, hashtags locais; WhatsApp (19) 98182-1478 só quando fizer sentido). O Wagner aprova antes de postar.

## Campos do roteiro
Topo: `"estilo"`, `"legenda": "karaoke"` (palavra atual destacada; recomendado no claro), `"rotulo_passo"` ("Passo" ou "Pegadinha"), `"voz"`, `"handle"`, `"palavras_por_legenda"` (padrão 3).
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
- Identidade Smart Care: azul-marinho, turquesa, logo oficial (já nos modelos), @smartcare.campinas.
- O estilo "guia" foi inspirado num Reels de outro criador: nunca copie textos, nomes ou @ dele; conteúdo sempre próprio.
- Voz sintética ou clonada: marcar o post como conteúdo feito com IA.
