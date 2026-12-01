# Recuperação — o que fazer quando algo cai

## O PC reiniciou

Nada a fazer. Em até 3 minutos sobem OmniRoute, Ferramentas, Meta Scheduler e o bot (OpenClaw), mesmo sem ninguém fazer login.
Para conferir, no PowerShell:

```powershell
Get-ScheduledTask | ? TaskName -like 'Engaja*' | ft TaskName,State
foreach($p in 20128,20129,8000,18789){ "$p : " + [bool](Get-NetTCPConnection -LocalPort $p -State Listen -EA 0) }
```

## OmniRoute / Ferramentas / Meta Scheduler fora do ar

O Vigia religa em até 5 min. Para forçar: `Start-ScheduledTask 'Engaja - OmniRoute'` (ou `Engaja - Ferramentas`, `Engaja - Meta Scheduler`).

## Bot do Telegram não responde

```powershell
openclaw gateway restart
openclaw channels status
```

Config: `C:\Users\wagne\.openclaw\openclaw.json` (backup em `_backups\2026-10-28_setup\openclaw.json.bak`).

## Caiu a internet

Tudo continua rodando localmente; Telegram, Tailscale e IAs em nuvem voltam sozinhos quando a internet voltar.

## Disco E: sumiu

1. Verificar cabo SATA/energia do HD (E: é interno).
2. Gerenciamento de Disco → confirmar letra `E:`.
3. Arquivos estão no backup `G:\Backup-Engaja-Central` (cópia diária às 03:30).

## Não consigo conectar pelo VS Code de fora

1. O PC de casa está ligado? (`engaja-casa` aparece online no app Tailscale?)
2. O computador cliente está logado na mesma conta Tailscale?
3. Teste: `ssh Wagner@engaja-casa` no terminal.
