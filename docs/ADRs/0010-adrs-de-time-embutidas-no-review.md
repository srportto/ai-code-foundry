# ADR-0010: ADRs de time embutidas na skill de code review

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-02
- **Responsáveis:** mantenedores do ai-code-foundry

## Contexto

As ADRs de time (`docs/ADrsTeam`) moram neste repositório, mas o `java-revisor` roda no projeto alvo, onde só `skills/` é instalado pelo plugin: o revisor não alcançava as ADRs de time. Além disso, a numeração das ADRs de time (0001–0016 por assunto) colidia com a numeração sequencial das ADRs dos projetos, e as 16 ADRs estavam `Proposta`, logo ignoradas como regra.

## Decisão

- Uma cópia das ADRs de time (16 ADRs, índice e `checklist-pr.md`) é **embutida** em `skills/revisao-de-codigo-java/assets/adrs-time/`, gerada por `scripts/gerar_adrs_time.py` e verificada pelo validador (cópia idêntica).
- ADRs de time passam a ser citadas como `ADR-TIME-NNNN`; ADRs do projeto continuam `ADR-NNNN`.
- Precedência: ADR do projeto `Aceita` > ADR de time embutida > registro de regras. Ajuste só em regra `Ajustável: sim`, por ADR do projeto que cite `ID (ADR-TIME-NNNN)`.
- As 16 ADRs de time foram promovidas a `Aceita` por decisão do mantenedor; o `checklist-pr.md` é o gate de PR (no modo `auditoria`, linha DEVE/NÃO DEVE violada reprova).
- O hook de sessão lista as ADRs de time localizando-as pelo caminho do próprio script.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Copiar `docs/ADrsTeam` manualmente para cada projeto | Sem duplicação no plugin | Depende de disciplina; revisor cego se esquecerem | Pedido: review segue as ADRs de time sempre |
| Manter `Proposta` e ignorar | Nenhum compromisso | O review não aplica o combinado do time | Decisão do mantenedor |

## Consequências

- **Ganhos:** o review segue as ADRs de time em qualquer projeto, com citação sem ambiguidade.
- **Perdas aceitas:** cópia duplicada no repositório (guardada pelo validador); mudança de registro exige regenerar.

## Gatilhos de revisão

Time rejeitar uma ADR de time (passa a `Descontinuada`), ou o Devin CLI passar a expor `docs/` do plugin ao agente.

## Referências

- [0006-adrs-e-code-review.md](0006-adrs-e-code-review.md), [0008-adrs-de-time.md](0008-adrs-de-time.md)
