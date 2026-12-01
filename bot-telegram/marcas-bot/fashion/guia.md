# Fashion Store Campinas — guia de identidade (levantado em 21/10/2026)

Fonte: 8 arquivos em `/Users/OmniRoute/Fashion Store/Fashion Store/` (datas de março/2026) + preset `marcas.json` ("fashion", provisório). Busca por *fashion*/*dany*/*boticario* em todo `/Users/OmniRoute` e em `/Users/OmniRoute/logos/`: nada além disso. `scheduler.db`: nenhum post nem conta da Fashion (só @engajaempresas).

## Resumo da marca
- Fashion Store Campinas · @fashion_store_campinas · loja da Dany (Campinas).
- Revenda O Boticário/Eudora + moda íntima. Contato: WhatsApp (19) 97129-8930.
- Pelo preset: vende por Direct, WhatsApp e loja online "Minha Loja" do Boticário; perfil iniciante (≈50 seguidores). Não confirmado em arquivo próprio da loja.
- Visual real: **rosa chiclete** do logo + **creme/terracota** da única arte diagramada (Creme Liz).

## Cores (medidas com cores.py e amostragem de pixel)
| Hex | Papel | Origem |
|---|---|---|
| #F574AC (≈#F975AF no JPEG) | Rosa da marca: disco do logo, destaque | LOGO sem fundo.png (41%) / Logo.jpeg (39%) |
| #FAAEC8 | Rosa claro: anel externo do logo, detalhes | Logo.jpeg / LOGO sem fundo.png |
| #FED6E1 | Rosa bebê: fundo do logo | Logo.jpeg (48%) |
| #FFFFFF | Sacola, coração e nome no logo | Logo.jpeg |
| #FBE7D7 | Fundo creme (peças de autocuidado) | Creme Liz 1.png (65%) |
| #AA4A4A | Terracota: títulos, barra, painel do produto | Creme Liz 1.png |
| #552525 | Marrom escuro (sombra do painel) — papel de texto escuro **(inferido)** | Creme Liz 1.png (4%) |

