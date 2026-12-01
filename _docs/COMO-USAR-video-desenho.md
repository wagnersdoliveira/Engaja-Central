# 🎬 Vídeo em desenho animado — passo a passo (terminal)

Gera vídeos verticais (1080x1920, cerca de 60 s) no estilo canal de curiosidades: personagem cartoon, legenda palavra por palavra, voz, trilha e efeitos. Para TikTok, Reels e Shorts. **Custo zero.**

---

## 0. Antes de começar (uma vez por sessão)

- No VS Code, abra **somente** a pasta `E:\Engaja-Central` (pela conexão remota, como de costume).
- **Nunca** abra a pasta `iCloudDrive\Engaja-Central` no VS Code: ela trava o PC de casa por falta de memória.
- Abra o terminal: **Ctrl + `** (crase).
- Se o comando `video` não for reconhecido, feche o terminal (ícone da lixeira) e abra outro.

---

## 1. Os comandos

| Comando | O que faz | Tempo |
|---|---|---|
| `video` | Mostra a ajuda | — |
| `video teste` | Gera o vídeo de exemplo (Regina Torné) para testar se tudo funciona | 4–7 min |
| `video novo` | Cria um roteiro novo (modelo) e abre no VS Code | instantâneo |
| `video novo nome-do-video` | O mesmo, já com o nome que você escolher | instantâneo |
| `video previa` | Gera **uma imagem com todas as cenas** do último roteiro, para conferir | ~10 s |
| `video gerar` | Gera o **vídeo completo** do último roteiro | 4–7 min |
| `video gerar nome-do-video` | Gera um roteiro específico (não precisa do `.json`) | 4–7 min |
| `video lista` | Lista os roteiros e os vídeos prontos | instantâneo |

> "Último roteiro" é o arquivo `.json` salvo mais recentemente na pasta de roteiros.

---

## 2. Fluxo completo de um vídeo novo

### Passo 1 — Escrever o roteiro com a IA (grátis)
1. Abra o **Gemini** (ou ChatGPT, DeepSeek...).
2. Cole o conteúdo do arquivo **`prompt-video-desenho.md`** (pasta Music do PC da PMG, ou o documento do projeto no Claude).
3. No final do prompt, troque `[cole aqui]` pelo roteiro/tema do vídeo.
4. A IA devolve:
   - um **bloco de código JSON** → é o roteiro;
   - a **legenda do TikTok**;
   - os **fatos a conferir**;
   - as **limitações** (o que não dá para desenhar).
5. Copie **só o bloco de código JSON**.

> Dica: salve o prompt como um **Gem** no Gemini, para não colar toda vez.

### Passo 2 — Criar o arquivo do roteiro
```powershell
video novo nome-do-video
```
- O arquivo abre no VS Code.
- Apague todo o conteúdo (**Ctrl+A**, **Delete**), cole o JSON da IA e salve com **Ctrl+S**.

### Passo 3 — Conferir a prévia
```powershell
video previa
```
- Abra o PNG indicado no terminal (`...-previa.png`).
- Confira:
  - os textos estão legíveis;
  - nada cobre o rosto do personagem;
  - as cenas combinam com a fala.
- Se algo estiver errado, corrija o JSON (ou peça à IA) e rode `video previa` de novo.

### Passo 4 — Gerar o vídeo
```powershell
video gerar
```
O terminal mostra as etapas:
```
1/4 narração...        (voz, precisa de internet)
2/4 prévia...
3/4 desenhando (3 processos)...   ← demora 3–6 min, fica parado aqui. Normal.
4/4 som e mixagem...
PRONTO: E:\Engaja-Central\producao\videos\desenho\<nome>\<nome>.mp4
```
✅ O vídeo só está pronto quando aparece **`PRONTO:`**. **Não feche o terminal antes disso.**

### Passo 5 — Revisar e publicar
1. Assista ao vídeo inteiro, com som.
2. Confira os **fatos a conferir** que a IA listou.
3. Use a **legenda** sugerida pela IA (ajuste o que quiser).
4. Publique.

---

## 3. Onde ficam os arquivos

| O quê | Onde |
|---|---|
| Roteiros (`.json`) | `E:\Engaja-Central\producao\videos\roteiros\` |
| Vídeos prontos | `E:\Engaja-Central\producao\videos\desenho\<nome>\<nome>.mp4` |
| Prévia das cenas | Mesma pasta do vídeo, `<nome>-previa.png` |
| Catálogo completo de cenas | `E:\Engaja-Central\.claude\skills\video-desenho\SKILL.md` |
| Exemplos prontos | `E:\Engaja-Central\_ferramentas\desenho-animado\exemplos\` (`apagao.json`, `regina-torne.json`) |
| A ferramenta | `E:\Engaja-Central\_ferramentas\desenho-animado\` |

A pasta `_trabalho`, dentro de cada vídeo, guarda arquivos temporários. Pode apagar depois que o vídeo estiver pronto.

---

## 4. Atalhos no VS Code (alternativa ao terminal)

- Com um roteiro `.json` aberto: **Ctrl+Shift+B** gera o vídeo.
- **Terminal › Executar Tarefa…** tem quatro opções:
  - 🎬 Vídeo desenho: PRÉVIA rápida
  - 🎬 Vídeo desenho: NOVO roteiro
  - 🎬 Vídeo desenho: GERAR vídeo
  - 🎬 Vídeo desenho: abrir catálogo de cenas

---

## 5. Erros comuns e solução

| Mensagem no terminal | Causa | O que fazer |
|---|---|---|
| `O termo 'video' não é reconhecido` | Terminal aberto antes da instalação | Feche o terminal (lixeira) e abra outro |
| `aviso: palavra "X" não encontrada` | A palavra usada para sincronizar a cena não existe naquele bloco da narração | No JSON, troque o `na_palavra` por uma palavra que aparece no texto do bloco. O vídeo sai mesmo assim, só com a cena fora de sincronia |
| Erro de JSON (`Expecting ...`, `JSONDecodeError`) | A IA mandou o código com defeito (vírgula sobrando, comentário) | Peça à IA: *"corrija o JSON, devolva só o bloco de código"* |
| `ERRO: a narração falhou` | PC de casa sem internet | Verifique a internet e rode de novo |
| `MemoryError` ou PC muito lento | Pouca memória livre (geralmente o VS Code aberto na pasta do iCloud, ou muitos programas abertos) | Feche a janela do iCloud e programas pesados; se continuar, reinicie o PC de casa |
| `Abra (ou indique) um ROTEIRO .json` | Rodou o Ctrl+Shift+B com outro arquivo aberto | Abra o arquivo `.json` do roteiro antes |
| `Roteiro nao encontrado` | Nome errado no `video gerar nome` | Rode `video lista` e copie o nome certo |

Para reduzir o uso de memória (mais lento):
```powershell
powershell -ExecutionPolicy Bypass -File E:\Engaja-Central\_ferramentas\desenho-animado\gerar-desenho.ps1 -Roteiro <arquivo.json> -Processos 1
```

---

## 6. Regras de conteúdo

- **Confira os fatos** antes de publicar. Morte ou notícia: 2 fontes.
- **Não desenhamos personagens famosos/protegidos** (Chaves, Disney, super-heróis, logos). O nome pode aparecer na narração; o desenho é genérico.
- Pessoa real aparece só como personagem genérico.
- Boato precisa ficar claro que é boato. Morte: tom de homenagem.
- Marcas da PMG não aparecem nesses vídeos.

---

## 7. O que usa IA e o que não usa

| Etapa | Usa IA? |
|---|---|
| Roteiro e escolha das cenas (Gemini/agente) | Sim |
| Voz da narração (voz neural da Microsoft, grátis) | Sim |
| Desenho, animação, legenda, trilha, efeitos, montagem | **Não**: é programa, tudo desenhado por código a partir de modelos prontos |

**Limite:** só aparece o que está no catálogo (16 cenas, 8 personagens, ~17 ícones). Para um visual novo (animal, lugar, objeto), peça ao Claude no Cowork para adicionar ao catálogo.
