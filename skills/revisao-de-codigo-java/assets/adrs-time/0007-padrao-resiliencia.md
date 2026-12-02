# ADR-TIME-0007: Padrão de engenharia — Resiliência (RES)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 07 Resiliência — `RES`

## Contexto

Fila, espera e retry sem limite transformam lentidão em queda. Os combinados cobrem limites explícitos, deadline, retry com backoff/jitter, idempotência, fallback honesto e paginação.

- Escopo: aplica-se a serviços com dependência remota, fila ou executor.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-contrato-http.md`, `checklist-testes-resiliencia.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 14 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0007) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `RES-PAG-01` | Listagem REST é paginada com tamanho padrão e teto de página; feed ou export grande usa cursor | DEVERIA | Importante | sim |
| `RES-FIL-01` | Fila, buffer ou executor tem capacidade explícita — sem limite, o pico vira `OutOfMemoryError` e latência ilimitada | DEVE | Crítico em fluxo com carga externa | não |
| `RES-ESP-01` | Espera e chamada remota têm timeout — dependência lenta prende threads/conexões até esgotar | DEVE | Crítico em chamada remota | não |
| `RES-RTY-01` | Retry é limitado, com backoff + jitter, só para erro transitório e em uma camada — senão amplifica a carga sobre quem já falha | DEVE | Crítico | não |
| `RES-IDP-01` | Efeito sujeito a repetição (cobrança, pedido, evento) tem idempotência persistida na transação do efeito | DEVE | Crítico | não |
| `RES-FBK-01` | Fallback inventar sucesso de negócio (pagamento "aprovado", estoque "reservado") | NÃO DEVE | Crítico | não |
| `RES-LIM-01` | Todo limite declara unidade, escopo e motivo; toda rejeição tem métrica | DEVERIA | Importante | sim |
| `RES-DLN-01` | Deadline e tempo restante medidos com tempo monotônico (`System.nanoTime`) | DEVERIA | Importante | não |
| `RES-INT-01` | Interrupção é restaurada (`Thread.currentThread().interrupt()`), nunca engolida nem convertida em retry | DEVERIA | Importante | não |
| `RES-TMO-01` | Timeout de cada I/O é derivado do deadline restante; tentativas e backoff cabem no prazo do chamador | DEVERIA | Importante | sim |
| `RES-CBK-01` | Circuit breaker conta só falha técnica (timeout, 5xx, conexão), não erro de negócio nem 4xx | DEVERIA | Importante | sim |
| `RES-BLK-01` | Limite por dependência (bulkhead, pool) é dimensionado pela soma das réplicas contra a capacidade do recurso | DEVERIA | Importante | sim |
| `RES-EVL-01` | Executar bloqueio (JDBC, `Thread.sleep`, I/O síncrono) em thread de event loop reativo | NÃO DEVERIA | Importante | não |
| `RES-QTA-01` | Quota distribuída usa operação atômica no coordenador, identidade confiável e comportamento definido quando o limitador falha | DEVE | Crítico | não |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ RES-PAG-01**
```
return repositorio.findAll(); // devolve a tabela inteira
```

**✅ RES-PAG-01**
```
return repositorio.findAll(PageRequest.of(pagina, Math.min(tamanho, 100)));
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Confiar no timeout padrão das bibliotecas | Nenhum esforço inicial | Threads e filas crescem sem limite sob dependência lenta | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 6 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0007)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Incidente de saturação ou mudança de SLO. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `RES`.
