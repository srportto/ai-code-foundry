# ADR-TIME-0008: Padrão de engenharia — Concorrência (CON)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 08 Concorrência — `CON`

## Contexto

Concorrência mal controlada causa estado corrompido e vazamento de recursos. Os combinados cobrem memória compartilhada, threads virtuais e propagação de contexto.

- Escopo: aplica-se a código com concorrência explícita.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-testes-resiliencia.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 4 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0008) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `CON-PRM-01` | Permissão/recurso de concorrência só é liberado no fim do trabalho assíncrono | DEVE | Crítico | não |
| `CON-VTH-01` | Com virtual threads, recurso escasso (pool de conexões, quota externa) é protegido por admissão com timeout antes do recurso | DEVERIA | Importante | não |
| `CON-TLS-01` | Contexto por tarefa em `ScopedValue`, não em `ThreadLocal` mutável sem `remove()` | DEVERIA | Importante | sim |
| `CON-SHD-01` | Encerramento recusa trabalho novo, drena o que está em andamento até um prazo e relata pendências | DEVERIA | Importante | não |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ CON-PRM-01**
```
semaforo.release(); executor.submit(tarefa); // libera a permissão antes do trabalho terminar
```

**✅ CON-PRM-01**
```
executor.submit(() -> { try { tarefa.run(); } finally { semaforo.release(); } }); // libera só no fim
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Concorrência ad hoc por serviço | Nenhum esforço inicial | Cada serviço reinventa limites e perde contexto entre threads | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 1 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0008)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Mudança de modelo de execução (ex.: adoção ampla de threads virtuais). Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `CON`.
