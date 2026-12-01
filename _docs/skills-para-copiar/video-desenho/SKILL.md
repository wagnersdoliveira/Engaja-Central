---
name: video-desenho
description: Cria vídeos em desenho animado 2D (personagens, estilo canal de curiosidades) para Explicado em Desenho, Historinhas da Arca, @wagneroliveiramusic e curiosidades. NUNCA use para Smart Care nem Engaja Empresas (essas usam a skill guia-tecnico). Use quando o Wagner pedir "vídeo em desenho", "animação", "vídeo estilo curiosidades" ou "desenho animado" para essas outras marcas.
---

# Vídeo em desenho animado (gerador local)

> **SMART CARE e ENGAJA EMPRESAS: NÃO use este gerador** (regra do Wagner, 27/11/2026). Vídeo dessas marcas = skill `guia-tecnico`. Este estilo é do Explicado em Desenho.

Ferramenta instalada no PC de casa em `E:\Engaja-Central\_ferramentas\desenho-animado\`.
Você NÃO desenha nada nem escreve código: você escreve um **roteiro.json** e roda o gerador.
O gerador faz sozinho: voz (neural, grátis), corte de pausas, legenda palavra por palavra (palavras-chave em amarelo/vermelho),
cenas animadas, transições diagonais, trilha sintetizada (sem direitos autorais), efeitos sonoros e mixagem (-14 LUFS).

Exemplos completos e testados (copie a estrutura):
- `exemplos\apagao.json` — curiosidade/hipótese, 6 blocos, suspense → lo-fi
- `exemplos\regina-torne.json` — biografia/homenagem, personagem feminina, jazz → cômico → piano

## Fluxo obrigatório

1. **Fatos primeiro.** Se o roteiro tiver datas, números, nomes, mortes, prêmios: confirme em fonte confiável (2 fontes para morte/notícia).
   O que não der para confirmar, tire ou suavize. Nunca invente dado. Versículo bíblico nunca de memória.
2. **Narração.** 5 a 7 blocos, 1–3 frases cada, total 140–175 palavras (≈ 55–65 s). Frases curtas, ritmo rápido, gancho no 1º bloco,
   pergunta para comentários no último. Números por extenso só quando soar melhor falado.
3. **Escreva o roteiro** em `E:\Engaja-Central\producao\videos\roteiros\<slug>.json` (UTF-8) usando o catálogo abaixo.
4. **Prévia** (5 s): `powershell -ExecutionPolicy Bypass -File E:\Engaja-Central\_ferramentas\desenho-animado\gerar-desenho.ps1 -Roteiro <json> -Previa`
   Abra o PNG `<arquivo>-previa.png` e confira: textos legíveis, nada sobre o rosto, tags não repetidas.
5. **Vídeo final** (1–3 min): o mesmo comando sem `-Previa`. Saída: `E:\Engaja-Central\producao\videos\desenho\<arquivo>\<arquivo>.mp4`.
   Se aparecer "aviso: palavra X não encontrada", corrija o `na_palavra` (tem que ser uma palavra que existe naquele bloco).
6. Entregue o caminho do vídeo + legenda para o TikTok (gancho + pergunta + 3–5 hashtags). O Wagner revisa antes de postar.

## Regras de conteúdo (não negociáveis)

- **Proibido** desenhar personagens/marcas protegidos (Chaves, Seu Madruga, Disney, Pokémon, super-heróis, logos). Pode citar o nome na narração; o visual usa personagens genéricos, objetos e textos.
- Pessoas reais: só personagem genérico (ex.: `"quem": "mulher"`), nunca caricatura fiel ou foto.
- Morte/tragédia: tom de homenagem, sem piada sobre a morte.
- Boato/teoria da conspiração: deixe claro no vídeo que é boato.
- Marcas da PMG nunca aparecem nesses vídeos.

## Formato do roteiro.json

```json
{
  "titulo": "texto livre", "arquivo": "nome-do-arquivo-sem-espaco",
  "voz": "pt-BR-AntonioNeural", "velocidade": "+12%",
  "tela_preta": 0.55,                       // opcional: começa no preto com som de disjuntor
  "palavras_vermelhas": ["boato", "apagão"], // legenda em vermelho (o resto do destaque é amarelo, automático)
  "blocos": [
    { "narracao": "frases do bloco", "trilha": "suspense",
      "cenas": [ { "tipo": "personagem", ... }, { "tipo": "icones", "na_palavra": "Defesa", ... } ] }
  ]
}
```

- A 1ª cena de cada bloco começa junto com o bloco. As seguintes começam em `"na_palavra"` (palavra do próprio bloco);
  sem isso, o tempo do bloco é dividido igualmente.
- Qualquer parâmetro terminado em `_na_palavra` vira um evento sincronizado com a fala (ex.: `"fogo_na_palavra": "internet"`).
- 1 a 3 cenas por bloco. Troca de cena a cada 3–6 s prende mais.

(Os comentários `//` acima são só explicação — **não** coloque comentários no arquivo .json.)

### Elementos de texto (valem para qualquer cena)
- `"faixa": {"texto": "24 horas · Rádio e segurança", "cor": "azul"}` — faixa fixa no topo (repita em cenas seguidas para manter sem novo "pulo").
- `"tags": [{"texto": "1962", "na_palavra": "1962", "pos": "topo|topo2|meio|esquerda|direita|baixo", "cor": "...", "fonte": "cartoon", "tamanho": 66}]`
  — etiquetas que "pulam" na tela com som. Máx. 3 por cena, até ~22 letras. Não repita o que a legenda já mostra palavra por palavra; use para datas, nomes, números, conclusões.
