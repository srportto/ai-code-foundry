# ADR-TIME-0009: Padrão de engenharia — Runtime JVM em container (JVM)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 09 Runtime JVM em container — `JVM`

## Contexto

A JVM em container precisa respeitar limites de CPU/memória e receber sinais. Os combinados cobrem coletor, memória, OOM, encerramento gracioso e imagem.

- Escopo: aplica-se a serviços implantados em container.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-runtime-cloud.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 16 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0009) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `JVM-PRB-01` | Liveness depender de serviço externo — a queda da dependência reinicia todas as réplicas | NÃO DEVERIA | Importante | não |
| `JVM-MEM-01` | Limite de memória do container acima do heap, dimensionado por `MaxRAMPercentage`, sem `-Xmx` acima do limite | DEVERIA | Importante | não |
| `JVM-IMG-01` | Dockerfile multi-stage: imagem de runtime só com JRE, sem Maven nem JDK | DEVERIA | Importante | sim |
| `JVM-IMG-02` | Imagem final roda com usuário não-root | DEVERIA | Importante | não |
| `JVM-TAG-01` | Imagem com tag `latest` (ou sem tag) em produção | NÃO DEVERIA | Importante | não |
| `JVM-SHD-01` | `server.shutdown: graceful` configurado e `terminationGracePeriodSeconds` maior que `preStop` + `timeout-per-shutdown-phase` | DEVERIA | Importante | não |
| `JVM-PRB-02` | Readiness acoplada a dependência compartilhada por todas as réplicas ou a métrica de carga | NÃO DEVERIA | Importante | não |
| `JVM-PRB-03` | Deployment sem `livenessProbe` e `readinessProbe` separadas | NÃO DEVE | Crítico | não |
| `JVM-RES-01` | Container sem `resources.requests` e `resources.limits` | NÃO DEVERIA | Importante | não |
| `JVM-GC-01` | Coletor de lixo declarado explicitamente em container com menos de 2 CPUs ou menos de 1792 MB | DEVERIA | Importante | sim |
| `JVM-CPU-01` | CPU efetiva da JVM coerente com o container: `limits.cpu` ≥ 1 vCPU, ou sem limite de CPU com `-XX:ActiveProcessorCount` explícito | DEVERIA | Importante | sim |
| `JVM-OOM-01` | JVM encerra em `OutOfMemoryError` (`-XX:+ExitOnOutOfMemoryError` ou `CrashOnOutOfMemoryError`) | DEVERIA | Importante | não |
| `JVM-OOM-02` | Heap dump, quando habilitado, gravado em volume com espaço ≥ heap e permissão do usuário não-root | DEVERIA | Importante | sim |
| `JVM-SIG-01` | `ENTRYPOINT` em shell form ou script sem `exec java` (o shell vira PID 1 e o SIGTERM não chega à JVM) | NÃO DEVE | Crítico | não |
| `JVM-STA-01` | `startupProbe` (ou `startPeriod` no ECS) com orçamento maior ou igual à subida medida com o limite de CPU de produção | DEVERIA | Importante | não |
| `JVM-MGT-01` | Porta de management coerente: probes, `HEALTHCHECK` e scrape apontam para a porta em que o Actuator realmente expõe | DEVERIA | Importante | não |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ JVM-SIG-01**
```
ENTRYPOINT java -jar app.jar # shell form: o shell vira PID 1
```

**✅ JVM-SIG-01**
```
ENTRYPOINT ["java", "-jar", "/app/app.jar"] # exec form
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Imagem e flags por serviço | Nenhum esforço inicial | JVM mata o pod por OOM ou ignora SIGTERM | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 2 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0009)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Mudança de runtime de container ou de versão do JDK. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `JVM`.
