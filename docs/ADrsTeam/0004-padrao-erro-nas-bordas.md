# ADR-TIME-0004: Padrão de engenharia — Erro nas bordas (REST, listener, publisher) (ERR)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 04 Erro nas bordas (REST, listener, publisher) — `ERR`

## Contexto

O erro tratado em um ponto central, com causa preservada e contrato HTTP consistente, evita falha engolida e respostas incoerentes. Os combinados cobrem exceções de domínio, status por origem, Problem Details, validação e rejeição por quota/saturação.

- Escopo: vale para todo serviço do time.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-contrato-http.md`, `checklist-correcao.md`, `checklist-mensageria.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 8 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0004) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `ERR-HTTP-01` | Status pela origem do erro: 400 sintaxe (JSON ilegível, header ausente, tipo incompatível); 422 validação de campo (`@Valid`, `ConstraintViolation`) e regra de negócio (`BusinessException`); 413 corpo acima do limite; 500 técnico sem vazar causa | DEVE | Crítico | sim |
| `ERR-HTTP-02` | Erro HTTP é montado só no handler central (`@RestControllerAdvice`) com Problem Details (RFC 9457) | DEVERIA | Importante | não |
| `ERR-VAL-01` | Entrada do cliente é validada com Bean Validation no record de request e `@Valid` no controller | DEVERIA | Importante | sim |
| `ERR-HTTP-03` | Rejeição por quota do cliente responde 429 e por saturação do serviço 503, ambos com `Retry-After`; nunca 500 | DEVERIA | Importante | sim |
| `ERR-CAU-01` | Exceção relançada preserva a causa e diz o que estava sendo feito, com id da operação | DEVE | Crítico | não |
| `ERR-EXC-01` | Erro de domínio é exceção específica e não checada (`*NaoEncontradoException`, `BusinessException`); `orElseThrow` recebe a exceção | DEVERIA | Importante | sim |
| `ERR-CAT-01` | `catch (Exception)` ou `catch (Throwable)` fora do ponto central de erro | NÃO DEVERIA | Importante; Crítico se engole a falha (sem relançar nem registrar e segue como sucesso) | não |
| `ERR-MSG-01` | Falha de consumo passa por um ponto central que decide confirmar, reentregar ou quarentenar | DEVE | Crítico | não |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ ERR-CAT-01**
```
try { processar(m); ack(m); } catch (Exception e) { log.warn("falhou"); } // engole e segue como sucesso
```

**✅ ERR-CAT-01**
```
// deixe a exceção subir ao ponto central de decisão de erro (retry, DLQ ou quarentena)
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Tratar erro em cada controller/listener | Nenhum esforço inicial | Respostas divergentes, `catch (Exception)` espalhado e falha engolida | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 3 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0004)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Mudança de padrão de contrato de erro (ex.: nova versão da RFC) ou de plataforma de mensageria. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `ERR`.
