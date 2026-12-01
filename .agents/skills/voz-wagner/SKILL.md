---
name: voz-wagner
description: Coloca a voz clonada do Wagner (Chatterbox) em um vídeo pronto, como vídeos de produto do TikTok Shop, respeitando o tempo de cada fala. Use quando ele pedir "coloca minha voz nesse vídeo", "dubla esse vídeo" ou "troca a narração".
---

# Voz do Wagner em vídeos

Troca a narração de um vídeo pela voz clonada do Wagner, frase por frase, no mesmo tempo da fala original.

## Regras
- Só a voz do próprio Wagner. Nunca clonar voz de terceiros.
- Nunca apagar nem sobrescrever: o original é copiado para a pasta de trabalho e a saída ganha -v2, -v3...
- Sempre revisar o texto antes de dublar: corrigir erros de transcrição e frases ruins. Pode reescrever mantendo o sentido e o tempo.
- Lembrar o Wagner de marcar o post como conteúdo de IA e de que só pode usar vídeo que tem direito de repostar (amostra própria, material liberado pelo vendedor/TikTok Shop).

## Como rodar (terminal do VS Code, na raiz E:\Engaja-Central)
Fluxo completo (para no meio para ele revisar o texto):
```
py .agents\skills\voz-wagner\voz_wagner.py "C:\caminho\video.mp4"
```
Fluxo pelo agente (sem esperar Enter):
1. `py .agents\skills\voz-wagner\voz_wagner.py "video.mp4" --transcrever`
2. Ler `producao\videos\voz-wagner\<nome>\falas.json` (formato `[[inicio, fim, "texto"], ...]`), corrigir o texto e salvar. Não mudar os tempos. Frase que fala mais rápido que o tempo dela: encurtar, porque o script acelera no máximo 1,3x.
3. Mostrar ao Wagner o texto revisado e só seguir depois do ok dele.
4. `py .agents\skills\voz-wagner\voz_wagner.py "producao\videos\voz-wagner\<nome>\original.mp4" --dublar`

## Detalhes
- Saída: `producao\videos\voz-wagner\<nome>\<nome>-voz-wagner.mp4` (vídeo intacto, áudio novo, -14 LUFS).
- Tempo: cerca de 2 min por frase na CPU (vídeo de 40 s ≈ 20 min). Rodar em segundo plano.
- O som ambiente original sai junto com a narração antiga.
- Referência de voz: `entrada\voz\voz-wagner-referencia.wav`. Motor: `_ferramentas\chatterbox\dublar_video.py`.
- Para Reels acima de 10 MB use `_ferramentas\desenho-animado\logo-e-10mb.ps1` se precisar de logo/compressão.
