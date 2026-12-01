# Cloudflare Tunnel — Expor Evolution API para internet

## 1. Instalar cloudflared
Baixe em: https://developers.cloudflare.com/cloudflare-one/connections/connect-apps/install-and-setup/installation

## 2. Criar túnel para Evolution API (porta 8080)
```cmd
cloudflared tunnel create fashion-bot
cloudflared tunnel route dns fashion-bot fashionbot.seudominio.com
cloudflared tunnel --url http://localhost:8080 run
```

## 3. Ou usar túnel rápido (sem domínio)
```cmd
cloudflared tunnel --url http://localhost:8080
```
Isso gera uma URL tipo `https://abc123.cloudflare.com` que aponta para sua Evolution API local.

## 4. Usar essa URL no Typebot
No Typebot, configure a Base URL da Evolution API com a URL do túnel (não localhost).

## 5. Mesmo para Typebot (porta 3000)
Se quiser acessar o builder de fora:
```cmd
cloudflared tunnel --url http://localhost:3000
```

## Aviso
O PC deve ficar ligado enquanto o túnel estiver ativo.