---
name: criar-app
description: "Cria aplicação Java hexagonal com o subagent java-construtor (skill criar-aplicacao-java) e audita o resultado com java-revisor em modo auditoria. Use quando o usuário digitar /foundry:criar-app."
argument-hint: "[nome] [pacote] [variante: rest|crud|sqs|kafka|...]"
triggers: [user]
license: MIT
metadata:
  author: https://github.com/srportto/srportto
  version: "1.0.0"
  domain: workflow
---

# Criar aplicação

Acione o subagent `java-construtor` com a entrada abaixo; ele segue a skill `criar-aplicacao-java` (variante,
nome e pacote vêm da entrada ou são perguntados por ele). Ao fim, acione `java-revisor` em modo `auditoria` sobre
a app gerada e relate o veredicto sem suavizá-lo. Esta skill não repete os passos de `criar-aplicacao-java`.

Entrada: $ARGUMENTS
