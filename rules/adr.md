---
trigger: model_decision
description: Use ao tomar decisão arquitetural (nova tecnologia, contrato público, estilo de consistência, limite global de proteção) ou ao revisar código num projeto que tem ADRs
---

# ADRs

- Antes de decidir, procure ADRs aceitas em `docs/ADRs/` (ou `docs/adr/`, `adr/`) e respeite-as.
- Decisão difícil de reverter sem ADR → registre uma com `/foundry:adr` (template único em `docs/ADRs/0000-template.md`).
- ADR `Substituída` não vale: siga a substituta. Contradição entre ADRs aceitas deve ser reportada, não resolvida em silêncio.
- Em code review, cite `ID (ADR-NNNN)` e preencha a seção "Conformidade com ADRs".
