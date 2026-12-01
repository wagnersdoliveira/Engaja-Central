# Relatório de Sincronização Semanal — Engaja Central

**Semana:** 24/11 a 30/11/2026 · **Executado em:** 30/11/2026, 23h (rotina automática) · **Por:** Claude (Cowork)
**Regras seguidas:** nada apagado, movido ou sobrescrito; vídeos não copiados; cópia só para caminho que não existia; cada cópia conferida por hash MD5. Nenhum arquivo existente foi alterado, então não houve backup em `_backups/` nesta rodada.

## Como os dois ambientes estão hoje (fato verificado)

- **Engaja Central** e **VS Code de casa** são a mesma pasta: `E:\Engaja-Central` no PC de casa (i7). O VS Code de outros computadores abre essa pasta por Remote-SSH. Então tudo que está no Engaja Central já está no VS Code — não existe uma segunda cópia para comparar.
- As fontes externas que ainda alimentam o trabalho são: **Google Drive** (`G:\Meu Drive`) e o **backup do outro computador** no Drive (`G:\Outros computadores\Meu computador` — Desktop, Documentos e Downloads). Esta rodada puxou dessas fontes o que faltava.

## Resumo

| Item | Quantidade |
|---|---|
| Documentos/código/dados **novos** na semana (sem caches e repositórios de terceiros) | 357 |
| Documentos/código/dados **atualizados** na semana | 16 |
| Imagens/legendas geradas na semana (contadas, já estão no Engaja) | 3.695 (2.693 em `producao\videos` e `producao\_trabalho` = frames de vídeo) |
| Vídeos — ignorados por regra | 88 no Engaja + 14 nos Downloads do outro computador |
| Áudios (narrações TTS, músicas) — só contados | 137 |
| Copiados para o Engaja Central nesta rodada | **5** (3 imagens + 2 diretrizes) |
| Conflitos (duas versões) | 1 |
| Pendências para você | 6 |

## 1. Copiado para o Engaja Central

