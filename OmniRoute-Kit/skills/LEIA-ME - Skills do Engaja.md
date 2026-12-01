# Skills do Engaja (Continue / VS Code)

Comandos de barra no Continue para o Engaja Empresas produzir conteúdo de todas as marcas: **wagner, engaja, pmg, smartcare, fashion**.

## Instalar (uma vez por computador)

| | Windows | Mac |
|---|---|---|
| 1. Dependências (Python, Pillow, yt-dlp, ffmpeg) | `powershell -ExecutionPolicy Bypass -File .\skills\instalar-windows.ps1` | `bash ~/Documents/OmniRoute-Kit/skills/instalar-mac.sh` |
| 2. Continue com as skills | `powershell -ExecutionPolicy Bypass -File .\scripts\windows-configurar-continue.ps1 -Ip 192.168.0.21` | `bash ~/Documents/OmniRoute-Kit/scripts/mac-configurar-continue.sh 192.168.0.21` |
| 3. Recarregar o VS Code | `Ctrl+Shift+P` > Recarregar Janela | `Cmd+Shift+P` > Recarregar Janela |

Teste: `python engaja.py diagnostico` (Mac: `python3`) deve mostrar tudo **ok**.

## Comandos (digite `/` no Continue)

| Comando | Modo | O que faz |
|---|---|---|
| `/pesquisar` | Agent | Pesquisa na internet com fontes |
| `/tendencias` | Agent | O que está em alta no TikTok, Kwai, YouTube e Reels para um nicho |
| `/nicho` | Agent | Estudo de nicho: público, referências, formatos, palavras-chave, plano de 30 dias |
| `/corrigir` | Chat | Ortografia, gramática e clareza mantendo o tom |
| `/legenda` | Chat | Legenda por marca, 2 versões + texto de capa |
| `/card` | Agent | Card PNG da marca (feed 4:5, story 9:16, quadrado) |
| `/transcrever` | Agent | Vídeo/áudio (arquivo ou link próprio) → .txt + legenda .srt |
| `/reels` | Agent | Vídeo gravado → Reels 9:16 com tarja da marca e legenda queimada |
| `/slides` | Agent | Fotos/cards → vídeo vertical com transições e música |
| `/restaurar-foto` | Agent | Restauração de foto antiga |
| `/montagem-foto` | Agent | Nova cena a partir de foto de referência, mantendo o rosto |
| `/imagem` | Agent | Imagem a partir de texto (FLUX) |
| `/video-ia` | Agent | Vídeo gerado por IA (experimental) |
| `/nuvem` | Agent | Google Drive / iCloud: listar, copiar, salvar saídas direto na nuvem |

Exemplos:
- `/legenda marca fashion, Reels do perfume Lily para o Dia das Mães`
- `/card marca engaja: "Seu cliente não entende o que você vende"`
- `/reels C:\Videos\aula.mp4 marca wagner, melhor trecho de 30s`
- `/tendencias perfumaria e moda íntima em Campinas`

## Onde ficam os arquivos

Por padrão em `~/Engaja-Saidas/` (cards, reels, fotos, imagens, transcricoes). Para salvar direto no Google Drive ou iCloud: `/nuvem salvar no drive` (ou `engaja.py nuvem saida --para drive`).

## Marcas

Cores, fontes, @ e tom ficam em `skills/marcas.json`. **Engaja Empresas, Smart Care e Fashion Store estão com identidade PROVISÓRIA** — quando definir as cores oficiais, edite o arquivo (ou peça ao Claude).

## O que funciona hoje e limites (testado em 20/10/2026)

| Recurso | Status |
|---|---|
| Pesquisa, tendências, nicho, correção, legendas | ✅ (texto revisado: sempre confira fatos antes de publicar) |
| Cards das 5 marcas | ✅ |
| Transcrição + SRT (Whisper/Groq) | ✅ (até ~1h30 por parte; divide sozinho) |
| Reels com tarja e legenda automática | ✅ |
| Slides com música | ✅ |
| Imagem por texto (FLUX/NVIDIA) | ✅ (às vezes demora ou falha; tente de novo) |
| Restauração de foto | ⚠️ Só a **básica, sem IA** (ruído, contraste, nitidez, ampliação). Riscos grandes e colorização precisam de um provedor de edição |
| Montagem mantendo o rosto | ❌ Precisa de provedor de **edição de imagem** no OmniRoute (Codex/ChatGPT Plus ou Adobe Firefly). Alternativa grátis: app Gemini no navegador |
| Vídeo por IA | ⚠️ Experimental, depende de geradores gratuitos instáveis |

**Dica de ouro:** o provedor **Cloudflare Workers AI** está sem o **Account ID** no OmniRoute — por isso falha. Preenchendo (Painel > Provedores > Cloudflare Workers AI > Account ID, pegue em dash.cloudflare.com), ganha mais um gerador de imagem grátis e vários modelos de texto.

## Regras de uso
- Links do YouTube/Instagram/TikTok/Kwai: só conteúdo próprio ou autorizado.
- Montagem com rosto: só com fotos suas ou de quem autorizou; em perfis comerciais, identificar como imagem criada com IA.
- Nada é publicado sozinho: tudo passa pela sua revisão.
