# Smart Care Campinas — guia de identidade (levantado em 21/10/2026)

Fontes lidas: `/Users/OmniRoute/Smart Care/` (Catálogo, 2026-10-16, Posts Instagram, blog, docs .md, cards .html), marcas d'água em `/Users/OmniRoute/Marcas-dagua-redes-sociais/smart-care/`, `scheduler.db` (só leitura). "(inferido)" = dedução minha; "não encontrado" = não achei em arquivo.

## 1. Resumo da marca
- **Nome / perfil:** Smart Care Campinas — @smartcare.campinas (em todas as artes e legendas). Assinatura: "Seu computador em boas mãos!" (logo: "SEU COMPUTADOR EM BOAS MÃOS").
- **Serviços reais** (`copilot-instructions.md`, `SMART_CARE_DOCUMENTACAO.md`, legendas da Leva 2): suporte remoto e diagnóstico; formatação e reinstalação de sistema; otimização de PC lento; instalação/configuração de softwares; atualizações e segurança; remoção de vírus/malware; backup e proteção de arquivos. Computadores, notebooks e Mac (Windows, macOS, Linux). Atendimento presencial/em domicílio em Campinas e região "quando for necessário".
- **Card de 21/10** (`card-condominio-logo-colorida.html`) também lista: instalação de impressoras e redes Wi-Fi/roteadores. Esses dois serviços não aparecem nos documentos da marca (ver Pendências).
- **NÃO faz conserto de celular.** Os documentos dizem que não atende celular, tablet nem smartphone.
- **Público:** usuários domésticos e estudantes, autônomos, pequenas empresas sem equipe de TI (docs). O cronograma de 20/10 e o scheduler puxam para PMEs/escritórios.
- **Região:** Campinas, SP, e região.

## 2. Cores (medidas com `cores.py --n 6` nas artes finais + valores dos SVG/HTML)
| Hex | Papel | Origem |
|---|---|---|
| `#0D1A2C` | fundo principal (azul-marinho) | medido Leva 2 (`2026-10-16/Posts - Leva 2/*.jpg`); igual ao `#0d1b2e` do SMART_CARE_DOCUMENTACAO |
| `#0E1627` / `#101729` | fundo escuro das artes com foto (overlay) | medido `Artes com fotos/*.png` (paleta geral) / `#101729` é o stroke dos SVG |
| `#FFFFFF` | títulos | SVG 16-10 e HTML do card |
| `#D0D9E7` / `#E0E6EF` | texto de apoio | SVG 16-10 (fill) |
| `#18D0E0` → `#00C8B0` | destaque ciano/turquesa (palavra do título, ícones de check, faixa do CTA em degradê) | medido em pixels saturados: Leva 2 capa e Leva 3 Dia 07 |
| `#3BB8A6` / `#4BC3B1` | destaque turquesa da série com fotos (pílula, 2ª linha do título, WhatsApp) | SVG 16-10 (47 e 17 ocorrências); `#3BB8A6` também está no copilot-instructions |
| `#00E5FF` | destaque do card de 21/10 | CSS `card-condominio*.html` |
| `#122B4E` / `#04B1A5` | azul da engrenagem / turquesa do wordmark do logo | medido no logo transparente colorido |
| `#2E3156` | azul-marinho "oficial" segundo o copilot-instructions | só no documento, **não aparece medido nas artes** |
Em resumo: fundo azul-marinho bem escuro, títulos brancos, uma palavra em turquesa/ciano, texto cinza-azulado claro. As peças conhecidas não usam fundo claro, exceto o logo horizontal antigo (`#F5F5F5`, segundo o doc).

## 3. Tipografia
- **Leva 2 e Leva 3 (as mais recentes e completas):** sans geométrica bold, com palavras em minúsculas e maiúsculas, que parece **Poppins** Bold/SemiBold (inferido: não achei o arquivo-fonte do gerador). Fonte do gerador: `Poppins-Bold.ttf` e `Poppins-SemiBold.ttf`, com `Poppins-Regular.ttf` no texto.
- **Artes com fotos 16-10 (SVG):** `font-family="Arial, sans-serif"`, título bold de 78/67 px em CAIXA ALTA. Não há Arial na pasta fonts; a mais próxima é DMSans ou Montserrat (inferido).
- **Card 21/10 (HTML):** `-apple-system, Segoe UI, Roboto…` (fonte do sistema, SF Pro), peso 800.
- **Wordmark do logo:** fonte condensada em bloco. A mais parecida da pasta é **Oswald** (inferido). Use só no logo, nunca em texto.
- **Proposta:** títulos em Poppins-Bold; textos em Poppins-Regular; vídeo em Poppins-Bold. O preset atual (Montserrat ExtraBold) não aparece em nenhuma peça.

