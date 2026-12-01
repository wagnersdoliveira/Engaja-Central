# Alternar a extensão do Claude (VS Code) entre OmniRoute e a conta do Claude

Vale para o VS Code aberto DIRETO no PC de casa e para o VS Code de outro computador conectado por Remote-SSH (PMG, Mac, iMac). No PC de casa não use SSH: abra o VS Code normal e a pasta E:\Engaja-Central. Login do SSH é `wagner` (com r), não `wagne`.
Ferramenta: `E:\Engaja-Central\_ferramentas\alternar-ia\`

| Modo | Quem responde | Custo | Quando usar |
|---|---|---|---|
| OmniRoute (padrão) | Engaja-Agente (Gemini 3 Flash / GPT-OSS) | grátis | dia a dia, apps pessoais, Engaja |
| Claude | Claude (conta Team da PMG) | cota do plano | tarefa difícil ou trabalho da PMG |

## Passo a passo
1. No VS Code conectado ao engaja-casa, abra o terminal: **Ctrl + `**.
2. Rode UM comando:
   - usar OmniRoute: `E:\Engaja-Central\_ferramentas\alternar-ia\usar-omniroute.cmd`
   - usar Claude: `E:\Engaja-Central\_ferramentas\alternar-ia\usar-claude.cmd`
   - ver o modo atual (e testar o OmniRoute): `E:\Engaja-Central\_ferramentas\alternar-ia\ver-modo.cmd`
3. Recarregue o VS Code: **F1** → `Developer: Reload Window`.
4. Abra uma **conversa nova** no painel do Claude (botão +).
5. Confira embaixo da caixa de texto: OmniRoute mostra **Engaja-Agente**; Claude mostra **Opus/Sonnet**.
   - No modo Claude, se pedir login: escolha **Claude.ai Subscription** (NUNCA "Anthropic Console", que cobra por uso).
   - No modo Claude, troque o modelo para **Sonnet** (gasta menos).

## Se não responder
- Rode `ver-modo.cmd`. "teste OK" = OmniRoute funcionando; o problema é a janela (recarregue e abra conversa nova).
- "FALHOU" = OmniRoute fora do ar: painel em http://100.125.214.50:20128.
- Cada troca guarda backup em `C:\Users\wagne\.vscode-server\data\Machine\settings.json.bak-*`.
