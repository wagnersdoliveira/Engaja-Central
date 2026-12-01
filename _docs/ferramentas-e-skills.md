# Ferramentas e Skills da Engaja-Central

> Atualizado em 03/11/2026. Cópia de segurança no GitHub (conta **wagnersdoliveira**), ver seção 6.

## 1. O que é uma skill

Uma skill é **um arquivo de texto (Markdown, `.md`)** com uma "receita" que ensina a IA a fazer um tipo de trabalho do jeito certo. Não é programa e não executa nada sozinha: é um manual que o Claude lê antes de responder.

Toda skill fica numa pasta própria com um arquivo `SKILL.md`, neste formato:

```markdown
---
name: copywriting
description: Quando usar esta skill (é isso que faz o Claude escolhê-la sozinho).
---

# Título

Passo 1: ...
Passo 2: ...
Regras: ...
```

- **`name`**: o nome da skill.
- **`description`**: a parte mais importante. O Claude lê só essa linha para decidir se usa a skill.
- **Corpo**: as instruções, passo a passo, com exemplos e regras.

## 2. Onde ficam

| Local | O que é |
|---|---|
| `E:\Engaja-Central\.claude\skills\` | Skills **ativas**. A extensão Claude do VS Code carrega tudo daqui ao abrir a pasta Engaja-Central |
| `E:\Engaja-Central\.claude\product-marketing.md` | Contexto que as skills de marketing leem primeiro (marcas, tom, regras) |
| `E:\Engaja-Central\_ferramentas\marketingskills\` | Repositório completo original (51 skills; usamos 26) |
| `E:\Engaja-Central\_ferramentas\MoneyPrinterTurbo\` | Gerador de vídeo |
| `E:\Engaja-Central\_ferramentas\gerar-video.ps1` | Comando que gera vídeo com logo, legenda e fila |

## 3. Como usar no VS Code

1. Abra o VS Code e conecte em **SSH: engaja-casa**, pasta `E:\Engaja-Central`.
2. Abra o painel do **Claude** e comece uma **conversa nova**.
3. Peça normalmente, que ele escolhe a skill. Para forçar uma skill, digite `/` e escolha, ou escreva "usa a skill copywriting".

## 4. Skills instaladas e quando usar

### Feitas para você
| Skill | Para quê | Exemplo de pedido |
|---|---|---|
| **gerar-video** | Reels/Shorts com narração, legenda, logo e imagens (MoneyPrinterTurbo) | "Faz um vídeo do Poder da Graça sobre Lucas 8.50" |

### Texto e conteúdo
| Skill | Para quê | Exemplo |
|---|---|---|
| **copywriting** | Escrever ou reescrever texto de venda, página, bio, CTA. Evita "cara de IA" | "Reescreve a bio da Smart Care" |
| **copy-editing** | Revisar e polir texto que já existe | "Revisa essa legenda da Fashion Store" |
| **social** | Posts, legendas e calendário para Instagram, Facebook, LinkedIn, TikTok | "Monta 5 legendas para a semana do Engaja" |
| **content-strategy** | Decidir sobre o que falar: pilares e temas | "Que temas a Smart Care deve postar em dezembro?" |
| **marketing-psychology** | Gatilhos e vieses aplicados (prova social, escassez, ancoragem) | "Como deixar essa oferta de Natal mais convincente?" |
| **image** | Briefing e otimização de imagens de marketing | "Que imagem uso na capa desse carrossel?" |
| **video** | Planejar produção de vídeo com IA (ferramentas, roteiro, formato) | "Como fazer um vídeo de produto da Fashion Store?" |

### Vendas e oferta
| Skill | Para quê | Exemplo |
|---|---|---|
| **offers** | Montar a oferta: bônus, garantia, prazo, nome | "Cria uma oferta de Black Friday para a Fashion Store" |
| **pricing** | Preço e pacotes de serviço | "Como precificar os pacotes do Engaja?" |
| **lead-magnets** | Iscas para captar contatos (checklist, guia, diagnóstico) | "Cria uma isca para dentistas no Engaja" |
| **prospecting** | Montar lista de clientes potenciais, inclusive pequenos negócios locais | "Lista oficinas em Campinas para o Engaja abordar" |
| **cold-email** | Abordagem fria: e-mail, LinkedIn, sequência de follow-up | "Escreve uma abordagem para clínicas" |
| **sms** | Campanhas por SMS e WhatsApp | "Sequência de WhatsApp para cliente que sumiu" |
| **emails** | Sequências de e-mail automáticas | "Sequência de boas-vindas para lista do Engaja" |

### Estratégia e análise
| Skill | Para quê | Exemplo |
|---|---|---|
| **marketing-plan** | Plano de marketing completo (90 dias) | "Plano de 90 dias para a Smart Care" |
| **marketing-ideas** | Lista de ideias e táticas de crescimento | "Ideias para a Fashion Store vender mais no Natal" |
| **launch** | Lançamento de produto ou serviço | "Plano de lançamento do Engaja Empresas" |
| **product-marketing** | Criar/atualizar o documento de posicionamento | "Atualiza o contexto da Smart Care" |
| **customer-research** | Analisar o que clientes dizem (comentários, conversas, pesquisas) | "Analisa esses prints de conversas de clientes" |
| **competitor-profiling** | Raio-x de um concorrente a partir do site/Instagram | "Analisa esse concorrente da Smart Care" |
| **reverse-engineer-marketing** | Descobrir como outra empresa cresce (anúncios, site, histórico) | "Como essa loja de Campinas atrai clientes?" |
| **community-marketing** | Comunidade e engajamento (grupos, embaixadores) | "Como criar uma comunidade do Poder da Graça?" |

### Anúncios e busca
| Skill | Para quê | Exemplo |
|---|---|---|
| **ads** | Campanhas pagas (Meta, Google): estrutura, público, orçamento | "Estrutura de anúncio de R$ 10/dia para a Fashion Store" |
| **ad-creative** | Variações de texto e criativo de anúncio | "10 variações de anúncio para a Smart Care" |
| **seo-audit** | Diagnóstico de SEO de um site | "Audita o site do Engaja" |
| **ai-seo** | Aparecer em respostas de IA (ChatGPT, Gemini) | "Como a Smart Care aparece quando perguntam no ChatGPT?" |

Ficaram de fora as skills de software por assinatura (paywalls, churn, signup, onboarding, aso, revops etc.). Elas continuam em `_ferramentas\marketingskills\skills` se um dia precisar.

## 5. Atualizar ou criar skills

**Atualizar as do GitHub:**
```powershell
cd E:\Engaja-Central\_ferramentas\marketingskills
git pull
# depois copie de novo só as skills que você usa para .claude\skills
```

**Criar uma skill sua:** crie a pasta `E:\Engaja-Central\.claude\skills\<nome>\` com um `SKILL.md` no formato da seção 1. Uma boa skill tem:
1. Uma `description` clara de **quando** usar.
2. Passos numerados.
3. Regras do que **não** fazer.
4. Um exemplo pronto de entrada e saída.

Ideias de skills próprias: "legenda-fashion-store" (padrão aprovado de card e legenda), "post-poder-da-graca" (estrutura de devocional), "orcamento-smart-care" (resposta de orçamento no WhatsApp).

## 6. Backup no GitHub (conta wagnersdoliveira)

| Repositório | Tipo | O que guarda |
|---|---|---|
| https://github.com/wagnersdoliveira/engaja-ferramentas | **Privado** | Tudo o que foi personalizado: gerador de vídeo, skill gerar-video, contexto de marketing, atalhos, config modelo **sem chaves** e o passo a passo para reinstalar |
| https://github.com/wagnersdoliveira/MoneyPrinterTurbo | Fork (público) | Cópia do gerador de vídeo original |
| https://github.com/wagnersdoliveira/marketingskills | Fork (público) | Cópia das 51 skills originais |

**Chaves nunca vão para o GitHub** (Pixabay, OmniRoute). Elas ficam só no `config.toml` do PC. Para reinstalar, siga o README do `engaja-ferramentas`.

## 7. Vídeos (resumo)

- Saída: `E:\Engaja-Central\producao\videos\` (o arquivo `.log` com o mesmo nome mostra PRONTO ou FALHOU).
- Roteiros aprovados: `producao\videos\roteiros\`.
- A fila roda um vídeo por vez, cerca de 9 minutos cada, pela tarefa agendada **Engaja - Gerar Video**.
- O logo de cada marca entra sozinho, no topo e dentro da área segura. A legenda fica a 62% da altura, acima da faixa que o Instagram cobre.
- Painel visual pelo Mac: atalho **Abrir MoneyPrinter** na Mesa.
