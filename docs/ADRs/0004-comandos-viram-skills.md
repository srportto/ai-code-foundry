# ADR-0004: Comandos viram skills invocáveis pelo usuário

- **Status:** Substituída por ADR-0009
- **Tipo:** decisão
- **Data:** 2026-12-02
- **Responsáveis:** mantenedores do ai-code-foundry

## Contexto

O Devin CLI não define pasta `commands/`; slash commands vêm de skills (`/<plugin>:<skill>`).

## Decisão

Os antigos comandos viram skills finas com `triggers: [user]`: `revisar`, `refatorar`, `criar-app`, `feature`, `adr`. O comando de avaliação específico do catálogo foi descartado.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Manter `commands/` | Nada a migrar | Ignorado pelo Devin | Não funciona no alvo |

## Consequências

- **Ganhos:** Fluxos disponíveis como `/foundry:*`.
- **Perdas aceitas:** Skills de workflow podem crescer; mantê-las finas.

## Evidência e verificação

`python scripts/validar.py` verifica a parte automatizável desta decisão.

## Gatilhos de revisão

Devin introduzir formato próprio de comandos.

## Referências

- https://docs.devin.ai/cli/extensibility
