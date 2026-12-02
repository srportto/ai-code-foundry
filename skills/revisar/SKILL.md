---
name: revisar
description: "Revisa código Java com o subagent java-revisor. Primeiro argumento define o modo: `tempestivo` (padrão, feedback rápido sobre diff) ou `auditoria` (veredicto antes de merge). Use quando o usuário digitar /foundry:revisar ou pedir revisão de código Java."
argument-hint: "[tempestivo|auditoria] [escopo: arquivos, diff ou PR]"
triggers: [user]
license: MIT
metadata:
  author: https://github.com/srportto/srportto
  version: "1.0.0"
  domain: workflow
---

# Revisar

Acione o subagent `java-revisor` com a entrada abaixo. Modo: primeiro argumento (`tempestivo` ou `auditoria`);
sem argumento, use `tempestivo`. O agent aplica `revisao-de-codigo-java`, lê as ADRs do projeto (ver
`docs/ADRs` e `revisao-de-codigo-java`) e abre só as references do assunto.

Esta skill é fina: não repete checklists, que ficam em `revisao-de-codigo-java`.

Entrada: $ARGUMENTS
