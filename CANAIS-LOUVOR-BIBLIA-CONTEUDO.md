# Canais de louvor, histórias bíblicas e conteúdo — identidade e histórico

> Versão de 30/11/2026. Reúne marca, cores, logo, assunto, formato e agenda de cada canal novo.
> Complementa o `MAPA-ENGAJA-CENTRAL.md` (marcas comerciais, Engaja Central e VS Code).

**Regras que valem para todos:**
- Versículo sempre conferido na fonte (ACF em bibliaonline.com.br/acf), com a referência na tela.
- Conteúdo com voz sintética ou música feita com IA é marcado como conteúdo de IA no YouTube.
- Nada é publicado sem aprovação do Wagner.
- Canais ministeriais não se misturam com PMG, Engaja ou Smart Care.

---

## 1. Vivo para Louvar — canções autorais

| Item | Definição |
|---|---|
| Onde | YouTube **@vivoparalouvar** (ID UCM0aVxHdQZ3SFoL8Xj6Jz0w) |
| O que fala | Canções gospel com letra do Wagner. Louvor e adoração para ouvir, com a letra na tela. |
| Visual | Céu noturno roxo com nascer do sol dourado, raios de luz e onda sonora. Fonte **Lora**. |
| Logo / foto | Monograma **"VL"**. Capa 2560x1440. |
| Arquivos | `producao\Vivo-para-Louvar\marca\` (PC) · músicas no Drive, pasta "Ineditas Wagner" |
| Palavras-chave | louvor, adoração, música gospel, louvores para ouvir, música cristã, louvor e adoração, hinos, worship |
| Configuração | País Brasil · não é conteúdo infantil · conteúdo sintético marcado |
| Descrição padrão | "Letra: Wagner Oliveira. Arranjo e vozes produzidos com IA." |

**Repertório:** Até o Amanhecer · O Templo Está Aberto · Tua Graça Me Basta · Vitória Já É Nossa · Fogo Desce Sobre Mim (falta subir no Drive).

**Agenda (19h):**
| Data | Vídeo |
|---|---|
| 24/11 | Tua Graça Me Basta (longo) |
| 26/11 | Short: Tua Graça |
| 29/11 | Short: O Templo Está Aberto |
| 01/12 | O Templo Está Aberto (longo) |
| 04/12 | Short: Vitória |
| 08/12 | Vitória Já É Nossa (longo) |

**Produção:** `transcrever.py` → `corrigir.py` → `video_letra.py` (via `render.ps1`).

**Ponto de atenção (direitos):** as faixas foram geradas na OpenSpeaker/Suno e a licença comercial não é do Wagner. O plano é regravar ao vivo ou gerar de novo com Suno Pro próprio antes de monetizar.

**Monetização (YPP):** até 31/01/2027 exige 1.000 inscritos + 4.000 h de exibição ou 10 mi de views em Shorts. A partir de 01/02/2027 passa a 8.000 h ou 20 mi.

---

## 2. Historinhas da Arca — histórias bíblicas para crianças

| Item | Definição |
|---|---|
| Onde | YouTube **@historinhasdaarcakids** (ID UCnkFkCRuwCYVMDea6EiEvLA). Antigo "Pedro e Laura" (@lauraepedrooliveira) |
| Nome | Neutro, sem os nomes dos filhos |
| O que fala | Histórias da Bíblia em desenho, para crianças de 3 a 8 anos, com um versículo curto |
| Visual | Banner com arca, bichinhos e arco-íris. Cores alegres e suaves. |
| Logo / foto | **Leãozinho mascote** |
| Arquivos | `producao\Historinhas-da-Arca\marca\` (gerador `marca_arca.py`) |
| Configuração | Público **"feito para crianças"** |

**Formato:**
- Shorts de 30 a 45 s, 6 blocos (cerca de 90 palavras).
- Voz pt-BR-FranciscaNeural +4%.
- Cena do mascote no início e no fim (leãozinho, girafa, elefante, ovelha ou arco-íris).
- Fecho fixo: *"Pede pro papai ou pra mamãe seguir o Historinhas da Arca!"*
- Gerador: desenho animado (`biblia.py`).

**Agenda:** Shorts seg/qua/sex às 10h + 1 vídeo longo no sábado às 10h.

**Já produzidos:**
| Código | História | Versículo |
|---|---|---|
| ha-01 | Davi e Golias | 1 Samuel 17:45 |
| ha-02 | Noé | Gênesis 9:13 |
| ha-03 | Jonas (agendado 27/11) | Jonas 2:10 |

**Próximas histórias:** Criação, Daniel, Moisés, Bom Samaritano, Zaqueu, Jesus acalma a tempestade, Ovelha perdida, Pães e peixes, José, Nascimento de Jesus (dezembro), Sansão, Rute, Ester, Elias, Jesus e as criancinhas.

**Faltam cenas no gerador:** leões, mar se abrindo, árvore, manjedoura, pães e peixes.

---

## 3. O Poder da Graça — vídeos bíblicos (ministério)

| Item | Definição |
|---|---|
| Onde | YouTube **@opoderdagracaemcristojesus** · Instagram **@opoderda_graca** |
| O que fala | Mensagens curtas sobre a graça de Deus, culpa, perdão, força e identidade em Cristo, sempre com versículo |
| Logos | `marcas\O Poder da Graça\logo\`: `graca-selo-aro-dourado-transparente.png` (fundo escuro) · `graca-selo-aro-branco-transparente.png` (fundo claro) · `graca-logo-faixa-pequena-transparente.png` (cards) |
| Trilha | Reed Mathis, "Somnia" (Biblioteca de áudio do YouTube) |
| Gerador | desenho animado ou MoneyPrinterTurbo |

**Agenda:**
| Data | Vídeo |
|---|---|
| 29/11 | Por que algumas pessoas amam tanto a Jesus? |
| 02/12 | Ainda se culpa por um erro que Deus já apagou? |
| 06/12 | Sem forças hoje? A minha graça te basta |

Shorts antigos saem às 19h20.

---

## 4. Explicado em Desenho — curiosidades

| Item | Definição |
|---|---|
| Onde | TikTok **@explicadoemdesenho** |
| O que fala | Curiosidades do dia a dia explicadas em desenho, em menos de 1 minuto |
| Cores | creme quadriculado `#FFF4D6` · tinta `#151515` · marca-texto `#FFD43B` · vermelho `#FF4D3D` |
| Fonte | Inter Display Black |
| Logo / foto | Lâmpada amarela com ponto de interrogação; selo no topo dos vídeos |
| Bio | "O mundo explicado em desenho, em menos de 1 minuto ✏️ 3 vídeos por semana" |
| Arquivos | `marcas\explicado-em-desenho\` |
| Agenda | 1 vídeo por dia por 30 dias, às 18h30 |
| Gerador | desenho animado (`video-desenho`) |

---

## 5. Detalhe Escondido — GTA 6

| Item | Definição |
|---|---|
| Onde | YouTube **@detalheescondidobr** (UC6xlOqEjrqjvtCn69SVvRag) |
| O que fala | Detalhes, easter eggs e teorias do GTA 6. Canal de fã, sem vínculo com a Rockstar. |
| Cores | `#0b0618` (fundo) · `#ffd36b` (dourado) · `#ff8a3d` (laranja) · `#ff3d7f` (rosa) |
| Fonte | Inter Display Black |
| Arquivos | `marcas\Detalhe Escondido\youtube\`: banner-2560x1440.png, avatar-800.png, canal-config.md |
| Imagens | Só próprias ou trechos curtos de trailer oficial, com comentário |
| Status | Canal configurado; nenhum vídeo ainda; formato de vídeo a definir |

---

## 6. Wagner Oliveira — música (@wagneroliveiramusic)

- Instagram, TikTok e YouTube.
- Dicas de teclado e harmonia que levam para a apostila **"Teclado do Zero ao Louvor"** (Kiwify).
- Música e louvor; posts "Notas" em estilo tweet.
- Pendente: colocar o link da Kiwify no Linktree.

---

## 7. Pendências destes canais

| Prioridade | Item |
|---|---|
| Urgente | Vivo para Louvar: resolver a licença das músicas antes de monetizar |
| Importante | Historinhas: criar as cenas que faltam (leões, mar, árvore, manjedoura, pães e peixes) para a fila de dezembro |
| Importante | Subir "Fogo Desce Sobre Mim" para o Drive |
| Estratégico | Detalhe Escondido: definir o formato e gerar o primeiro vídeo |
| Opcional | Repor a fila do Explicado em Desenho depois dos 30 dias |