## 4. Logo
- Arquivos oficiais transparentes, copiados para `logo/`: `smartcare-logo-colorido.png` (engrenagem azul `#122B4E` + notebook e wordmark turquesa) e `smartcare-logo-branco.png` (todo branco). Os dois têm 1226×446 px.
- **Fundo escuro → logo BRANCO.** A engrenagem azul do colorido some no fundo escuro (contraste 1,23:1 contra `#0D1A2C`, medido). O card de 21/10 usou o colorido no escuro e a engrenagem ficou apagada.
- **Fundo claro → logo COLORIDO** (engrenagem com contraste de 13:1 sobre `#F5F5F5`).
- **Posição e tamanho (marcas d'água oficiais):** canto superior esquerdo. Feed 1080×1080: x=68, y=84, ~252 px de largura (~23%). Stories 1080×1920: x=68, y=195, ~291 px. Vídeo 1920×1080: x=85, y=77, ~319 px.
- Nas Levas 2/3 e nas artes de 16-10 aparece outro padrão: selo circular pequeno no rodapé esquerdo, com @smartcare.campinas e "CAMPINAS E REGIÃO". À direita do rodapé ficam "WHATSAPP" e o número.
- Não usar `logo-nova-circular-*.jpg` nem PNGs antigos: o símbolo antigo traz um celular e o slogan "Seu celular em boas mãos".

## 5. Layouts e formatos
- Feed **4:5 (1080×1350)** nas Levas 2/3 e nas artes de 16-10; **9:16 (1080×1920)** para Reels/Story (Leva 3). O card de 21/10 é 1:1 (1080×1080).
- **Modelo "lista de serviços"** (Leva 2/3): pílula com contorno turquesa ("NOSSO SERVIÇO", "SMART CARE · CAMPINAS"), título de 2 linhas com a palavra-chave em ciano, subtítulo cinza, cartões arredondados com ícone de check, faixa de CTA em degradê turquesa→ciano e rodapé de marca.
- **Modelo "foto + gancho"** (16-10): foto escura em tela cheia, barra vertical turquesa + pílula no topo, título CAIXA ALTA branco/turquesa, 2–3 linhas de apoio, linhas finas de circuito e o mesmo rodapé de marca. Carrossel numerado "01 / 05".
- Peças com fundo de circuito e brilho ciano sutil (docs: "textura de circuito aceita").

## 6. Estilo de foto
Fotos de banco (Freepik) em clima noturno e tecnológico: pessoa de costas ou de perfil diante de telas, teclado, servidores. Recebem tratamento escuro, azulado, para o texto ter contraste (LEIA-ME 16-10). A estratégia pede fotos reais do técnico trabalhando, mas **nenhuma foto real foi encontrada** (os "fotos reais" do cronograma são as artes de banco de 16-10).

## 7. Tom das legendas
Profissional, direto, didático e humano. O texto parte de uma situação real, explica a causa, dá um passo prático e convida para o WhatsApp, sem prometer resultado. Poucos emojis (só 📲). Trechos reais:
- "Computador lento nem sempre significa que ele está velho demais." (Leva 2, 01)
- "Nem sempre trocar é a única saída, e nem sempre insistir no conserto compensa." (Leva 3, Dia 06)
- "Na Smart Care, o acesso remoto só acontece quando você entra em contato com a gente e autoriza." (Leva 3, Dia 03)
Estrutura: gancho → lista com • ou 1. 2. 3. → dica ou ressalva → pergunta/CTA → bloco de contato → 8–10 hashtags locais (#InformaticaCampinas #SuporteTecnicoCampinas #Campinas #SmartCare).

## 8. Séries e temas recorrentes
- **Leva 2** (7 posts): capa de serviços, computador lento, backup 3-2-1, sinais de malware, como funciona o suporte remoto, atalhos do Windows, formatação do jeito certo.
- **Leva 3 "Dores de informática"** (16–22/10, 1 por dia): notebook esquentando, atualização na pior hora, golpe do falso suporte, programa não abre, mesma senha em tudo, consertar ou trocar, trabalho parado.
- **Artes com fotos 16-10:** computador lento, backup, programa não abre, carrossel "esquenta muito?" (5 slides), institucional com slogan.
- **Pilares da estratégia de 19/10:** educativo 2x, dor, bastidor, opinião, oferta. **Blog** (17–18/10): winget, PowerShell, disco cheio, Wi-Fi sem internet.

## 9. CTA padrão
"Chame no WhatsApp e explique o problema." + bloco:
`📲 WhatsApp: (19) 98182-1478` · `@smartcare.campinas · Campinas e região` · `Smart Care — Seu computador em boas mãos!`
**Confirmado pelo Wagner (22/10/2026): o WhatsApp oficial da Smart Care é (19) 98182-1478.** Não usar (19) 99794-1418 (número pessoal, aparece em artes antigas) nem (19) 98418-8551 (desatualizado).

## 10. Dias e horários
- **Cronograma oficial (20/10):** só manhã até 07:20 ou horário comercial de 10:00 a 17:00. Exemplos: 07:00, 07:10, 07:15, 10:30, 14:00. Postar no Instagram com cross-post para a página do Facebook.
- **Leva 3:** 1 post por dia, inclusive sábado e domingo (horário não encontrado).
- **Estratégia (19/10):** 5x/semana, de seg a sex, às 11h30. Ela é anterior ao cronograma e conflita com a janela de horários dele, então vale o cronograma.

## 11. Nunca fazer
- **Oferecer conserto, troca de tela ou acessório de celular, tablet ou smartphone**, nem "achadinhos" de carregador ou power bank.
- Usar a palavra "condomínio" ou restringir o atendimento a um tipo de moradia (regra do copilot-instructions; o card de 21/10 quebra essa regra).
- Inventar preço, prazo ("analisa em 2 horas"), garantia, depoimento, estatística ("até 50%"), endereço, horário de atendimento ou certificação.
- Dizer "a mais barata/rápida/melhor"; usar urgência artificial ou excesso de emoji.
- Usar o logo colorido sobre fundo escuro, o logo antigo com celular ou o número (19) 98418-8551.
- Mandar "clicar no link da bio" enquanto a bio aponta para "achadinhos" (checklist da Leva 2).
- Incentivar formatação sem avisar do backup.

## 12. Pendências para o Wagner
1. **Bio do Instagram ainda fala em celulares.** Corrigir para computadores/notebooks/Mac. O link da bio aponta para `wagnersdoliveira.github.io/achadinhos` e o checklist pede trocar por wa.me.
2. **Qual WhatsApp é o oficial?** O 98182-1478 aparece no card de 21/10 e no blog; o 99794-1418 está em todas as artes prontas e nas legendas. Confirmar e atualizar o que estiver errado.
3. **Scheduler:** os posts Smart Care 22, 23 e 24 estão na conta **"Engaja Empresas" (@engajaempresas)**, a única cadastrada, com a imagem-placeholder `python.png`. O post 22 aparece como PUBLICADO em 21/10 (media_id 18113087894151334). Provavelmente saiu no perfil errado com a imagem errada (inferido). Os posts 23 (22/10 07:15) e 24 (23/10 14:00) seguem agendados.
4. Handle: o `CONFIGURACAO_CROSS_POSTING.md` usa "@smartcarecampinas"; as artes usam "@smartcare.campinas".
5. Card "condomínio" (21/10): ele quebra a regra de não usar "condomínio" e inclui impressoras e Wi-Fi. Confirmar se esses serviços são oferecidos.
6. 26 posts antigos de celular/achadinhos para arquivar (`Posts - Leva 2/checklist-arquivar-instagram.md`). Status não encontrado.
7. Não há registro de quais posts das Levas 2/3 e de 16-10 já foram publicados de fato.
8. O símbolo da logo antiga tinha celular. O logo transparente atual já mostra um notebook (ok).

## 13. Checklist antes de entregar
- [ ] Assunto é computador/notebook/Mac, sem celular e sem "condomínio".
- [ ] Fundo azul-marinho, título branco + 1 palavra em turquesa/ciano, Poppins.
- [ ] Logo branco no escuro (ou colorido no claro), canto superior esquerdo ou selo no rodapé.
- [ ] Rodapé com @smartcare.campinas · Campinas e região · WhatsApp (número confirmado).
- [ ] Legenda: gancho → lista → dica/ressalva → CTA WhatsApp → assinatura → 8–10 hashtags locais.
- [ ] Nada inventado (preço, prazo, garantia, estatística); "a viabilidade depende de avaliação".
- [ ] Formato 4:5 para o feed e 9:16 para Reels/Story; horário até 07:20 ou entre 10:00 e 17:00.
- [ ] Registrar em `historico.md` › Registro de entregas do Continue.
