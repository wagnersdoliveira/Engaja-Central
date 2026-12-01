---
trigger: model_decision
description: "Como produzir vídeos (gerador com banco de imagens e voz clonada) e novelas bíblicas narradas (ilustrações IA + HyperFrames) no PC de casa. Use ao pedir vídeo, Reels, narração, ilustração ou episódio de novela."
---

# Vídeo e novela narrada

## Vídeo com banco de imagens (Pixabay) + voz
- Skill `gerar-video`. Roteiro aprovado em `producao/videos/roteiros/*.txt`, **uma frase por linha**, números por extenso, aspas tipográficas “ ”.
- `powershell -NoProfile -ExecutionPolicy Bypass -File E:\Engaja-Central\_ferramentas\gerar-video.ps1 -Tema "..." -Marca graca -Termos "sunrise clouds,light rays,open bible" -RoteiroArquivo <txt> -VozClonada`
- Fila: um vídeo por vez, ~20–30 min com voz clonada. Saída em `producao/videos/` (+ `.log` com PRONTO/FALHOU).
- Termos testados (graça): sunrise clouds, light rays, open bible, forest path, candle light, ocean sunset, wheat field.

## Novela narrada (ilustrações + voz + legenda + logo)
1. Roteiro aprovado (frase por linha) em `producao/novela/<historia>/`.
2. Ilustrações: `gerar-imagem.ps1 -Prompt "..." -Saida <pasta>\epN\cenaK.jpg -Modelo lucid -Seed 2026`. Estilo fixo: "Classical oil painting in the style of Rembrandt, warm golden light, 1st century Judea..." e descrição fixa de cada personagem em todo prompt (mesma roupa, cabelo, idade). **Limite grátis ≈ 18 imagens/dia** (renova 21h).
3. Narração: `narrar.py <roteiro.txt> <saida.wav>` (gera .wav + .srt). **Nunca rodar junto com render** (falta memória).
4. Montagem: `node E:\Engaja-Central\_ferramentas\montar-novela.mjs <pastaCenas> <wav> "Título" "Episódio N · Nome" <logo.png> <saida.mp4>` (~4 min por episódio de 45 s).
5. Processo longo iniciado por SSH morre se a conexão cair: disparar com `Invoke-CimMethod Win32_Process -MethodName Create`.
- Exemplo completo: `producao/novela/filho-prodigo/` (prodigo-preparar.ps1 e finalizar.ps1).
