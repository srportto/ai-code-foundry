## Why
O repositório era o "catálogo EXJ" (Java/Spring, Maven, comandos `/exj:*`). O foco passou a ser distribuir skills, agents, hooks e rules compatíveis com o Devin CLI corporativo.

## What Changes
- Plugin Devin (`foundry`): `.devin-plugin/plugin.json`, `rules/`, `hooks.json` + `hooks/`.
- Agents reescritos no formato Devin (`name`, `description`, `model`, `allowed-tools`).
- Comandos viram skills (`revisar`, `refatorar`, `criar-app`, `feature`, `adr`).
- Remoção de `examples/`, `validation/java`, `docs/catalogo`, `docs/superpowers`, `.docs`, histórico OpenSpec do catálogo.
- Skills autocontidas (exemplos em `assets/exemplos/`), frontmatter padronizado.
- ADRs consolidadas em `docs/ADRs/` (template único) e code review guiado por ADR.
- Validador `scripts/validar.py` e testes de hooks.

## Impact
Skills, agents, specs OpenSpec (`plugin-devin` nova; `revisao-guiada-por-adr` ampliada), documentação raiz.
