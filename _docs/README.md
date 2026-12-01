# Engaja Central — Servidor (PC de casa)

Atualizado em 28/10/2026. Máquina: **I7** (Windows 11 Pro) · Tailscale: **engaja-casa** (100.125.214.50)

## Onde fica cada coisa

| Caminho | Uso |
|---|---|
| `E:\Engaja-Central\marcas\` | Uma pasta por marca (guias, logos, entregas) |
| `entrada\referencias\AAAA-MM-DD\` | Prints e vídeos recebidos pelo Telegram (salvos automaticamente) |
| `producao\` | Peças geradas aguardando revisão |
| `prontos\` | Peças aprovadas |
| `fila\` | Pedidos aguardando cota gratuita |
| `bot-telegram\` | Scripts do bot e logs (`logs\`) |
| `_config\` | Configurações e segredos (nunca para Git/nuvem) |
| `_backups\` | Versões de configuração antes de cada mudança |
| `_arquivado\` | Tudo que foi "removido" (nada é apagado) |
| `_docs\` | Esta documentação |

## Serviços (sobem sozinhos no boot, sem precisar de login)

| Serviço | Porta | Acesso | Tarefa agendada |
|---|---|---|---|
| OmniRoute (IA) | 20128 | este PC + Tailscale | `Engaja - OmniRoute` |
| Engaja Ferramentas | 20129 | este PC + Tailscale | `Engaja - Ferramentas` |
| Meta Scheduler (agendador de posts) | 8000 | só este PC | `Engaja - Meta Scheduler` |
| OpenClaw (bot Telegram) | 18789 | só este PC | `OpenClaw Gateway` |
| Ollama (IA local, só CPU) | 11434 | só este PC | atalho de inicialização |
| SSH (VS Code remoto) | 22 | só Tailscale | serviço `sshd` |

Rotinas:

- `Engaja - Vigia` — a cada 5 min religa OmniRoute, Ferramentas e Meta Scheduler se caírem. Log: `C:\Users\wagne\.omniroute\vigia.log`
- `Engaja - Salvar referencias` — a cada 2 min copia mídia recebida no Telegram para `entrada\referencias\`
- `Engaja - Backup diario` (03:30) — copia `E:\Engaja-Central` para o HD USB `G:\Backup-Engaja-Central` (não apaga nada no destino)
- `Engaja - Backup semanal` — backup do banco do OmniRoute e do Meta Scheduler (disco C:)

## Firewall

- Regras "Node.js JavaScript Runtime" (rede pública) **desativadas** em 28/10 — OmniRoute não fica mais aberto no Wi-Fi.
- `Engaja via Tailscale` libera 20128/20129 só para 100.64.0.0/10.
- `OpenSSH (Tailscale only)` libera a porta 22 só para a Tailscale.

## Hardware

i7-3770 · 16 GB RAM · vídeo Intel HD 4000 (sem GPU dedicada) → **não gera imagem/vídeo localmente**; geração depende de cotas gratuitas em nuvem.
Discos: C: SSD (sistema) · E: HD 1 TB (Engaja-Central) · G: HD USB (backup).

## Scripts de setup

`E:\Engaja-Central\scripts\admin-setup-servidor.ps1` e `admin-setup-servidor-2.ps1` (rodar como administrador). Backups do estado anterior em `_backups\2026-10-28_setup\`.
