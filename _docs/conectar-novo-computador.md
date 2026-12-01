# Conectar um computador ao Engaja Central

Servidor: **engaja-casa** (usuário `Wagner`). Pasta: `E:\Engaja-Central`.

## 1. Tailscale

Instalar em https://tailscale.com/download e entrar com a **mesma conta** (wagnervocal41@). Conferir que `engaja-casa` aparece online.

- iMac com macOS Monterey: conferir na página de download se a versão atual ainda suporta o 12; se não, instalar a última versão compatível e anotar aqui.

## 2. Chave SSH (uma vez por computador)

No Mac (Terminal):

```bash
ssh-keygen -t ed25519 -C "nome-do-computador"
cat ~/.ssh/id_ed25519.pub
```

No Windows (PowerShell): `ssh-keygen -t ed25519` e `type $env:USERPROFILE\.ssh\id_ed25519.pub`.

Copie a linha que começa com `ssh-ed25519` e mande para o PC de casa (Telegram para você mesmo serve). No PC de casa, rode `E:\Engaja-Central\scripts\Add-SshKey.ps1` (como administrador) e cole a chave — ela vai para `C:\ProgramData\ssh\administrators_authorized_keys`.

Teste: `ssh Wagner@engaja-casa` → deve entrar **sem pedir senha**.

## 3. VS Code

1. Instalar a extensão **Remote - SSH**.
2. `F1` → *Remote-SSH: Connect to Host* → `Wagner@engaja-casa`.
3. Plataforma remota: **Windows**.
4. *Abrir Pasta* → `E:\Engaja-Central` (ou abrir `Engaja-Central.code-workspace`).

Subir arquivo: arrastar para o Explorer do VS Code. Baixar: botão direito → *Download*.

## 4. Continue (lado remoto)

Com a janela remota aberta, instalar o Continue **no SSH: engaja-casa** (botão "Install in SSH"). Ele roda no PC de casa e usa o OmniRoute em `http://localhost:20128/v1` — a config fica em `C:\Users\wagne\.continue\` no PC de casa, igual para todos os computadores.

## Status dos clientes

| Computador | Tailscale | Chave SSH | VS Code remoto |
|---|---|---|---|
| MacBook Air | ✅ na rede | ✅ `ssh Wagner@engaja-casa` | testar |
| PC da PMG (desktop-gell4t2) | ✅ na rede | ✅ alias `engaga-casa` (chave `id_ed25519_engaja`) | testar — alinhar política de TI com o Diego |
| iMac 2011 (Monterey via patcher) | ➖ sem Tailscale (só rede de casa) | ✅ `ssh Wagner@192.168.1.196` | testar |

iMac: acesso só pela rede local (regra de firewall `OpenSSH (rede de casa)`, porta 22 para 192.168.1.0/24, criada em 29/10). O IP do PC de casa vem do DHCP — se mudar, reservar 192.168.1.196 no roteador (192.168.1.1).

**Desde 28/10/2026 o SSH aceita somente chave** (login por senha desativado). Computador novo: gerar a chave e cadastrar com `Add-SshKey.ps1` pelo próprio PC de casa (ou pedir ao Claude). Backup da config anterior: `_backups\2026-10-28_setup\sshd_config.antes-sem-senha`.
