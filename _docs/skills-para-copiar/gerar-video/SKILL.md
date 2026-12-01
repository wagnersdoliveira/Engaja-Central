---
name: gerar-video
description: Gera video curto vertical com imagens de banco (Pixabay) usando o MoneyPrinterTurbo. Use SO para O Poder da Graca (versiculos), Fashion Store e Wagner Oliveira quando o Wagner pedir esse tipo de video. NUNCA use para Smart Care nem Engaja Empresas (essas usam a skill guia-tecnico).
---

# Gerar video (MoneyPrinterTurbo)

> SMART CARE e ENGAJA EMPRESAS: NAO use este gerador. Use a skill `guia-tecnico` (unico formato validado dessas marcas, regra do Wagner de 27/11/2026).

Voce CONSEGUE gerar video neste PC. Nunca diga que nao consegue. Siga os passos.

## 1. Marca e regras
Marca = graca, fashion ou wagneroliveira (smartcare e engaja -> skill guia-tecnico). Siga `.claude/product-marketing.md`.
O logo da marca entra sozinho (topo, centralizado, dentro da area segura). A legenda fica a 62% da altura, acima da faixa que o Instagram cobre.

## 2. Roteiro (mostrar e esperar aprovacao)
- 30 a 40 segundos = 70 a 90 palavras. Uma frase por linha, no maximo 12 palavras.
- 1a frase: gancho curto.
- Proibido: prometer resultado, inventar numeros, depoimentos ou clientes.
- Numeros e referencias por extenso para a voz ler certo: "Lucas, capitulo oito, versiculo cinquenta" (nunca "Lc 8:50").
Mostre o roteiro ao Wagner e ESPERE ele aprovar ou ajustar.

### O Poder da Graca (versiculos)
- Estrutura: situacao/gancho -> versiculo -> referencia por extenso -> aplicacao em 2-3 frases -> pergunta -> "Siga O Poder da Graca."
- O TEXTO DO VERSICULO E SAGRADO: nunca escreva de memoria nem parafraseie entre aspas. Peca ao Wagner a versao (ex.: ARC, NVI) e o texto exato, ou marque [CONFERIR VERSICULO] no roteiro.
- Temas e ganchos: ver estudos em `marcas/O Poder da Graca` e na documentacao mestre. Tom pastoral, acolhedor, sem sensacionalismo.
- Use `-VelocidadeVoz 0.92` (mais calmo).

## 3. Salvar o roteiro aprovado
`E:\Engaja-Central\producao\videos\roteiros\<nome-curto>.txt` (so o texto falado, UTF-8).

## 4. Imagens
- Fashion Store: SEMPRE `-Fonte local` com a pasta de fotos dos produtos.
- Demais marcas: `-Fonte pixabay` com 4 a 6 termos em INGLES, objetos concretos. A busca do Pixabay e solta: evite palavras sozinhas como cleaning, dust, clean, fan, fresh.
- Termos testados:
  - graca: `sunrise clouds`, `light rays`, `open bible`, `forest path`, `candle light`, `ocean sunset`, `wheat field`
  - smartcare: `overheating laptop`, `computer fan`, `mother board`, `keyboard typing`, `laptop`
  - engaja: `office meeting`, `small business`, `smartphone social media`, `handshake`, `laptop work`

## 5. Rodar (retorna na hora; cada video leva ~9 min; fila roda um por vez)
```
powershell -NoProfile -ExecutionPolicy Bypass -File E:\Engaja-Central\_ferramentas\gerar-video.ps1 -Tema "<tema>" -Marca <marca> -Termos "<t1,t2,...>" -RoteiroArquivo "<caminho .txt>"
```
Opcoes: `-VelocidadeVoz 0.92`, `-PosicaoLegenda 60`, `-SemLogo`, `-Fonte local -PastaMateriais "<pasta>"`.
Nao fique esperando em loop. Informe ao Wagner o caminho do .mp4.

## 6. Conferir
Pronto quando existir `E:\Engaja-Central\producao\videos\<nome>.mp4`. Status: ultima linha do `<nome>.log` (PRONTO ou FALHOU).

## 7. Nunca publicar sozinho
Video vai para revisao do Wagner. Com fonte pixabay, a legenda do post credita: "Imagens: Pixabay".
