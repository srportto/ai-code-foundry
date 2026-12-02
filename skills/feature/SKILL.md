---
name: feature
description: "Conduz uma feature Java do refinamento à revisão: refina a história, propõe a mudança (OpenSpec, se o projeto usar), implementa com java-construtor e revisa com java-revisor. Use quando o usuário digitar /foundry:feature."
argument-hint: "[história ou demanda]"
triggers: [user]
license: MIT
metadata:
  author: https://github.com/srportto/srportto
  version: "1.0.0"
  domain: workflow
---

# Feature

Conduza a feature em etapas, parando se uma etapa bloquear:

1. Refine a demanda com a skill `refinamento-de-historias`; só avance sem lacunas classificadas como Bloqueia.
2. Se o projeto usa OpenSpec (`openspec/` na raiz), proponha a mudança (`openspec` propose); senão, registre o
   plano em lista de tarefas. Se a mudança envolver decisão arquitetural, registre uma ADR (skill `adr`).
3. Acione o subagent `java-construtor` para implementar as tarefas.
4. Acione `java-revisor` em modo `tempestivo` durante a implementação e em modo `auditoria` ao fim.

Cada etapa segue a própria skill ou agent; esta skill só encadeia.

Entrada: $ARGUMENTS
