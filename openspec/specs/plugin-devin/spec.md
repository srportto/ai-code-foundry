# plugin-devin Specification

## Purpose
O repositório é um plugin do Devin CLI (`foundry`) que distribui skills, subagents, rules e hooks, sem vínculo com catálogos anteriores.

## Requirements
### Requirement: Manifesto do plugin
O repositório SHALL ter `.devin-plugin/plugin.json` com `name` em minúsculas (`foundry`) e `skills` apontando para um caminho existente.

#### Scenario: Manifesto válido
- **WHEN** `python scripts/validar.py` roda
- **THEN** não reporta erro de `plugin.json`

### Requirement: Skills no padrão do Devin
Cada `skills/<nome>/SKILL.md` MUST ter `name` igual à pasta, `description` com até 1024 caracteres dizendo quando usar, no máximo 500 linhas, e todo arquivo de `references/` (um nível) linkado a partir do `SKILL.md`. Skills de workflow SHALL usar `triggers: [user]`.

#### Scenario: Reference órfã
- **WHEN** existe `references/x.md` sem link no `SKILL.md`
- **THEN** o validador falha apontando o arquivo

### Requirement: Subagents no formato do Devin
Cada `agents/<nome>.md` SHALL declarar somente `name`, `description`, `model` e `allowed-tools`, com ferramentas em `read|edit|grep|glob|exec`, e citar as skills relevantes no corpo. Todo agent de análise MUST seguir o menor privilégio.

#### Scenario: Campo não suportado
- **WHEN** um agent declara `permissionMode`
- **THEN** o validador falha apontando o campo

### Requirement: Hooks portáveis e inofensivos
`hooks.json` SHALL usar apenas eventos do Devin e scripts existentes em `hooks/`. Hooks MUST ler JSON do stdin, tolerar entrada vazia e só bloquear (exit 2) comandos destrutivos óbvios.

#### Scenario: Push forçado para main
- **WHEN** `guarda_exec.py` recebe `git push --force origin main`
- **THEN** sai com código 2 e `decision: block`

### Requirement: Sem resquícios do catálogo anterior
Skills, agents, rules e hooks MUST NOT citar `exj`, `examples/java`, `validation/java`, `docs/catalogo` nem `.claude/skills`.

#### Scenario: Link legado
- **WHEN** uma skill linka `examples/java/...`
- **THEN** o validador falha
