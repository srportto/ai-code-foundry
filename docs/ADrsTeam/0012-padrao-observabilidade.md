# ADR-TIME-0012: Padrão de engenharia — Observabilidade (OBS)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 12 Observabilidade — `OBS`

## Contexto

Sem log estruturado, métricas corretas e trace propagado, investigar incidente vira adivinhação. Os combinados cobrem log sem dado sensível, nível coerente, MDC, cardinalidade, Counter vs Gauge e traceparent.

- Escopo: vale para todo serviço do time.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-logs-arquitetura.md`, `checklist-observabilidade.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 9 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0012) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `OBS-LOG-01` | Logar dado sensível (senha, token, CPF, cartão, payload com PII), em qualquer nível | NÃO DEVE | Crítico | não |
| `OBS-LOG-02` | Log de falha traz contexto para investigar sem reproduzir (ids de negócio, etapa) e a causa como último argumento | DEVERIA | Importante | sim |
| `OBS-LOG-03` | Nível coerente com a severidade real do evento (`error` exige ação, `warn` degradação, `info` marco de negócio) | RECOMENDADO | Menor | sim |
| `OBS-LOG-04` | Log estruturado em JSON com `traceId` e ids de negócio no MDC (campos, não texto da mensagem) | DEVERIA | Importante | sim |
| `OBS-CRD-01` | `traceId`, id de negócio ou valor livre virar label de métrica (explosão de cardinalidade) | NÃO DEVERIA | Importante | não |
| `OBS-MET-01` | Contagem cumulativa (eventos, erros, rejeições) é Counter, não Gauge | DEVERIA | Importante | não |
| `OBS-TRC-01` | `traceparent` (W3C Trace Context) é propagado em chamadas HTTP e mensagens entre serviços | DEVERIA | Importante | sim |
| `OBS-ALR-01` | Alerta por consumo do orçamento de erro do SLO (burn rate), com duração `for` e runbook | DEVERIA | Importante | sim |
| `OBS-SMP-01` | Amostragem de trace definida por ambiente (probabilidade ou tail sampling); 100% só fora de produção | DEVERIA | Importante | sim |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ OBS-LOG-01**
```
log.info("login {} senha {}", email, senha); // dado sensível em log
```

**✅ OBS-LOG-01**
```
log.info("login iniciado usuarioId={}", usuarioId);
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Logs em texto livre | Nenhum esforço inicial | Correlação manual entre serviços e vazamento de PII | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 1 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0012)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Troca de stack de observabilidade. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `OBS`.
