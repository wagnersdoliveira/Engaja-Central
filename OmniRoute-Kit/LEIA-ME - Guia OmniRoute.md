# Kit OmniRoute — Engaja

Guia para **subir o OmniRoute em outro computador** (Windows ou Mac), **conectar computadores clientes** ao Engaja e usar os recursos extras (busca na web, memória, imagens e áudio).

> ⚠️ **Esta pasta é sigilosa.** A pasta `backup` tem todas as chaves de API dos provedores e a chave de criptografia (`.env`). Guarde em pendrive ou pasta pessoal. **Nunca** em pasta compartilhada, e-mail ou Git.

---

## 1. O que tem no kit

| Arquivo | Para que serve |
|---|---|
| `backup/storage.sqlite` | Banco completo: provedores, contas, chaves, combos (Engaja, Engaja-Agente, VSCombo) e configurações |
| `backup/.env` | Chave de criptografia (`STORAGE_ENCRYPTION_KEY`). **Sem ela, as chaves do banco não abrem em outra máquina** |
| `backup/memoria.json` | Memória salva pelas ferramentas do Engaja |
| `scripts/windows-instalar-servidor.ps1` | Instala o OmniRoute + ferramentas num Windows e restaura o backup |
| `scripts/mac-instalar-servidor.sh` | Instala o OmniRoute + ferramentas num Mac e restaura o backup |
| `scripts/windows-configurar-continue.ps1` | Configura o Continue num Windows cliente |
| `scripts/mac-configurar-continue.sh` | Configura o Continue num Mac cliente |
| `scripts/windows-atualizar-backup.ps1` | Atualiza o backup do kit com os dados atuais do servidor |
| `scripts/windows-atualizar-omniroute.ps1` | Atualiza o OmniRoute com segurança (para, atualiza e religa) |
| `continue/config.template.yaml` | Modelo da configuração do Continue (usado pelos scripts de cliente) |
| `ferramentas/servidor-ferramentas.mjs` | "Engaja Ferramentas": busca na web e memória para o modo Agent (porta 20129) |
| `audio/` | Transcrever áudio e ouvir texto em voz alta (Windows e Mac) |

**Dados de acesso atuais**

- Servidor principal: PC Windows, IP `192.168.0.22`
- API: `http://192.168.0.22:20128/v1` · Painel: `http://192.168.0.22:20128/dashboard`
- Ferramentas (busca/memória): `http://192.168.0.22:20129`
- Chave de API: `sk-8832d526e9ee2d05-8b9813-58d9f0d7`

**Modelos**

| Nome no Continue | Modelo no OmniRoute | Uso |
|---|---|---|
| Engaja | `Engaja` | Chat, textos, código (12 modelos em fila) |
| Engaja Agente | `Engaja-Agente` | Modo Agent: ferramentas, busca, memória (10 modelos testados em ferramentas) |
| Engaja Visão (Gemini) | `gemini/gemini-3-flash-preview` | Prints e imagens |
| Autocomplete (Groq) | `groq/openai/gpt-oss-20b` | Sugestões enquanto digita |
| Embeddings (Gemini) | `gemini/gemini-embedding-001` | Indexação do projeto (@Codebase) |

---

## 2. Conceito: servidor × cliente

- **Servidor** = o computador que **roda** o OmniRoute e as ferramentas. Só **um ligado por vez**.
- **Cliente** = qualquer computador que **usa** o Engaja pelo VS Code/Continue. Quantos quiser.

Se o servidor principal estiver desligado, transforme outro computador em servidor (seção 3) e aponte os clientes para o IP dele (seção 4).

---

## 3. Subir o SERVIDOR em outro computador

### Pré-requisito: Node.js
**Node.js 22.22+ ou 24+** (recomendado: **24 LTS**).
- **Windows:** https://nodejs.org ou `winget install OpenJS.NodeJS.LTS`
- **Mac:** instalador `.pkg` em https://nodejs.org ou `brew install node@24`

Confira com `node --version`.

