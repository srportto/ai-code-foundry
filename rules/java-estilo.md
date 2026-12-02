---
trigger: glob
globs: "**/*.java"
description: Estilo mínimo ao editar código Java
---

# Estilo Java

- Java 25 sem `--enable-preview`; prefira records, `sealed` e pattern matching quando simplificarem o código.
- Comentários em português; nomes de classes e métodos descrevem intenção (sem `Helper`/`Util` genéricos).
- Imutabilidade por padrão; `Optional` só como retorno; exceções com causa preservada.
- Antes de concluir uma mudança: revise com `/foundry:revisar` (subagent `java-revisor`).
- Detalhes: skills `qualidade-codigo-java`, `java-moderno` e `revisao-de-codigo-java`.
