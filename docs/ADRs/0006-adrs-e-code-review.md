# ADR-0006: ADRs do repositório e code review guiado por ADR

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-02
- **Responsáveis:** mantenedores do ai-code-foundry

## Contexto

Existiam dois templates de ADR (padrão e decisão) e o review só consultava ADRs do projeto alvo, sem tratar ADR substituída, conflitos ou decisão sem ADR.

## Decisão

ADRs deste repositório ficam em `docs/ADRs/` com `0000-template.md` único (campo `Tipo: decisão | padrão`); a cópia distribuída está em `skills/adr-padroes-java/assets/adr-template.md` e o validador exige que sejam idênticas. O code review (`revisao-de-codigo-java` + `java-revisor`) descobre ADRs do projeto em `docs/ADRs/`, `docs/ADrsTeam/`, `docs/adr/`, `adr/` ou `docs/architecture/decisions/`, usa também as ADRs de time embutidas (ADR-0010), só as `Aceita`, resolve conflitos por regra (ver `references/revisao-guiada-por-adr.md`), emite a seção "Conformidade com ADRs" e recomenda ADR quando há decisão arquitetural sem registro.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Dois templates | Cada um enxuto | Divergência e duplicação | Um template com seções opcionais basta |

## Consequências

- **Ganhos:** Review rastreável a decisões registradas.
- **Perdas aceitas:** Template único tem seções condicionais.

## Evidência e verificação

`python scripts/validar.py` verifica a parte automatizável desta decisão.

## Gatilhos de revisão

ADRs do projeto adotarem formato incompatível com o template.

## Referências

- https://docs.devin.ai/cli/extensibility
