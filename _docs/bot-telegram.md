# Bot do Telegram (OpenClaw)

Decisão de 28/10/2026: **reaproveitar o OpenClaw** (já rodava 24h) em vez de criar um bot novo.

## Configuração atual

- Responde **só ao ID 986099162** (Wagner) — `dmPolicy: allowlist`. Outras contas são ignoradas.
- IA: **OmniRoute** → modelo principal `Engaja` (gratuito, ~5 s); reservas: `Engaja-Agente` → `ollama/qwen3.5:4b` (local).
- Workspace do agente: `C:\Users\wagne\Documents\Engaja-Servidor\openclaw-workspace` (AGENTS.md, memória, sistema de aprovação).
- Patch aplicado: `_config\openclaw-patch-2026-10-28.json5` · backup da config anterior: `_backups\2026-10-28_setup\openclaw.json.bak`.

## Função 1 — Receber referências (sem IA) ✅

Toda foto/print/vídeo enviado ao bot é copiado em até 2 min para
`entrada\referencias\AAAA-MM-DD\HHMMSS_geral_<n>.ext`.
Funciona mesmo com OmniRoute fora do ar. Log: `bot-telegram\logs\referencias.log`.
Script: `bot-telegram\salvar-referencias.ps1` (tarefa `Engaja - Salvar referencias`).

## Funções 2–4 — próximas etapas

- Análise da referência (modelo `Engaja-Visao`) com `.md` ao lado do arquivo.
- `/arte` com textos aplicados por template Python, salvando em `producao\` e botões Aprovar/Ajustar/Recusar.
- `/tarefa`, `/pastas`, `/arquivos`, `/enviar`, `/fila`, `/status`.
- Restringir o acesso do agente a `E:\Engaja-Central` (hoje o perfil de ferramentas é "full").

## Manutenção

```powershell
openclaw gateway restart      # reiniciar
openclaw channels status      # status do Telegram
openclaw config get agents.defaults.model
```

Logs: `C:\Users\wagne\.openclaw\logs\`.