| Destino | Arquivo | Origem | Conferência |
|---|---|---|---|
| `marcas\PMG NARROW\materiais_base_criacao\` | NARROW_sala_limpa_HD.png (6,1 MB) | Downloads do outro computador (26/11 e 30/11 — as duas cópias eram idênticas, copiei uma) | MD5 igual |
| `marcas\PMG FLEXO\materiais_base_criacao\` | FLEXO_sala_limpa_foto_nova_HD.png (6,1 MB) | Downloads do outro computador (30/11) | MD5 igual |
| `GESTAO-CENTRAL\Controle-de-Sincronizacao\a-classificar\2026-11-30\` | Logo para Videos.png (22 KB) | Downloads do outro computador (30/11) | MD5 igual — **não sei de qual marca é**; classifique |
| `marcas\Engaja Empresas\` | diretrizes-openbot.md | Google Doc "Diretrizes OpenBot - Engaja Empresas.md" (28/11) | texto completo |
| `marcas\Smart Care\` | diretrizes-openbot.md | Google Doc "Diretrizes OpenBot - Smart Care Campinas.md" (28/11) | **cópia parcial** — o conector cortou o final da seção 5; marcado no arquivo |

## 2. Já estava sincronizado (conferido, nada a fazer)

- `CANAIS-LOUVOR-BIBLIA-CONTEUDO.md` (30/11): a cópia da raiz do Engaja é idêntica (mesmo MD5) à que está no Drive em `05 Tecnologia & IA\OmniRoute\Engaja-Central\...`. O Google Doc "Canais de louvor, histórias bíblicas e conteúdo (30/11/2026)" é a versão Docs do mesmo material.
- Todo o trabalho feito direto no PC de casa nesta semana (cards PMG Flexo, Smart Care, Wagner Oliveira, Daya Cornieri, skills, ferramentas) já está no Engaja Central = VS Code.

## 3. Conflito (as duas versões foram mantidas)

- **Marcas d'água da Daya Cornieri** (branca e vinho): a versão do Drive (`Meu Drive\Daya Cornieri\`, 26/11 15:46) e a do Engaja (`engaja-empresas\clientes\daya-cornieri\`, 27/11 08:56) têm o mesmo tamanho, mas conteúdo binário diferente. A do Engaja é mais nova; provavelmente só foi salva de novo. Não mexi em nenhuma.

## 4. O que precisa de você

1. **Logo para Videos.png** — diga de qual marca é para eu mover de `a-classificar` para a pasta certa.
2. **Diretrizes Smart Care** — confira o final do Google Doc e complete o `.md` se faltou algo (ou peça que eu complete).
3. **Google Doc "Documento sem título" (27/11)** — é uma letra de louvor (repertório). Não copiei: letra de música não entra no meu processo de cópia. Se quiser no Engaja, exporte você (Arquivo > Fazer download > .txt) para `producao\musicas\`.
4. **Git do Engaja Central sem histórico** — em 26–27/11 o `.git` foi recriado (o antigo está em `.git-antigo`). Hoje o branch `main` tem **zero commits** e 2.128 arquivos sem registro. O GitHub (`wagnersdoliveira/Engaja-Central`) não está recebendo nada. Isso é o maior risco de continuidade desta semana: se o disco E: falhar, não há cópia versionada. Recomendo um primeiro commit (conferindo antes que `.env`, `credentials.json`, `client_secret.json` e `storage.sqlite` estão no `.gitignore`). Não fiz porque altera configuração do projeto.
5. **Decisões da semana passada continuam abertas** (estrutura de pastas em maiúsculas x `marcas\`/`producao\`, CloudFlow.pdf, versão do ferramentas-disponiveis.pdf). Enquanto isso não for decidido, continuo usando o padrão que o `CLAUDE.md` define (`marcas\<Marca>\` e `producao\<Marca>\`).
6. **Arquivo `nul` na raiz** (27/11, 0 KB) — nome reservado do Windows, criado por algum script por engano. Não atrapalha, mas pode travar ferramentas de backup/git. Apagar só com sua autorização.

## 5. Ignorados de propósito

- **Vídeos** (regra da rotina): 88 no Engaja (60 em `producao\videos`, 11 em `producao\_teste`, demais em marcas) e, nos Downloads do outro computador, reels da PMG (`PMG_Reel_Do_Ponto_a_Gondola_Group`, `PMG_Reel_Registro_Group`), `processador-como-e-feito`, `erro-silencioso-quebra-de-objecao-de-preco`, `Laranja.mp4` etc. Roteiros e JSONs desses vídeos já estão no Engaja (`producao\videos\roteiros`, `_ferramentas\guia-tecnico\exemplos`).
- **Áudios** (narrações `pt-BR-*Neural`, "Audio do texto do Diego.mp3", "Foi o meu sonho que cresceu.mp3"): mesmo critério da semana passada.
- **Instaladores e pacotes**: Ninite, RustDesk, AMD Adrenalin, Reaper, `Kit_GTA_6_com_Claude_v3.zip` (400 MB, Drive).
- **Caches e terceiros**: `_repos`, `node_modules`, `.venv`, `.git`, `_backups`, `.claude`, `_uv-*`, `_browser_profile`, `memory\` (813 mil arquivos fora da contagem).

## 6. Produção da semana, por empresa (documentos novos/atualizados)

**PMG**
- PMG Flexo — carrossel "O que o clichê faz" (26/11): 7 lâminas HTML, legenda, instruções de fotos e relatório em `producao\PMG FLEXO\2026-11-26\carrossel-o-que-o-cliche-faz\`; `marcas\PMG FLEXO\layout-carrossel.md`.
- Fotos de sala limpa Flexo e Narrow trazidas do outro computador (seção 1).

**Engaja Empresas**
- Cliente **Daya Cornieri**: 12 posts, capa do Facebook, Reel de dezembro e marcas d'água em `engaja-empresas\clientes\daya-cornieri\` (25–27/11).
- `engaja-empresas\venda-de-cards\engaja-prospeccao-cards.xlsx` (25/11).
- Exemplos e template do `guia-tecnico` com estilo Engaja (27/11); diretrizes do OpenBot (copiadas hoje).

**Smart Care**
- 24/11: oferta de suporte remoto (textos de divulgação, grupos de Facebook de Campinas) e vídeo "pegadinhas do notebook" (legenda + voz).
- 26–27/11: vídeo "processador — como é feito" (roteiro e scripts em `producao\_trabalho\video-smartcare-processadores\`), legenda "limpar pasta temp" (27/11); diretrizes do OpenBot (copiadas hoje).

**Fashion Store** — nada novo nesta semana.

**Wagner Oliveira**
- Cards de 25/11 (`card-o-saber-da-voz`, `card-bruna-style`, `card-farias-style`), legendas de novembro, gerador de PNG; cards antigos arquivados em `producao\_arquivado\Wagner Oliveira\cards-antigos-2026-11-25\`.
- Skills novas: `notas-wagner`, `voz-wagner`.
- `CANAIS-LOUVOR-BIBLIA-CONTEUDO.md` (30/11) e letra "Vença as Perseguições" em `producao\musicas\`.

**O Poder da Graça** — nada novo além do que veio na semana passada.

**Na Mira de Campinas** — nada criado ou alterado.

**Geral / infraestrutura**
- `CLAUDE.md`, `AGENTS.md`, `MAPA-ENGAJA-CENTRAL.md` atualizados (27–28/11).
- Ferramentas novas: `guia-tecnico` (gerador de vídeo validado), `brave-debug`, `cortes-virais.ps1`, `receber-fotos`, `yt-dlp`.
- `producao\_teste\2026-11-30\`: dashboard dinâmico e captura de frames (teste de vídeo "erro silencioso").

## 7. Diferenças entre os ambientes

| Engaja Central (E:) | VS Code de casa | Drive / outro computador |
|---|---|---|
| referência | mesma pasta, sem diferença | após esta rodada: só ficam fora os itens ignorados (seção 5) e o "Documento sem título" (pendência 3) |
