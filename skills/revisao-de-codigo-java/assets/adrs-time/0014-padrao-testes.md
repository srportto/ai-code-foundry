# ADR-TIME-0014: Padrão de engenharia — Testes (TST)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 14 Testes — `TST`

## Contexto

Teste que só prova o caminho feliz não protege o comportamento. Os combinados cobrem casos de teste, evidência executada (nunca `-DskipTests` como prova), Docker em integração e provas de concorrência, falha e recuperação.

- Escopo: vale para todo serviço do time.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-testes-resiliencia.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 8 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0014) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `TST-CAS-01` | Teste cobre feliz + borda + erro, com nome descritivo e sem depender de ordem ou de estado de outro teste | DEVERIA | Importante | sim |
| `TST-EVD-01` | Veredicto exige evidência executada por categoria (compilação, unitários, integração, carga) com comando e contagem; `-DskipTests` nunca aprova | DEVE | Crítico | não |
| `TST-EVD-02` | Proteção de resiliência é provada nas três famílias: concorrência, falha e recuperação | DEVE | Crítico | não |
| `TST-SLP-01` | `Thread.sleep` como sincronização em teste (ou em produção só para o teste esperar) | NÃO DEVERIA | Importante | sim |
| `TST-INT-01` | Comportamento de banco ou broker real (SQL do dialeto, lock, ack/offset, DLQ) é provado com o componente real (Testcontainers) | DEVERIA | Importante | não |
| `TST-EVD-03` | Perfil de integração sem Docker termina em falha; ausência de infraestrutura nunca vira verde | DEVE | Crítico | não |
| `TST-MCK-01` | Teste Spring Boot 4 usa `@MockitoBean`/`@MockitoSpyBean`; `@MockBean`/`@SpyBean` foram removidos | DEVE | Crítico | não |
| `TST-ARQ-01` | Regra de dependência entre camadas (`EST-DEP-01`) é provada por teste de arquitetura (ArchUnit) que falha com o import proibido | DEVERIA | Importante | sim |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ TST-EVD-01**
```
mvn verify -DskipTests # build verde como evidência
```

**✅ TST-EVD-01**
```
mvn clean verify # testes executados; pendências declaradas no relatório
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Cobertura percentual como meta única | Nenhum esforço inicial | Teste de implementação que passa e não detecta defeito | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 4 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0014)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Mudança de ferramenta de testes ou de pipeline. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `TST`.
