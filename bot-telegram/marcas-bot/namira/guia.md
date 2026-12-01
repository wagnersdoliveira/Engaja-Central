# Na Mira de Campinas (namira): guia da marca

Levantado em 21/10/2026 só com leitura de arquivos locais. Legenda: **[fato]** = está em arquivo ou foi medido; **(inferido)** = dedução; **não encontrado** = não há registro.
Fonte principal: `/Users/OmniRoute/Na Mira de Campinas/` (artes de 29/10 a 21/11/2025). O zip `Na-Mira-de-Campinas-kit.zip` é idêntico à pasta `na-mira-de-campinas-kit/` (conferido com diff numa pasta temporária).
**Atenção:** o kit de 18/10/2026 (azul-noite #08131F + amarelo #FFD447, Arial) se declara "proposta inicial, não uma identidade oficial". **Não foi publicado** (RESUMO-EXECUTIVO.md de 19/10/2026 ainda lista "Publicar carrossel" como próximo passo). A identidade **já publicada** é a azul royal de 2025, descrita abaixo.

## 1. Resumo do perfil
- Instagram: **@namiradecampinas** [fato: escrito na arte `Noticia 1.png` e no vídeo `Cidade rodando na mira de acampinas.mp4`].
- Proposta: "Sua nova página de noticias de campinas e região. siga nosso perfil e fique bem informado." [fato: arte de lançamento].
- Fato fixo da marca: notícia SEMPRE com fonte, link e data; NUNCA boato nem informação sem fonte.
- Público: morador de Campinas e região que quer notícia local confiável (inferido).
- Editorias: notícias locais de Campinas, como prefeitura, comércio e cidade (inferido pelas fotos de acervo `Prefeitura.jpeg`, `Comercio de Campinas.jpeg`, `Campinas.jpg`, catedral e cemitérios). O kit 2026 sugere política, serviços públicos e decisões, mas é só proposta.
- Também existe um canal no YouTube "Na Mira de Campinas", administrado por wagnervocal41@gmail.com [fato: `/Users/OmniRoute/Wagner Oliveira/Integracoes_Automacao_Redes_Sociais.md`].

## 2. Cores (medidas com cores.py + amostragem de pixel)
| Hex | Papel | Origem |
|---|---|---|
| `#004AAD` | Azul royal principal: anel do selo, caixas "Notícias" e "Na Mira de Campinas", caixa "Novidade" | `Na Mira de campinas PNG.png` (40%), `Notícias Diárias…png` (46%), `Noticia 1.png` (pixel) |
| `#1800AD` / `#1B0AAE` | Azul-violeta: barra vertical do selo e faixa inferior do story | selo `Imagem do WhatsApp…10.15.54` (pixel), `Design sem nome (3).png` (89%) |
| `#FFFFFF` | Fundo da faixa de texto e anel interno do selo; texto sobre o azul | `Noticia 1.png` (pixel) |
| `#F7F7F7` | Fundo cinza-claro do selo e do ícone | selo (79%), `Design sem nome.png` (58%) |
| `#000000` (degradê transparente → preto) | Base dos stories, para dar leitura sobre a foto | `Na Mira de campinas PNG.png` / `Notícias Diárias…png` (alpha medido) |
| `#122052` | Fundo azul-marinho do template de vídeo "Últimas Notícias" | miniatura de `Blue And Red Modern Breaking News…mp4` (pixel) |
| `#BB0017` / `#B92428` | Vermelho das faixas "Últimas" e "NA MIRA DE CAMPINAS" (só no template de vídeo) | mesma miniatura (pixel) |
| `#121A20` / `#E2E5E6` | Escuro e claro da foto-base (céu e cidade) | `Noticia 1.png` (cores.py) |
Paleta geral das artes publicadas (cores.py --geral): `#1B0AAE 18% · #F7F7F7 16% · #004AAD 13% · #000000 8%`.

## 3. Tipografia
Nenhum arquivo traz nome de fonte, porque as artes são PNG/JPG exportadas do Canva (os nomes "Design sem nome" e "Notícias Diárias Post Feed…" são padrão do Canva; inferido). Os SVGs do kit usam Arial, mas o kit não é oficial. Comparação visual (inferido):
- Títulos ("NOTICIAS", "Novidade") e "Na Mira de Campinas" nos stories: **Montserrat** (Bold/ExtraBold nos títulos, Regular na faixa) → no gerador: `Montserrat-Variable.ttf`.
- Texto e selo ("NA MIRA DE CAMPINAS" vertical, "Leia a legenda", "Notícias"): parece **Open Sans** (SemiBold/Bold/Regular), que **não está** na pasta fonts → a mais parecida é `DMSans-Variable.ttf`.
- Logotipo "na mira de CAMPINAS": fonte de **máquina de escrever desgastada** (estilo "Special Elite"/typewriter; nome original não encontrado). Não há equivalente na pasta fonts. Use sempre a imagem do logo, nunca recrie o logotipo.

## 4. Logo (copiados para `logo/`)
- `namira-selo-vertical-fundo-claro.jpg` (900×1600): selo principal, com a mira (anel #004AAD, centro em degradê preto→violeta), barra vertical #1800AD com "NA MIRA DE CAMPINAS" e o avatar redondo na base. Fundo #F7F7F7 (sem transparência).
- `namira-icone-mira-fundo-claro.png` (1080×1350): só a mira.
- `namira-avatar-perfil-150.jpg` (nome no padrão de CDN do Instagram/Facebook) e `namira-avatar-perfil-288.jpg` (baixado de googleusercontent): **foto de perfil**, com foto aérea de Campinas (Lagoa do Taquaral, inferido) e o logotipo typewriter.
- `namira-logotipo-sobre-foto-1600.jpg` (1600×1131): logotipo grande sobre a foto aérea (capa/banner).
- Claro/escuro: o mesmo selo é usado nos dois casos. Sobre foto escura (`Noticia 1.png`) e sobre frame claro (stories) ele aparece recortado. **Não há arquivo de selo com fundo transparente** (só embutido nos frames `Na Mira de campinas PNG.png` e `Design sem nome (3).png`).
- Posição e tamanho [fato, medido]: story 1080×1920 → **canto superior esquerdo**, x≈75–240, y≈270–555 (≈15% da largura). Feed `Noticia 1` → canto superior esquerdo, ≈24% da largura. Story `Design sem nome (3)` → versão horizontal em "pílula" (mira + "NA MIRA DE CAMPINAS"), centralizada logo acima da faixa inferior (≈28% da largura).

## 5. Layouts e formatos
- **Card de notícia/feed** (`Noticia 1.png`, 698×843, cerca de 4:5): foto de Campinas em tela cheia; selo no alto à esquerda; caixa azul "NOTICIAS" (Montserrat Bold, branco) à direita; logotipo no centro; caixa azul "Novidade" com **cantoneira branca (colchete)** no canto superior direito; faixa branca com texto escuro; caixa "Leia mais na legenda" embaixo à direita; @namiradecampinas no rodapé.
- **Story/moldura** (1080×1920, transparente em cima): selo no alto à esquerda, etiqueta "Notícias" (#004AAD) à direita, degradê para o preto embaixo, faixa #004AAD "Na Mira de Campinas" + aba "Leia a legenda". Há 2 variações (caixa central ou faixa de ponta a ponta). Outra variação: `Design sem nome (3).png` (900×1600, faixa #1B0AAE e selo em pílula).
- **Reels/vídeo**: (a) template "Últimas Notícias" (1080×1920, 61 s, marinho + vermelho, globo ao fundo, faixa "NA MIRA DE CAMPINAS"); (b) vinheta da cidade com o logotipo (`Video Na mira de Campinas.mp4` e versão vertical `Cidade rodando…`, 6 s, com "Novidade" e @). Vídeos `grok-video-*` e `Grok jornalista.mp4` são de IA (6 s), e o relatório de 19/10/2026 diz "nunca usados em produção".

## 6. Estilo de foto
Fotos reais de Campinas, de preferência aéreas com céu dramático/pôr do sol e muito verde (fato: avatar, logotipo, Noticia 1). O acervo local tem fotos de catedral, prefeitura, comércio e cemitérios. As fotos de "apresentador de notícias" são de banco de imagem (inferido pelo nome). Nunca use foto ilustrativa como se fosse registro do fato; se for ilustrativa, identifique como tal.

## 7. Tom das legendas
Nenhuma legenda publicada foi encontrada (o scheduler.db não tem conta nem post da namira). Trechos reais das artes:
- "Sua nova página de noticias de campinas e região. siga nosso perfil e fique bem informado."
- "Leia mais na legenda" / "Leia a legenda"
Tom (inferido): direto, informativo, próximo, sem sensacionalismo. Corrija a acentuação ("notícias", "Campinas") ao reaproveitar: a arte original veio sem acento.

## 8. Editorias e séries recorrentes
Fato: etiqueta fixa **"Notícias"** e o selo "Novidade" (lançamento). O template de vídeo usa **"Últimas Notícias"**. Séries como Plantão, Atualização, O que sabemos, Entenda, Checagem e Resumo do dia aparecem **só no kit 2026 (proposta, não publicada)**.

## 9. Padrão de crédito de fonte
Não há padrão publicado: as artes mandam para a legenda ("Leia a legenda"). Regra da marca para aplicar: na **legenda**, informe `Fonte: <órgão/veículo> · <link> · <data DD/MM/AAAA>`. No **card**, quando couber, ponha "Fonte: X · DD/MM" no rodapé (o modelo do kit 2026 usa "FONTE: […]" e "PUBLICADO/ATUALIZADO: [DD/MM, HH:MM]"; é proposta).

## 10. CTA padrão
"Leia mais na legenda" / "Leia a legenda" (card/story) e "siga nosso perfil e fique bem informado" [fato].

## 11. Dias e horários
Não encontrado (nenhum agendamento ou registro de horário da namira). Veja calendario.md.

## 12. Nunca fazer
- Publicar boato, print ou vídeo sem origem, ou notícia sem fonte, link e data.
- Recriar o logotipo em outra fonte; distorcer ou recolorir o selo.
- Usar a paleta do kit 2026 (#08131F/#FFD447) como se fosse oficial.
- Usar vídeo de IA (Grok) ou foto de banco como registro real sem avisar.
- Usar o vermelho para dar falsa urgência.
- Apagar ou corrigir em silêncio: corrija com nota visível.

## 13. Checklist antes de entregar
- [ ] Tenho a **fonte** original (órgão, documento ou veículo) e ela está nomeada?
- [ ] O **link** da fonte está na legenda e abre?
- [ ] A **data** do fato/publicação está na legenda (e no card, se couber)?
- [ ] O título diz só o que a fonte sustenta (sem adjetivo, sem conclusão)?
- [ ] Separei fato de declaração ou opinião?
- [ ] Selo no alto à esquerda, azul #004AAD, etiqueta "Notícias", CTA "Leia a legenda"?
- [ ] @namiradecampinas visível quando o formato pede?
- [ ] Foto real e com direito de uso; se for ilustrativa, está identificada?
- [ ] Acentuação revisada ("Notícias", "Campinas")?
- [ ] Legível no celular?

> **Ajuste 21/10/2026 (Claude):** criado `logo/namira-icone-mira-transparente.png` (fundo #F7F7F7 recortado do ícone original) e usado nos cards. Estilo padrão do gerador = **claro** (fundo #F7F7F7, título #121A20, destaque #004AAD), que é o predominante nas artes publicadas. Pendência: selo vertical completo em PNG transparente (exportar do Canva).
