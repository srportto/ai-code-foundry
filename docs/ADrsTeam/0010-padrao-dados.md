# ADR-TIME-0010: Padrão de engenharia — Dados (PostgreSQL e DynamoDB) (DAD)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 10 Dados (PostgreSQL e DynamoDB) — `DAD`

## Contexto

Persistência é onde defeito vira perda de dado. Os combinados cobrem transação, locking, paginação, N+1, migrations, unicidade e padrões de acesso no DynamoDB.

- Escopo: aplica-se a serviços com persistência; regras `DAD-DDB-*` só para DynamoDB.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-dados.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 18 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0010) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `DAD-NMU-01` | Número de queries por requisição não cresce com o tamanho da lista (sem N+1) | DEVERIA | Importante | não |
| `DAD-EAG-01` | Sem `FetchType.EAGER` em coleção e sem `@Data` em entidade | DEVERIA | Importante | sim |
| `DAD-PAG-01` | Paginar consulta com `JOIN FETCH` de coleção (o Hibernate pagina em memória) | NÃO DEVERIA | Importante | não |
| `DAD-TRX-01` | Chamar método `@Transactional` por auto-invocação (`this.metodo()`), em que a transação é ignorada | NÃO DEVERIA | Importante; Crítico se a atomicidade protege dinheiro ou estoque | não |
| `DAD-UNQ-01` | Unicidade é arbitrada por unique constraint na migration, não por `existsBy` seguido de `save` | DEVE | Crítico | não |
| `DAD-LCK-01` | Atualização concorrente do mesmo agregado protegida por `@Version` ou lock explícito, com conflito mapeado para 409 | DEVERIA | Importante | não |
| `DAD-RPL-01` | Ler de réplica para decisão de negócio ou para read-your-writes | NÃO DEVE | Crítico | não |
| `DAD-MIG-01` | Migration expand/contract compatível com a versão em execução; sem `ddl-auto: update` em produção | DEVERIA | Importante; Crítico se remove ou renomeia coluna usada pela versão em execução | não |
| `DAD-POL-01` | Soma de réplicas máximas × pool + jobs + admin cabe no orçamento do banco, com timeout de aquisição definido | DEVERIA | Importante | não |
| `DAD-IDX-01` | Criar índice em tabela existente sem `CREATE INDEX CONCURRENTLY` (PostgreSQL) ou Online DDL (MySQL) | NÃO DEVERIA | Importante | não |
| `DAD-DDB-01` | `Scan` no código da aplicação; acesso só por `GetItem`/`Query` em chave ou GSI | NÃO DEVE | Crítico | não |
| `DAD-DDB-02` | `Query` paginada por `LastEvaluatedKey` com `Limit`; sem carregar todas as páginas em memória | DEVERIA | Importante | não |
| `DAD-DDB-03` | Criação única e atualização concorrente usam escrita condicional (`attribute_not_exists` ou versão) | DEVE | Crítico | não |
| `DAD-DDB-04` | `BatchWriteItem`/`BatchGetItem` reprocessa `UnprocessedItems`/`UnprocessedKeys` com backoff e limite de tentativas | DEVE | Crítico | não |
| `DAD-DDB-05` | Ler de GSI (eventualmente consistente) para decisão que exige read-your-writes | NÃO DEVERIA | Importante | não |
| `DAD-DDB-06` | Chave de partição com cardinalidade alta e distribuição uniforme (sem status, data ou constante como PK) | DEVERIA | Importante | sim |
| `DAD-DDB-07` | Tabela de produção com PITR e deletion protection; TTL para dado expirável | DEVERIA | Importante | sim |
| `DAD-DDL-01` | Schema em produção só por migration versionada: sem `spring.jpa.hibernate.ddl-auto` `update`/`create`/`create-drop` fora de perfil local/test | NÃO DEVE | Crítico | não |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ DAD-DDB-02**
```
table.query(cond).items().stream().toList(); // carrega todas as páginas em memória
```

**✅ DAD-DDB-02**
```
table.query(r -> r.queryConditional(cond).limit(50).exclusiveStartKey(cursor)); // uma página por vez, com cursor
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Deixar o ORM decidir tudo | Nenhum esforço inicial | N+1, lost update e migrations destrutivas chegam à produção | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 6 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0010)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Mudança de banco ou de padrão de acesso dominante. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `DAD`.