### Windows
1. Copie a pasta **OmniRoute-Kit** para o computador.
2. Abra o **PowerShell** dentro de `scripts` (Shift + botão direito na pasta → *Abrir janela do PowerShell aqui*).
3. Rode:
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\windows-instalar-servidor.ps1
   ```
4. Libere o firewall (uma única vez, **PowerShell como Administrador**):
   ```powershell
   New-NetFirewallRule -DisplayName "OmniRoute 20128-20129" -Direction Inbound -Protocol TCP -LocalPort 20128,20129 -Action Allow -Profile Private,Public -RemoteAddress LocalSubnet
   ```
5. Anote o IP mostrado no final.

### Mac
1. Copie a pasta **OmniRoute-Kit** para o Mac (ex.: Documentos).
2. No **Terminal**:
   ```bash
   cd ~/Documents/OmniRoute-Kit/scripts
   bash mac-instalar-servidor.sh
   ```
3. Se o macOS perguntar se o **node** pode aceitar conexões de entrada, clique em **Permitir**.
4. Responda `s` à pergunta de iniciar automaticamente se esse Mac for virar servidor fixo.
5. Anote o IP mostrado no final.

### O que o script faz
1. Confere o Node.js · 2. Instala/atualiza o OmniRoute · 3. Para o OmniRoute se estiver rodando · 4. Guarda os dados antigos da máquina em `~/.omniroute/_backups/` e restaura banco + `.env` do kit · 5. Inicia o servidor · Extra: instala e inicia as **Engaja Ferramentas** · 6. Mostra os endereços.

### Depois de subir
- Painel (`http://localhost:20128/dashboard`) → **Provedores** → **Testar Todos**.
- Contas de login (**Antigravity**, xAI OAuth) podem pedir **login de novo**.
- Quando o servidor principal voltar, **desligue este** (`omniroute stop`).

---

## 4. Configurar um CLIENTE (VS Code + Continue)

### Windows
1. VS Code → **Extensões** (`Ctrl+Shift+X`) → **Continue** → **Instalar**.
2. PowerShell, dentro de `scripts`:
   ```powershell
   powershell -ExecutionPolicy Bypass -File .\windows-configurar-continue.ps1                    # servidor principal
   powershell -ExecutionPolicy Bypass -File .\windows-configurar-continue.ps1 -Ip 192.168.0.50   # servidor reserva
   ```
3. Reinicie o VS Code.

### Mac
1. VS Code → **Extensões** (`Cmd+Shift+X`) → **Continue** → **Instalar**.
2. Terminal:
   ```bash
   cd ~/Documents/OmniRoute-Kit/scripts
   bash mac-configurar-continue.sh                 # servidor principal
   bash mac-configurar-continue.sh 192.168.0.50    # servidor reserva
   ```
3. `Cmd+Shift+P` → **Abrir Configurações do Usuário (JSON)** → logo após a primeira `{`, cole:
   ```json
   "continue.telemetryEnabled": false,
   "continue.enableQuickActions": true,
   "continue.enableNextEdit": false,
   "continue.enableTabAutocomplete": true,
   "continue.pauseTabAutocompleteOnBattery": true,
   ```
4. Salve (`Cmd+S`) e reinicie o VS Code.

### Sincronizar o VS Code entre computadores
Engrenagem (canto inferior esquerdo) → **Fazer Backup e Sincronizar Configurações...** → entre com conta **Microsoft ou GitHub**. Leva configurações e extensões para todo PC onde você entrar com a mesma conta. **Não leva** o `config.yaml` do Continue — para ele, use o script acima.

---

## 5. Como usar o Continue

- Feche o quadro de boas-vindas (OpenAI/Anthropic/Gemini) no **X** — não precisa preencher nada.
- `@` anexa arquivos/pastas · `Ctrl/Cmd+L` manda o código selecionado · `Ctrl/Cmd+I` edita o código selecionado.

| Quero... | Modo | Modelo |
|---|---|---|
| Conversar, escrever, tirar dúvidas, pedir código | **Chat** | **Engaja** |
| Mandar prints e imagens (`Ctrl/Cmd+V`) | **Chat** | **Engaja Visão (Gemini)** |
| Pesquisar na internet, usar memória, deixar a IA ler/editar arquivos | **Agent** | **Engaja Agente** |
| Perguntar sobre o projeto inteiro | Chat ou Agent | qualquer + `@Codebase` |

**Recursos "de IA paga" configurados**
- **Instruções fixas:** sempre em português, tom direto, contexto da PMG (bloco `rules:` do `config.yaml`).
- **Busca na internet:** no modo **Agent**, peça "pesquise na internet ...". Usa `pesquisar_web` e `ler_pagina`.
- **Memória:** no modo **Agent**, diga "lembre que ...". Fica no servidor e é **compartilhada entre os computadores** — não guarde nada pessoal ou sigiloso.
- **@Codebase:** na primeira vez em cada projeto, o Continue indexa os arquivos (alguns minutos).
- O modo **Agent** pede confirmação antes de alterar arquivos ou rodar comandos. Leia antes de aprovar.

---

## 6. Áudio

