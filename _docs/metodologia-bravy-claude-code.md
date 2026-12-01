# Claude Code · Do Zero ao Agente (Bravy School)
> Anotações oficiais da aula ao vivo da Bravy School compiladas em 20/11/2026.

---

## 1. O Conceito Central: Perguntar não é Executar
- **Chat Comum (Navegador):** Responde e aconselha, roda no navegador, reseta memória, você copia/cola o trabalho manual.
- **Claude Code (Máquina/Terminal):** Lê arquivos, roda comandos, constrói, memória em disco, integra com WhatsApp/CRM/financeiro. A IA executa com sua permissão.
- *O chat dá conselho. O Claude Code entrega o resultado pronto.*

---

## 2. Os 4 Pilares da Pasta `.claude`
Tudo o que uma operação autônoma precisa fica concentrado na pasta raiz `.claude`:
1. **`CLAUDE.md` (A Base):** Briefing de quem é você, empresa, produtos, regras de comunicação e restrições. Carregado em toda sessão.
2. **`memory.md` (Memória Viva):** O que não pode esquecer (preferências, decisões, regras duradouras). Nível avançado: espelhar no Obsidian em grafo.
3. **`skills/` (As Habilidades):**
   - Simples: apenas `SKILL.md` (descreve o procedimento).
   - Avançada: `SKILL.md` + pasta `scripts/` (onde mora o código Python/Bash que realmente executa na ferramenta).
4. **`agents/` (Os Funcionários Virtuais):** Arquivos Markdown que combinam contexto, tom, memória e as skills que aquele funcionário tem permissão de usar.

---

## 3. A Tríade: Agent, Skill e Tool
- **Agent = O Funcionário** (ex: Ana do Financeiro, Sofia do Atendimento).
- **Skill = A Habilidade** (ex: saber calcular DRE/DFC, saber qualificar lead de WhatsApp).
- **Tool = A Ferramenta** (ex: API do Conta Azul, API do WhatsApp, banco de dados).
> *Um agente sem skill é o "Carlos" (contratado, mas não entrega nada). Uma skill sem tool sabe o que fazer, mas não tem braço mecânico para alcançar o sistema externo.*

---

## 4. O Framework FPCL (Como Pedir para a IA)
Nunca mande a IA executar direto de primeira. Use o método **FPCL**:
* **F — Falar de forma humanizada:** Fale no seu vocabulário real, com contexto claro.
* **P — Planejar antes de criar:** Exija: *"Antes de criar, me mostre o plano detalhado."* Economiza tokens e evita retrabalho.
* **C — Confrontar o plano:** Critique o plano antes de aprovar (*"Achei superficial", "faltou prever caso de erro", "ajuste o tom"*). É aqui que a entrega vira sênior.
* **L — Liberar para execução:** Só após o plano ser confrontado e aprovado, autorize a criação e os scripts.

---

## 5. Case Prático da Aula: Agente Ana (Financeiro Sênior)
- **Agente:** `agents/ana.md` (autonomia total para DRE e DFC).
- **Skill:** `skills/conta-azul/` com manual em `SKILL.md`.
- **Script:** `skills/conta-azul/scripts/` (autenticação OAuth2 e endpoints de lançamentos).
- **Credenciais:** Isoladas em arquivo `.env` / config da skill.
