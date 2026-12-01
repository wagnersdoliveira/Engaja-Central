# Ferramentas disponíveis no Engaja-Central

Lista numerada com o que cada uma faz e como acionar. Fonte: CLAUDE.md, seção 4 (Catálogo de Ferramentas).

---

## 1. Engaja Cards (extensão VS Code)
**O que faz:** cria card / arte / carrossel seguindo o padrão de cada marca.
**Como acionar:** clique no botão "Engaja Cards" no VS Code.
**Guia:** `_ferramentas/engaja-cards/GUIA-IA.md`
**Onde salva:** `producao/<marca>/AAAA-MM-DD/`

---

## 2. Fábrica de Carrossel
**O que faz:** pesquisa o nicho da marca, escolhe o tema, escreve as lâminas, monta na identidade da marca, confere tudo, junta um som com licença livre e entrega o pacote para aprovação. **Não publica automaticamente.**
**Como acionar:** `_ferramentas\fabrica-carrossel\fabrica.cmd <comando>`
**Exemplos:**
- `fabrica.cmd verificar` — confere se a ferramenta está ok
- `fabrica.cmd criar --marca engaja` — cria carrossel completo
- `fabrica.cmd criar --marca fashion --tema "presente de Natal para a sogra" --laminas 6` — cria com tema e quantidade de lâminas
- `fabrica.cmd pesquisar --marca graca` — só pesquisa o nicho, sem criar
- `fabrica.cmd sons --marca todas` — lista faixas de som validadas por marca
**Opções do criar:** `--tema`, `--laminas 5..10` (padrão 7), `--formato 4x5|3x4`, `--teste` (vai para `producao\_teste`, sem Telegram), `--sem-aviso`, `--sem-video`, `--forcar`
**Marcas liberadas:** `smart`, `engaja`, `fashion`, `graca`. **Bloqueadas:** Wagner Oliveira e PMG (sem logo em `marcas/LOGOS.md`), Na Mira (precisa de conferência humana).
**Guia:** `_ferramentas/fabrica-carrossel/LEIA.md`

---

## 3. Engaja Preview
**O que faz:** confere a arte.
**Como acionar:** gravar o caminho relativo em `.engaja/abrir.txt`

---

## 4. Entregador de Cards (`_ferramentas/entregador-cards/`)
**O que faz:** manda card pro Telegram do Wagner. É automático ao salvar em `producao/`.
**Como reenviar:** `reenviar.cmd "<marca>" <AAAA-MM-DD>`

---

## 5. buscar-foto.ps1
**O que faz:** baixa foto real para card (Pexels/Pixabay, licença livre).
**Como acionar:**
```
powershell -NoProfile -ExecutionPolicy Bypass -File E:\Engaja-Central\_ferramentas\buscar-foto.ps1 -Termos "<inglês, específico>" -Pasta "<...>\fotos" -Qtd 4
```

---

## 6. gerar-imagem.ps1
**O que faz:** gera imagem por IA (Cloudflare, grátis).
**Como acionar:**
```
... gerar-imagem.ps1 -Prompt "..." -Saida "<arquivo.jpg>" [-Modelo lucid|flux]
```

---

## 7. Fooocus (`_repos/fooocus`)
**O que faz:** imagem por IA de alta qualidade.
**Atenção:** NÃO VERIFICADO. Iniciar só quando o Wagner pedir, testar e desligar ao terminar.

---

## 8. gerar-video.ps1
**O que faz:** gera vídeo curto vertical (Reels, Shorts, TikTok) com narração, legenda, logo da marca e imagens, usando o MoneyPrinterTurbo em fila.
**Como acionar:** ver cabeçalho do script.
**Parâmetros:** `-Marca smartcare|graca|engaja|fashion`; `-VozClonada` exige `-RoteiroArquivo`

---

## 9. video-desenho (skill)
**O que faz:** cria vídeo em desenho animado.
**Como acionar:** `video novo <nome>` → `video previa` → `video gerar`
**Guia:** `_ferramentas/desenho-animado/`

---

## 10. chatterbox/narrar.py
**O que faz:** narração com a voz do Wagner (gera .wav + .srt).
**Como acionar:**
```
python narrar.py <roteiro.txt> <saida.wav>
```
**Regra:** nunca junto com render.

---

## 11. montar-novela.mjs
**O que faz:** monta novela narrada.
**Como acionar:**
```
node ...\montar-novela.mjs <pastaCenas> <wav> "Título" "Subtítulo" <logo.png> <saida.mp4>
```

---

## 12. Whisper
**O que faz:** transcreve áudio/vídeo.
**Como acionar:**
```
.\.venv\Scripts\python.exe -m whisper "<arquivo>" --model base --language pt --output_format txt
```

---

## 13. yt-dlp
**O que faz:** baixa vídeo de link.
**Como acionar:**
```
python -m yt_dlp <url>
```

---

## 14. FFmpeg
**O que faz:** corta/converte vídeo.
**Como acionar:** `ffmpeg` no PATH

---

## 15. OmniRoute (modelo `Engaja`)
**O que faz:** textos em volume (variações, hashtags, tradução).

---

## 16. alternar-ia/ (`_ferramentas/alternar-ia/`)
**O que faz:** troca o VS Code entre OmniRoute e Claude.
**Como acionar:** `usar-omniroute.cmd` / `usar-claude.cmd` / `ver-modo.cmd`
**Guia:** `_docs/alternar-claude-omniroute.md`

---

## 17. gog
**O que faz:** agenda e Tasks do Google (conta `wagnervocal41@gmail.com`).
**Como acionar:** `gog calendar ...` , `gog tasks ...`

---

## 18. gh + git
**O que faz:** operações do GitHub e git.
**Como acionar:** seção 6 do CLAUDE.md

---

## 19. skills `marca-*`
**O que faz:** aplica identidade visual (cores, fontes, tom) da marca citada.
**Como acionar:** carregam sozinhas quando a marca é mencionada no pedido.

---

## 20. skills `ig-*`, `copywriting`, `ads`, `seo-audit`...
**O que faz:** copy, legenda, anúncio, SEO, Instagram.
**Como acionar:** carregam pelo assunto do pedido.

---

## Procedimentos de suporte
- `_docs/procedimentos/video-e-novela.md`
- `_docs/procedimentos/instagram-areas-seguras.md`

---

## Regras gerais de uso (CLAUDE.md)
- Antes de criar qualquer coisa, consulte a seção 4. Não escreva script novo, não gere imagem/vídeo com código próprio e não adivinhe comando quando houver ferramenta listada.
- Se não existir ferramenta, diga e proponha criar.
- Criação vai para `producao/<marca>/AAAA-MM-DD/`; testes para `producao/_teste/AAAA-MM-DD/`.
- Só o Wagner aprova e publica. Aprovar arte ≠ autorizar publicação.
