# ADR-0009: Remover as skills de workflow (/foundry:*)

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-02
- **Responsáveis:** mantenedores do ai-code-foundry

## Contexto

A ADR-0004 converteu os antigos comandos em cinco skills finas invocáveis pelo usuário (`revisar`, `refatorar`, `criar-app`, `feature`, `adr`). Elas só encadeavam agents e skills que já existem, sem conteúdo próprio.

## Decisão

Remover as cinco skills de workflow. O usuário aciona diretamente os subagents (ex.: `java-revisor`, `java-construtor`, `refatorador-java`, `arquiteto-sistemas`) e as skills de conhecimento. O plugin não expõe slash commands `/foundry:*`; permanece a convenção de que um workflow futuro seria uma skill fina com `triggers: [user]`.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Manter os workflows | Atalhos curtos | Camada extra sem conteúdo; roteamento duplicado | Pedido do time: simplificar |

## Consequências

- **Ganhos:** menos superfície a manter; agents e skills são a única interface.
- **Perdas aceitas:** sem atalhos `/foundry:revisar` etc.; o modo `tempestivo`/`auditoria` do `java-revisor` passa a ser pedido em texto.

## Gatilhos de revisão

Demanda recorrente por um fluxo encadeado que exija atalho.

## Referências

- [0004-comandos-viram-skills.md](0004-comandos-viram-skills.md)