**Não são cores da loja** (vêm de embalagem/arte de produto): rosa-pêssego do pote Liz (#C39586 e tons do pote, O Boticário); vermelho-vinho do Kiss Me (#81343B, #B6353D, #B4565A, Eudora); rosa do frasco Eudora Instance. A paleta do Kiss Me (para divulgacao.png) é de arte gerada por IA dominada pelo produto — não usar como paleta da loja.
O preset atual (#F7EFEA / #B76E79 / #C9A27E, "rosé e dourado") **não aparece** em nenhuma arte real.

## Tipografia
| Uso | Original (visual) | No gerador (pasta fonts) |
|---|---|---|
| Nome no logo | Sans condensada pesada, estilo Canva (não identificada com certeza) | **Anton-Regular** (mais parecida; Oswald Bold é alternativa) — só para títulos curtos/caixa alta |
| Título da arte Liz ("Cuide da sua pele como") | Poppins Regular (bate visualmente) | **Poppins-Regular** |
| Palavra de ênfase ("ela merece!") | Serifa itálica de alto contraste (provável DM Serif/Playfair) | **PlayfairDisplay-Italic** |
| CTA espaçado ("G A R A N T A  J Á  O  S E U !") | Poppins Regular, caixa alta, tracking largo | **Poppins-Regular** |
| Vídeo/legenda na tela | não encontrado | Poppins-SemiBold (inferido) |
Nas artes de IA (Kiss Me, "Linda & Sexy") há letra cursiva script — fora da pasta fonts; não reproduzir. Nenhum .html/.css/.svg/.json da loja com nome de fonte foi encontrado.

## Logo
- Oficial da loja: selo circular rosa (#F574AC) com anel rosa claro, costura tracejada branca, sacola branca com coração e "Fashion Store / CAMPINAS" em branco.
- Arquivos copiados para `logo/`: `fashion-store-logo-transparente.png` (1440×1440, fundo transparente) e `fashion-store-logo-fundo-rosa.jpeg` (1440×1440, fundo #FED6E1).
- Versão claro/escuro: **só existe uma versão** (disco rosa). Funciona em fundo claro e escuro porque o próprio disco faz o contraste. Use o PNG transparente nos dois.
- Posição em uso: topo centralizado, pequeno (~12% da largura) na arte Liz; canto inferior direito, grande (~40% da largura) no "Linda & Sexy".
- Nunca usar logo O Boticário/Eudora como assinatura. O nome da marca aparece só na embalagem do produto.

## Layouts e formatos (em uso)
- Feed 4:5 1080×1350 (Creme Liz): fundo creme, grade de 3 fotos com cantos arredondados, título em 2 pesos (sans + serifa itálica), barra terracota com 2 pontos acima do título, QR code no rodapé.
- Quadrado 1024×1024 (Criativo do GPT): produto ao centro, fundo rosa com corações, logo grande no canto.
- Vertical 2:3 1024×1536 (Kiss Me, Dia da Mulher): pôster de produto, botão-CTA no rodapé.
- Elemento gráfico do gerador mais próximo: `barra` (barra terracota).

## Estilo de foto
- Perfumaria/cosmético: packshot oficial do produto (fundo branco, ex.: pote Liz, frasco Eudora) combinado com fotos de pele/autocuidado (aparentemente de banco de imagem — inferido).
- Moda íntima: peça real fotografada estendida sobre tecido cinza, luz natural (imagem-do-whatsapp…jpg). Na arte final ela foi recriada sobre fundo rosa por IA.
- Dany em cena: **nenhuma foto encontrada**. O preset pede a Dany aparecendo — pedir material.

## Tom das legendas
Nenhuma legenda publicada foi encontrada (nem .txt/.docx, nem no scheduler). Trechos reais das artes:
- "Cuide da sua pele como ela merece!" · "Garanta já o seu!" (Creme Liz)
- "Ela vai se apaixonar!" · "Me chame no direct!" (Kiss Me)
- "Linda & Sexy — Você mais poderosa" (moda íntima)
Tom (do preset + artes): próximo, feminino, acolhedor, frases curtas com exclamação, chamada direta ao Direct.

## Séries e temas
- Perfumaria/cosméticos (O Boticário, Eudora): autocuidado, presente em data comemorativa (Dia da Mulher). Paleta creme/terracota ou rosa.
- Moda íntima: autoestima/sensualidade ("Linda & Sexy"), fundo rosa da marca.
- Manter as duas linhas em peças separadas (preset). Infantis citados no preset: nenhum material encontrado.

## CTA padrão
"Chame no Direct ou no WhatsApp (19) 97129-8930 — fale com a Dany" (preset/config do Continue). Nas artes: "Me chame no direct!" / "Garanta já o seu!".

## Dias e horários
Não encontrado (nenhum agendamento da Fashion no scheduler.db).

## Nunca fazer
- Inventar preço, estoque, desconto, promoção, prazo, frete, fixação ou depoimento.
- Usar logo/arte oficial do Boticário/Eudora como se fosse da loja; copiar a paleta da embalagem como identidade.
- Publicar arte de IA com erro de texto (o Kiss Me tem "irresstivel") ou sem revisar.
- Misturar perfumaria e moda íntima na mesma peça.
- Usar a paleta rosé/dourado do preset como se fosse oficial.

## Checklist antes de entregar
- [ ] Logo da loja (PNG transparente) presente e legível; nenhum logo de terceiro como assinatura.
- [ ] Cores: #F574AC / #FED6E1 (linha rosa) ou #FBE7D7 / #AA4A4A (linha creme).
- [ ] Máx. 2 fontes: Poppins + Playfair Italic (ou Anton só em título curto).
- [ ] Nenhum preço/estoque/desconto que não foi informado.
- [ ] Ortografia conferida (especialmente texto gerado por IA).
- [ ] CTA com Direct + WhatsApp (19) 97129-8930 e "fale com a Dany".
- [ ] Peça de um nicho só (perfumaria OU moda íntima).
- [ ] Imagem de IA identificada como tal.

## Fotos reais (desde 23/10/2026)
- **Nunca card só de texto.** Posts saem pelo `skills/fashion.py`, no molde da arte "Creme Liz" (creme, blocos de foto arredondados, título Poppins terracota com ênfase em itálico, "GARANTA JÁ O SEU!", logo no topo, WhatsApp no rodapé).
- **Produto:** `fashion.py produtos --busca "<nome>"` baixa a foto oficial da loja da Dany no Minha Loja (`minhaloja.grupoboticario.com.br/loja-fashionstorecampinas`) para `fotos-produtos/` e mostra o preço da página com a data. Sem `--busca`: lista a pronta-entrega.
- **Dany / atendimento / bastidores:** fotos em `fotos-dany/tratadas/` (uso autorizado).
- Preço só o da página da loja, citando a data. Nunca "preço especial", "promoção" ou "desconto" se a página não disser.
