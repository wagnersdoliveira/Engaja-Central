---
name: book-to-skill
description: "Use quando quiser transformar um livro, pasta de documentos ou coleção de PDFs/Markdown em uma skill do agente. Extrai estrutura (frameworks, princípios, técnicas), não resumos. Use antes de resumir qualquer material por conta própria."
license: MIT
---

# Book-to-Skill Converter

Transforma conhecimento escrito em uma skill do agente extraindo **estrutura**, não resumos.

Um livro é expertise cristalizada: frameworks, princípios, técnicas que levaram anos pra desenvolver. Lido uma vez, esquecido. Esta skill compila qualquer fonte num base de conhecimento que o agente carrega sob demanda.

## O que produz

| Arquivo | Conteúdo | Limite |
|---------|----------|--------|
| `SKILL.md` | Frameworks centrais + índice de capítulos + índice de tópicos | < 4.000 tokens |
| `chapters/chNN-*.md` | Um resumo por capítulo | 800–3.000 tokens, sob demanda |
| `glossary.md` | Cada termo significativo, em ordem alfabética | < 1.500 tokens |
| `patterns.md` | Técnicas e padrões com trade-offs | < 2.000 tokens |
| `cheatsheet.md` | Regras de decisão, limiares, matrizes | < 1.200 tokens |

**Além de livros:** qualquer coisa referenciada com frequência suficiente pra valer memorizar — documentação interna, sistemas de marca, padrões, specs, coleções de pesquisa, apostilas, estudos bíblicos.

## Filosofia

- **Extraia estrutura, não resumos.** Uma skill não é um relatório de livro. É um kit de ferramentas: frameworks com nome, princípios acionáveis, técnicas passo a passo, anti-padrões.
- **Preserve a precisão do autor.** Nomes de frameworks são interfaces. "Os 5 Porquês" não é intercambiável com "pergunte por que algumas vezes."
- **Camadas de profundidade.** Um livro fino recebe uma skill fina. Um com quinze frameworks recebe arquivos de capítulo e um índice real.
- **Nunca reproduza a fonte por extenso.** São notas estruturadas. Sintetize, comprima, nomeie.

## Modos

| Modo | Gatilho |
|------|---------|
| **1. Conversão completa** (padrão) | Um ou mais caminhos de arquivo, sem instrução especial |
| **2. Só analisar** | "analisa", "só extrai", "deixa eu revisar primeiro" |
| **3. Gerar a partir de análise** | Usuário fornece notas de análise prévia |
| **4. Atualizar / incorporar** | Novas fontes + uma skill existente |

## Regras absolutas

1. Nunca converta uma fonte que o usuário não possa te mostrar.
2. Faça o pre-flight de custo antes de gerar. A geração é a parte cara; o usuário aprova com números na frente.
3. Nunca despeje uma fonte grande no contexto.
4. Valide antes de qualquer pessoa carregar a skill.
5. Nunca amplie a autoridade da skill gerada.
6. Direitos antes de redistribuir. Notas compiladas de obra com direitos autorais são notas de estudo pessoais.
7. Declare o que a skill não cobre.

## Como usar no Engaja-Central

Para converter um material próprio (apostila, estudo bíblico, guia de marca):

```
1. Coloque o arquivo em E:\Engaja-Central\entrada\
2. Diga: "Converte [nome do arquivo] em skill"
3. Eu extraio a estrutura, gero os arquivos e salvo em E:\Engaja-Central\.agents\skills\[nome-slug]\
```

## Passos do processo

| Passo | Ação |
|-------|------|
| 0–1 | Verificar escopo; resolver caminhos |
| 2 | Extrair → texto completo + metadados |
| 2.5 | Estimativa de custo — **aguardar aprovação** |
| 3 | Analisar estrutura (título, autor, capítulos, temas) |
| 4 | Definir profundidade: referência vs. estudo |
| 5 | Nome e destino da skill |
| 6–8 | Criar estrutura; escrever capítulos; glossário, padrões, cheatsheet |
| 9 | Escrever o `SKILL.md` principal — máx. 4.000 tokens |
| 10 | Limpar e reportar |
