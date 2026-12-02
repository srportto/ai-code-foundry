---
name: adr
description: "Registra decisão arquitetural ou gera ADRs de padrão de engenharia com o subagent arquiteto-sistemas. Use quando o usuário digitar /foundry:adr, pedir para registrar uma decisão, ou quando o code review apontar decisão arquitetural sem ADR."
argument-hint: "[padroes|design] [assunto ou decisão]"
triggers: [user]
license: MIT
metadata:
  author: https://github.com/srportto/srportto
  version: "1.0.0"
  domain: workflow
---

# ADR

Acione o subagent `arquiteto-sistemas` com o pedido abaixo, escolhendo a variante:

- **Padrões de engenharia** (regras que o code review vai cobrar, checklist de PR, padrões de um serviço):
  variante `padroes`, que aplica `adr-padroes-java`.
- **Decisão arquitetural** (tecnologia, topologia, consistência, proteção ou contrato): variante `design`, com o
  template único `docs/ADRs/0000-template.md` deste repositório (cópia distribuída em `assets/adr-template.md` de
  `adr-padroes-java`); o ADR traz alternativas, trade-offs e gatilhos de revisão.

Local de gravação no projeto alvo: `docs/ADRs/` (se já existir `docs/ADRs/`, mantenha essa pasta). Atualize o
índice `README.md` da pasta.

Entrada: $ARGUMENTS
