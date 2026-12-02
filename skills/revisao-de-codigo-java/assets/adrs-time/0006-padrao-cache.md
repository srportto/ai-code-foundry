# ADR-TIME-0006: Padrão de engenharia — Cache (CCH)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 06 Cache — `CCH`

## Contexto

Cache sem TTL, sem proteção de stampede ou que esconde falha vira fonte de dado errado. Os combinados cobrem TTL, serialização, queda do cache e chave.

- Escopo: aplica-se só quando há cache (Redis/Valkey, Caffeine etc.).
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-cache.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 7 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0006) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `CCH-FAL-01` | Cache indisponível enviar todo o tráfego ao banco (cascata sob falha) | NÃO DEVERIA | Importante | não |
| `CCH-TTL-01` | Toda entrada de cache tem TTL, com jitter para não expirar em onda | DEVERIA | Importante | não |
| `CCH-SER-01` | Valor do cache serializado em JSON (`GenericJacksonJsonRedisSerializer`), nunca serialização Java | DEVERIA | Importante | não |
| `CCH-ENT-01` | Cache guarda DTO/resposta, não entidade JPA | DEVERIA | Importante | sim |
| `CCH-STM-01` | Chave quente é protegida contra stampede (recomputação única por chave) | DEVERIA | Importante | sim |
| `CCH-SRC-01` | Usar o cache como fonte de decisão de negócio crítica (saldo, estoque, autorização de pagamento) | NÃO DEVE | Crítico | não |
| `CCH-ENB-01` | `@Cacheable`/`@CacheEvict` exigem `@EnableCaching` na configuração | DEVERIA | Importante | sim |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ CCH-TTL-01**
```
redis.opsForValue().set(chave, valor); // sem TTL
```

**✅ CCH-TTL-01**
```
redis.opsForValue().set(chave, valor, Duration.ofMinutes(10));
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Cache sem política explícita | Nenhum esforço inicial | Dado velho indefinido e quedas em cascata quando o cache cai | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 1 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0006)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Troca de tecnologia de cache ou mudança de requisito de frescor. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `CCH`.
