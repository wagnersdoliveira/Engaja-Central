# Programas instalados pelos agentes

Registro obrigatório (CLAUDE.md, seção 2.2). Uma linha por instalação ou configuração. Codificação: UTF-8.

| Data | Programa | Motivo | Comando / arquivo | Versão |
|---|---|---|---|---|
| 2026-11-10 19:55 | kapture-mcp | Setup do servidor MCP de automação de navegador | `npx -y kapture-mcp setup` | Node v24.20.0 |
| 2026-11-10 20:54 | Playwright (browser-use) | Automação de navegador; teste em `_ferramentas/browser-use/test-playwright.js` | `node _ferramentas/browser-use/test-playwright.js` | 1.65.0 (já estava na raiz) |
| 2026-11-10 21:02 | vercel.json (Smart Fitness) | Primeira tentativa de configurar o deploy; depois removido (o projeto usa Root Directory=frontend) | `_repos/smart-fitness` | — |
| 2026-11-10 21:08 | Token Playwright MCP | Variável `PLAYWRIGHT_MCP_EXTENSION_TOKEN` só na sessão (não gravada em disco) | — | — |
| 2026-11-10 21:19 | Vercel CLI | Deploy do Smart Fitness pela linha de comando | `npm install -g vercel` | 65.14.0 |
| 2026-11-10 21:42 | Deploy Smart Fitness (Vercel) | Site online, time `engaja4`, Root Directory=frontend, preset Vite; login da CLI na conta wagnervocal41-2208 | `vercel deploy --prod --yes --archive=tgz --scope engaja4` | https://smart-fitness-zeta.vercel.app |
| 2026-11-10 22:10 | Variável VITE_DEFAULT_LANG=pt-BR (Vercel) | Site abre em português sem servidor | `vercel env add VITE_DEFAULT_LANG production` | — |
| 2026-11-10 22:41 | Engaja Cards 1.2.0 (.vsix) | Empacotado após tirar o BOM do `package.json`; cópia em `_docs/engaja-cards/`. Instalar no VS Code LOCAL (extensão de interface) | `python build.py` + `npx -y @vscode/vsce@3.2.1 package` | 1.2.0 |
| 2026-11-10 22:50 | verificar-ferramentas.ps1 (reescrito) | Cobre todas as ferramentas do catálogo; antigo em `_backups/verificar-ferramentas_2026-11-10/` | `powershell -NoProfile -ExecutionPolicy Bypass -File E:\Engaja-Central\_ferramentas\verificar-ferramentas.ps1 [-Rede]` | — |
| 2026-11-11 08:01 | PyMuPDF | Conferir páginas dos PDFs das apostilas | `pip install pymupdf` (.venv) | 2.1 |

| 2026-11-24 06:28 | yt-dlp | Baixar vídeos/áudios (próprios ou com permissão) do YouTube, Facebook, Instagram etc. Atalho: `_ferramentas\yt-dlp\baixar.bat "URL"` (vídeo mp4) ou `baixar.bat -a "URL"` (mp3); saída em `producao\downloads`. Usa o ffmpeg completo do WinGet (o do PATH em .raea não tem libx264). Atualizar: `yt-dlp.exe -U` | `E:\Engaja-Central\_ferramentas\yt-dlp\yt-dlp.exe` (download oficial do GitHub) | 2026.11.23 |
| 2026-11-25 | Krita 5.3.5.0 | IA dentro do Krita (inpaint/outpaint, ControlNet, Flux/SD) — alternativa ao Adobe Firefly | `winget install --id KDE.Krita -e --accept-source-agreements --accept-package-agreements` | 5.3.5.0 |
| 2026-11-25 | Ultimate Vocal Remover 5.6.0 | Separa voz/instrumentos/bateria/baixo — alternativa ao LALAL.AI | `winget install --id Anjok07.UltimateVocalRemover -e --scope user --accept-source-agreements --accept-package-agreements` | 5.6.0 |
| 2026-11-25 | Cherry Studio 2.2.3 | App desktop multi-modelo (Ollama, LM Studio, MCP) — alternativa ao Poe | `winget install --id kangfenmao.CherryStudio -e --scope user --accept-source-agreements --accept-package-agreements` | 2.2.3 |
| 2026-11-25 | InvokeAI | Falhou no winget (erro 16: no applicable installer); segunda tentativa bloqueada por permissão do auto-mode | — | — |
| 2026-11-26 | Ollama 0.40.18 | Modelos de IA locais (item 42 da lista de ferramentas das 5 imagens) | `winget install --id Ollama.Ollama -e --scope user --accept-source-agreements --accept-package-agreements` | 0.40.18 |
## 2026-11-24 — Skills de terceiros (Claude Code, nível usuário: %USERPROFILE%\.claude\skills)
- AgriciDaniel/claude-ads (MIT) — instalador oficial com -NoDeps (sem lock p/ Python 3.14): `ads` + 33 `ads-*`
- AgriciDaniel/claude-seo (MIT) — instalador oficial (venv próprio): `seo` + `seo-*`
- blader/humanizer, mindantic/hormozi (16), mvanhorn/last30days-skill, Leonxlnx/taste-skill, remotion-dev/skills (14) — cópia das pastas de skill
- Clones de origem: `_repos/skills-terceiros/`
- Conflito de nome resolvido: skills antigas do projeto renomeadas para `ads-estrategia` e `seo-audit-rapido`