- Cores: `vermelho, amarelo, azul, verde, branco, rosa, roxo, preto`.
- `"sons": [{"som": "carimbo", "na_palavra": "boato"}]` — sons extras: disjuntor, apagao, grito, fogo, bip, ding, motor, sirene, carimbo, erro, dinheiro, impacto, pop, whoosh.

### Trilhas (por bloco)
`suspense` (tensão, batida grave; ao trocar para outra trilha faz "fita parando"), `lofi` (alívio/calmo), `jazz` (elegante/retrô), `comico` (leve, divertido), `piano` (emoção/homenagem).

### Catálogo de cenas (`"tipo"`)

| tipo | para quê | parâmetros principais |
|---|---|---|
| `personagem` | qualquer momento com o personagem | `quem`, `expressao`, `expressoes` [{na_palavra, expressao}], `pose`, `segura`, `cenario`, `fundo`, `posicao` (esquerda/centro/direita), `tamanho` (1.15), `entrar`:"direita", `efeito` + `efeito_na_palavra`, `olhar` [x,y], `cor_roupa`, `susto_na_palavra` (cabelo em pé + grito + tremida), `grito_texto`, `calendario`:{} + `circular_na_palavra`, `sem_sinal_na_palavra` (com celular), `poeira_na_palavra`/`radio_liga_na_palavra` (com rádio), `maquininha_na_palavra`, `cantar`:true, `mastigar`:true, `criancas`:true, `balao_comentario`:true |
| `janela_cidade` | cidade apagando prédio por prédio, personagem gritando | `apagar_na_palavra`, `grito_texto`, `quem` |
| `roteador_fogo` | internet caindo (roteador pega fogo) | `fogo_na_palavra`, `sem_sinal_na_palavra` |
| `predios` | hospital/aeroporto/usina acendendo luz verde + gerador | `predios` [{tipo: hospital/aeroporto/usina, rotulo, na_palavra}], `gerador_na_palavra` |
| `sala_controle` | central tipo NASA, rede sendo isolada | `isolar_na_palavra` |
| `policia` | viatura com sirene + policial com megafone | (use tags para a fala do policial) |
| `icones` | lista/kit com itens pulando na tela | `quadro` (título), `itens` [{icone, rotulo, na_palavra, riscado}] (até 6) |
| `medidor` | ponteiro caindo (combustível, bateria, nível) | `de` (0–1), `para` (0–1) |
| `fluxo` | recurso indo só para prioridades | `destinos` [{icone, rotulo, na_palavra}] (até 3), `cortado` (ícone riscado) + `cortado_na_palavra` |
| `tv` | TV antiga ligando com o personagem dentro | `quem`, `ligar_na_palavra`, `efeito` |
| `trofeu` | prêmio, conquista | `aparecer_na_palavra` |
| `terra` | planeta piscando / luzes voltando | `luzes_voltam_na_palavra`, `piscando` |
| `redes` | 3 regiões com redes separadas (conexões cortadas) | `cortar_na_palavra` |
| `carimbo` | calendário + carimbo gigante (BOATO, FAKE, VERDADE...) + personagem aliviado | `texto`, `carimbo_na_palavra`, `quem` ("ninguem" para tirar) |
| `estrela` | homenagem: estrela subindo no céu noturno | `estrelas_na_palavra` |
| `texto` | frase de impacto em letras gigantes | `linhas` ["NÃO É", "VERDADE"], `fundo` |

- `quem`: `homem` (moletom laranja, padrão do canal), `homem2`, `mulher` (vestido vermelho, cabelo longo), `mulher_coque`, `idosa`, `idoso`, `policial`, `crianca`
- `expressao`: `feliz, sorrindo, neutro, choque, grito, preocupado, careta, determinado, serio, alivio, mastigando`
- `pose`: `normal, bracos_cima, acenando, segurando, apontando, celular, pensando, comendo, cantando` (se usar `segura`, a pose é automática)
- `segura`: `celular, radio, lanterna (aponta para o botão de comentários), mala, microfone, lata, megafone`
- `cenario`: `listras` (padrão), `ceu` (com nuvens), `quarto_noite`, `patio`, `palco_jazz`, `palco_teatro`, `cozinha`, `rua_noite`, `ceu_noite`, `luz_de_vela`, `espaco`
- `fundo`: `laranja, azul, azul_escuro, noite, roxo, verde, rosa, vermelho, amarelo, petroleo, vinho, marrom, escuro` ou um hex `#RRGGBB`
- `efeito`: `coracoes, notas, estrelas, faiscas, dinheiro, fumaca, fogo`
- `icone` (icones/fluxo): `agua, lanterna, enlatados, pilhas, radio, remedios, hospital, comida, carro, agua_gota, dinheiro, celular, estrela, coracao, trofeu, tv, calendario`

### Padrões que funcionam
- Bloco 1 (gancho): personagem com reação forte (`choque`/`susto_na_palavra`) + algo que muda na tela.
- Meio: alterne personagem ↔ objeto/infográfico (icones, medidor, fluxo, predios) para não cansar.
- Faixa no topo para marcar fases ("FASE 1", "24 HORAS", "1978").
- Final: `personagem` com `segura: "lanterna"` ou `balao_comentario: true` + tag com a pergunta.

## Limites (seja honesto com o Wagner)
- Só existem as cenas e objetos do catálogo. Se o roteiro pedir algo que não existe (ex.: um dinossauro), use a cena mais próxima,
  uma `texto` ou tags — e diga ao Wagner que aquele visual precisa ser adicionado ao gerador (pedir ao Claude no Cowork).
- Voz: sintética (pt-BR-AntonioNeural; feminina: pt-BR-FranciscaNeural / pt-BR-ThalitaMultilingualNeural). Precisa de internet.
- Não declare o vídeo pronto sem o comando terminar com `PRONTO:`.