| Recurso | Windows | Mac |
|---|---|---|
| **Falar em vez de digitar** | Clique na caixa do Continue e aperte **Win+H** | Aperte **Fn duas vezes** (ative em Ajustes > Teclado > Ditado) |
| **Transcrever arquivo de áudio** (WhatsApp, reunião, aula) | Atalho **Transcrever audio** na Área de Trabalho, ou `audio\windows-transcrever-audio.ps1` | `bash audio/mac-transcrever-audio.sh` |
| **Ouvir resposta em voz** | Copie a resposta e clique no atalho **Ouvir texto copiado** | Copie e rode `bash audio/mac-ouvir-texto.sh`, ou selecione e aperte **Option+Esc** |

- A transcrição usa o Whisper gratuito (Groq) pelo OmniRoute. Limite de **25 MB** por arquivo. O texto vai para a área de transferência (cole no Continue) e é salvo num `.txt` ao lado do áudio.
- A voz usa a voz do próprio sistema (Maria no Windows, Luciana no Mac). Os modelos de voz do OmniRoute só falam inglês.

---

## 7. Manutenção

**Atualizar o backup** (sempre que mudar provedores ou combos), no servidor:
```powershell
cd $env:USERPROFILE\Documents\OmniRoute-Kit\scripts
powershell -ExecutionPolicy Bypass -File .\windows-atualizar-backup.ps1
```

**Atualizar o OmniRoute** — ⚠️ **nunca use o botão "Atualizar agora" do painel no Windows** (ele quebra a instalação). Use:
```powershell
powershell -ExecutionPolicy Bypass -File .\windows-atualizar-omniroute.ps1
```

---

## 8. Comandos úteis no terminal

| Comando | O que faz |
|---|---|
| `omniroute serve --no-open` | Inicia o servidor |
| `omniroute stop` / `omniroute restart` | Para / reinicia |
| `omniroute status` · `omniroute health` | Status e saúde |
| `omniroute doctor` · `omniroute repair` | Diagnóstico e reparo de dependências |
| `omniroute providers` · `omniroute combo` | Provedores e combos |
| `omniroute quota` · `omniroute logs` | Cota por provedor e logs |
| `omniroute dashboard` | Abre o painel |
| `omniroute backup create --name meu-backup` | Cria backup |
| `omniroute restore --list` · `omniroute restore <nome> --yes` | Lista / restaura backups |
| `omniroute --version` | Versão |

**Testar o Engaja pelo terminal**

Windows:
```powershell
$h=@{Authorization='Bearer sk-8832d526e9ee2d05-8b9813-58d9f0d7'}
$b=@{model='Engaja';messages=@(@{role='user';content='Diga ola'})}|ConvertTo-Json -Depth 5
(Invoke-RestMethod http://192.168.0.22:20128/v1/chat/completions -Method Post -Headers $h -ContentType 'application/json' -Body $b).choices[0].message.content
```

Mac:
```bash
curl -s http://192.168.0.22:20128/v1/chat/completions \
  -H "Authorization: Bearer sk-8832d526e9ee2d05-8b9813-58d9f0d7" \
  -H "Content-Type: application/json" \
  -d '{"model":"Engaja","messages":[{"role":"user","content":"Diga olá"}]}'
```

**Testar as ferramentas:** abra `http://192.168.0.22:20129/saude` no navegador — deve aparecer `{"ok":true}`.

---

## 9. Problemas comuns

| Sintoma | Solução |
|---|---|
| Continue mostra **"Connection error"** | Servidor desligado ou OmniRoute parado. No servidor: `omniroute serve --no-open` |
| Agent não pesquisa na internet | Ferramentas paradas: no servidor, rode `%USERPROFILE%\.omniroute-ferramentas\iniciar-ferramentas.cmd`; nos clientes, confira o firewall da porta 20129 |
| Painel não abre de outro computador | Firewall (seção 3) ou redes Wi-Fi diferentes |
| IP do servidor mudou | Reserve o IP no roteador (reserva DHCP) ou rode o script do cliente com o IP novo |
| Provedor com erro de login | Painel → Provedores → reconectar a conta |
| OmniRoute caiu ao fechar o VS Code | Não rode o OmniRoute no terminal do VS Code; use o autostart ou janela própria |
| OmniRoute não sobe depois de atualizar | `npm install -g omniroute` com o servidor parado e depois `omniroute serve --no-open` |

---

## 10. Sobre a sincronização em nuvem do OmniRoute

O OmniRoute tem `omniroute sync push/pull`, que envia a configuração — **incluindo chaves** — para um serviço em nuvem. Hoje está **habilitado mas não conectado** (nada foi enviado). Este kit usa backup **local** de propósito, para as chaves não saírem dos seus computadores.
