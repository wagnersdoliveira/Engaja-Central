---
name: notas-wagner
description: "Cria posts no padrão 'Notas' do Wagner Oliveira (estilo tweet de texto, 1080x1350, claro/escuro, foto dele, @wagneroliveiramusic, rodapé 'NOTAS · nº XX · Música e ministério'). Use quando pedirem 'nota', 'Notas', 'post de frase/tweet do Wagner' ou frases curtas sobre música, louvor, ministério ou voz para o perfil pessoal dele."
---

# Notas — Wagner Oliveira

Padrão visual aprovado em 25/11/2026 (referência: posts de texto estilo tweet). Marca: **Wagner Oliveira** (pessoal / música e ministério). Não usar para PMG, Engaja, Smart Care ou outras marcas.

## Arquivos
- `notas-template.html` — modelo (foto dele embutida; aceita `#tema=claro|escuro&num=05&t=texto`).
- `gerar_notas.py` — gera os PNGs em `E:\Engaja-Central\marcas\Wagner Oliveira\notas\`.
- Exemplos aprovados: `nota-01.png` a `nota-04.png` na mesma pasta.

## Como gerar
```powershell
cd E:\Engaja-Central\.agents\skills\notas-wagner
py gerar_notas.py --num 05 --tema claro --texto "Sua frase aqui"
# ou várias de uma vez:
py gerar_notas.py notas.json   # [{"num":"05","tema":"claro","texto":"..."}]
```
Nunca sobrescreve: se `nota-XX.png` existir, salva como `nota-XX-novo.png`.

## Regras de design (não mudar sem o Wagner pedir)
- 1080×1350, fundo liso: claro `#ffffff`/texto `#111` ou escuro `#111`/texto `#f4f4f4`. Alternar claro/escuro no feed.
- Topo: foto redonda 96 px + "Wagner Oliveira" (negrito) + "@wagneroliveiramusic" (cinza).
- Texto: Inter 68 px, alinhado à esquerda, sem emoji, sem destaque colorido.
- Rodapé: linha fina + "**NOTAS** · nº XX" à esquerda e "MÚSICA E MINISTÉRIO" à direita. Numeração sequencial (ver a maior existente na pasta).
- **Sem selo de verificado** (a conta não é verificada).

## Regras de texto
- 1 ideia por nota, até ~140 caracteres; frase dele, em PT-BR natural, sem clichê nem tom de coach.
- Temas: ensaio, repertório, banda, voz e aquecimento, teclado, coração do músico, liderança de louvor.
- Nunca copiar frases de outros criadores (a referência foi só de formato).
- Conteúdo de fé com respeito; nada que exponha a igreja, pessoas ou a família.
- Legenda do post: curta, 1 pergunta para comentar + 3–5 hashtags (#louvor #ministeriodelouvor #musicacrista #tecladista #vozevida).
