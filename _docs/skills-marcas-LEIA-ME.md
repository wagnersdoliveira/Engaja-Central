# Skills de marca — Wagner Oliveira (VS Code / Claude Code / Antigravity)

10 skills, uma por marca, prontas para `.claude/skills/`. Carregam sozinhas quando o nome da marca aparece no pedido — é o mesmo mecanismo que já roda no VS Code hoje.

## O que tem aqui
```
.claude/skills/
  marca-pmg-group/SKILL.md
  marca-pmg-flexo/SKILL.md
  marca-pmg-narrow/SKILL.md
  marca-tizza-tecnologia/SKILL.md
  marca-vp-filmes/SKILL.md
  marca-engaja-empresas/SKILL.md
  marca-fashion-store/SKILL.md
  marca-smart-care/SKILL.md
  marca-wagner-oliveira/SKILL.md
  marca-poder-da-graca/SKILL.md
```

## Como instalar
1. Extraia este zip.
2. Copie a pasta `.claude` inteira para dentro de `E:\Engaja-Central` no PC de casa (mesmo lugar que o VS Code (Remote-SSH) e o Antigravity já leem hoje). Se já existir uma pasta `.claude\skills` lá, não sobrescreva sem conferir — mescle só as 10 pastas `marca-*` novas.
3. No VS Code (qualquer máquina conectada via Remote-SSH ao `engaja-casa`), rode **Developer: Reload Window**.
4. Teste pedindo algo citando uma marca, por exemplo: "monta um card pra Fashion Store" ou "escreve uma legenda pra Engaja Empresas".

## O que mudei em relação ao prompt que você colou no Gem do Gemini
- **Smart Care**: adicionei o aviso de que a bio do Instagram ainda diz "celulares", mas o escopo real é só computador/notebook/Mac — a correção é na bio, não na skill.
- **Wagner Oliveira**: tirei a instrução de "perguntar qual perfil" — já está confirmado que a identidade A (marfim/carvão/dourado) é do Instagram pessoal (documento já existe no projeto) e a B (navy/dourado) é do @wagneroliveiramusic. Não é conflito, são dois perfis.
- Mantive marcados como `[CONFIRMAR]` os hex que não existem em nenhum registro: PMG Group, PMG Flexo, PMG Narrow, Tizza Tecnologia e VP Filmes. Não inventei nenhum código.

## Pendente, por sua conta
- Depois de testar e aprovar, mover as regras antigas do Antigravity (`.agents/rules/marca-*.md`) para `_arquivado`, pra não carregar tudo em dobro.
- Me mandar o manual oficial da PMG (ou confirmar os hex) quando tiver, pra eu fechar as 4 skills que ainda estão com `[CONFIRMAR]`.
