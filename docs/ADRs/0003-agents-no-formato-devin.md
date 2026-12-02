# ADR-0003: Agents apenas com campos suportados pelo Devin

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-02
- **Responsáveis:** mantenedores do ai-code-foundry

## Contexto

Os agents usavam campos do Claude Code (`tools` capitalizadas, `effort`, `permissionMode`, `memory`, `isolation`, `background`, `color`, `skills`).

## Decisão

Frontmatter com **somente** `name`, `description`, `model` (aliases `opus`/`sonnet`) e `allowed-tools` (minúsculas: `read`, `grep`, `glob`, `edit`, `exec`; subagent não recebe `ask_user_question`). As skills antes listadas em `skills:` aparecem no corpo, em "Skills relevantes". Agents de análise não recebem `edit`/`exec` desnecessários; `java-revisor` não edita código.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Manter campos extras | Compatível com Claude Code | Campos ignorados silenciosamente pelo Devin; falsa sensação de restrição | Restrição real só via `allowed-tools` |

## Consequências

- **Ganhos:** Comportamento previsível no Devin; menor privilégio por agent.
- **Perdas aceitas:** Sem `permissionMode: plan`, o limite é só `allowed-tools`.

## Evidência e verificação

`python scripts/validar.py` verifica a parte automatizável desta decisão.

## Gatilhos de revisão

Devin adotar campos novos de subagent (ex.: skills pré-carregadas).

## Referências

- https://docs.devin.ai/cli/extensibility
