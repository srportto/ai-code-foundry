# ADR-0002: Adotar o padrão de skill do Devin/agentskills.io

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-02
- **Responsáveis:** mantenedores do ai-code-foundry

## Contexto

As skills carregavam metadados proprietários (sufixo "Uso: agent X … não carregar proativamente", links para `examples/` e `docs/catalogo`).

## Decisão

Cada skill é `skills/<nome>/SKILL.md` com `name` igual à pasta e `description` em PT-BR dizendo **quando usar**; `SKILL.md` ≤ 500 linhas; `references/` (um nível, todo arquivo linkado no `SKILL.md` com "quando ler"), `assets/`, `evals/evals.json`. Campos Devin opcionais: `argument-hint`, `model`, `allowed-tools`, `triggers`. `metadata.*` é livre. Skills de workflow (`/foundry:revisar` etc.) usam `triggers: [user]`.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Manter o formato anterior | Sem retrabalho | Incompatibilidade e links quebrados | Objetivo é compatibilidade 100% |

## Consequências

- **Ganhos:** Skills portáveis entre Devin, Claude Code e outras ferramentas que seguem o padrão.
- **Perdas aceitas:** Remover metadados exige reescrita das descriptions.

## Evidência e verificação

`python scripts/validar.py` verifica a parte automatizável desta decisão.

## Gatilhos de revisão

Devin documentar limites de tamanho ou novos campos obrigatórios.

## Referências

- https://docs.devin.ai/cli/extensibility
