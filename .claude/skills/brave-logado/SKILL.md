---
name: brave-logado
description: Controla o Brave do Wagner com as contas dele já logadas (Instagram, Meta Business Suite, YouTube Studio, TikTok, Google) via Playwright na porta 9222. Use quando a tarefa precisar do navegador logado para postar, agendar, configurar perfis ou ler painéis.
---

# Brave logado (Playwright via CDP)

## Como funciona
- Um Brave separado, só para automação, roda com `--remote-debugging-port=9222` e perfil em `%LOCALAPPDATA%\Brave-Automacao`.
- O MCP `brave` (`.mcp.json` na raiz) conecta o Playwright nesse Brave. As ferramentas aparecem como `mcp__brave__browser_*`.
- O Brave principal do Wagner NÃO é usado: navegadores Chromium bloqueiam depuração no perfil padrão. Os logins são feitos uma vez nesse perfil de automação e ficam salvos.

## Antes de usar
1. Verificar se está aberto: `Invoke-RestMethod http://127.0.0.1:9222/json/version`
2. Se não estiver: `powershell -ExecutionPolicy Bypass -File _ferramentas\brave-debug\abrir-brave-debug.ps1`
3. Teste rápido: `py _ferramentas\brave-debug\testar_conexao.py`

## Regras (obrigatórias)
- Nunca digitar senha, código 2FA, CPF ou cartão. Se pedir login, parar e pedir para o Wagner logar na janela do Brave.
- Nunca resolver CAPTCHA.
- Publicar, enviar mensagem, apagar ou mudar configuração de conta: só com ok explícito do Wagner na tarefa.
- Abrir aba nova para trabalhar e fechá-la no fim. Não fechar as abas do Wagner nem o Brave.
- Não deixar a porta 9222 exposta: nunca usar `--remote-debugging-address=0.0.0.0`.
- Scripts Python: `p.chromium.connect_over_cdp("http://127.0.0.1:9222")` e usar `browser.contexts[0]`.
