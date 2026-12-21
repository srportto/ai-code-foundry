# ai-code-foundry — instruções para agentes

Repositório que distribui **skills, subagents, rules e hooks** para o **Devin CLI** (plugin `foundry`).
Sem relação com catálogos ou plugins anteriores. Fonte da decisão: [docs/ADRs](docs/ADRs/README.md).

## Idioma

Respostas, documentação, ADRs e **comentários de código em português (PT-BR)**. Ficam em inglês: nomes de campos,
comandos, identificadores, termos técnicos consagrados e exemplos que são nativamente ingleses (ver ADR-0007).

## Mapa do repositório

| Caminho | Conteúdo |
|---|---|
| `.devin-plugin/plugin.json` | Manifesto do plugin (`name: foundry`) |
| `skills/<nome>/SKILL.md` | Skills (+ `references/`, `assets/`, `evals/evals.json`) |
| `agents/<nome>.md` | Subagents no formato Devin (`name`, `description`, `model`, `allowed-tools`) |
| `rules/*.md` | Rules com `trigger` (`always_on`, `glob`, `model_decision`, `manual`) |
| `hooks.json` + `hooks/*.py` | Hooks portáveis (Python stdlib); testes em `hooks/teste_hooks.py` |
| `docs/ADRs/` | ADRs do repo; `0000-template.md` é o template único |
| `docs/ADrsTeam/` | ADRs de padrão do time (16 assuntos, `Aceita`, geradas por `scripts/gerar_adrs_time.py` a partir do registro); cópia embutida em `skills/revisao-de-codigo-java/assets/adrs-time/` |
| `docs/ADRsPixauto/` | ADRs do Pix Automático: regras `PXA-*` com vigência, `README.md` (índice e agenda) e `checklist-validacao.md`; a cópia embutida em `skills/pix-automatico-regras/assets/adrs-pixauto/` é gerada |
| `docs/01-pix-auto-documentacao-vigente/` | Documentação do Pix Automático, débito automático e Pix comum: fonte dos fluxos (desenhos em Mermaid) |
| `docs/00-normas-gerais-vigentes/` | Normas do BCB vigentes (PDF, sem zip), com resumo e agenda de vigência |
| `docs/01-todos-books-spi/` | Books do SPI em pastas `vX.Y.Z` (sem zip) |
| `docs/02-pix-automatico-notebookLM/` | Pistas do NotebookLM: referência de leitura, nunca norma |
| `scripts/sincronizar_pixauto.py` | Gera a cópia embutida do conhecimento Pix Automático em `skills/pix-automatico-regras/assets/` |
| `docs/devin-compat.md` | Tabela de compatibilidade com o Devin CLI e fontes |
| `scripts/validar.py` | Validador (rode antes de qualquer commit) |
| `openspec/` | Specs e changes do próprio repo (OpenSpec) |

## Regras de contribuição

1. **Skill:** pasta = `name`; `description` diz *quando usar* (≤ 1024 caracteres); `SKILL.md` ≤ 500 linhas;
   `references/` com um nível, cada arquivo linkado no `SKILL.md` com "quando ler"; reference > 300 linhas abre
   com `## Sumário`; mudou a skill → atualize `evals/evals.json`.
2. **Agent:** só os campos do Devin; ferramentas em minúsculas (`read`, `grep`, `glob`, `edit`, `exec`); menor
   privilégio (agent de análise não recebe `exec`/`edit` sem necessidade); skills relevantes ficam no corpo.
3. Não há comandos/skills de workflow (`/foundry:*`); o usuário aciona agents e skills de conhecimento diretamente
   (ex.: pedir revisão ao subagent `java-revisor`). Se um workflow voltar, mantenha-o fino e com `triggers: [user]`.
4. **ADRs:** decisão relevante → ADR em `docs/ADRs/` com o template; o template distribuído em
   `skills/adr-padroes-java/assets/adr-template.md` deve ser **idêntico** ao `0000-template.md`.
5. **Code review** é guiado por ADR: `skills/revisao-de-codigo-java/references/revisao-guiada-por-adr.md`.
6. Hooks nunca dependem de rede; só lembram ou bloqueiam o óbvio; falha de hook não pode quebrar a sessão.
7. Não reintroduzir referências ao catálogo anterior (o validador falha em `exj`, `examples/java`, etc.).
8. **Pix Automático:** mudou norma, book, fluxo ou ADR `PXA` em `docs/` → rode `python scripts/sincronizar_pixauto.py`
   e depois `python scripts/validar.py`. A cópia em `skills/pix-automatico-regras/assets/` nunca é editada à mão.
   Regra `PXA` nova ou alterada entra na tabela da ADR e no `checklist-validacao.md`, com ID e vigência.

## Verificação

```bash
python scripts/validar.py
python -m unittest discover -s hooks -p "teste_*.py"
```

## Mudanças maiores

Use OpenSpec: `openspec/changes/<nome>/` com proposal, design e tasks; arquive ao concluir.
