---
name: refatorar
description: "Refatora código Java (refactorings do Fowler, comportamento preservado) com o subagent refatorador-java e revisa o diff resultante com java-revisor. Use quando o usuário digitar /foundry:refatorar."
argument-hint: "[código ou refactoring desejado]"
triggers: [user]
license: MIT
metadata:
  author: https://github.com/srportto/srportto
  version: "1.0.0"
  domain: workflow
---

# Refatorar

Acione o subagent `refatorador-java` com a entrada abaixo (refactoring do Fowler, comportamento preservado,
testes antes e depois). Em seguida acione `java-revisor` em modo `tempestivo` sobre o diff resultante.

Entrada: $ARGUMENTS
