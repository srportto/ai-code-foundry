# ADR-TIME-0016: Padrão de engenharia — Redução de custo (CUS)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 16 Redução de custo — `CUS`

## Contexto

Custo cresce em silêncio: retenção sem fim, escala sem teto, tráfego via NAT. Os combinados cobrem retenção, lifecycle, teto de autoscaling, endpoints e dimensionamento medido.

- Escopo: aplica-se a serviços na AWS.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-custo.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 7 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0016) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `CUS-RET-01` | Log group sem retenção definida | NÃO DEVERIA | Importante | não |
| `CUS-LIF-01` | S3 de temporários, logs e artefatos ou ECR sem lifecycle | NÃO DEVERIA | Importante | não |
| `CUS-ESC-01` | Autoscaling sem teto coerente com o downstream | NÃO DEVERIA | Importante | não |
| `CUS-NAT-01` | S3 e DynamoDB de subnet privada por gateway endpoint, não por NAT | DEVERIA | Importante | sim |
| `CUS-RSZ-01` | `requests` com base em medição (p95 e margem) | RECOMENDADO | Menor | sim |
| `CUS-EBS-01` | Volume `gp3` onde `gp3` atende | RECOMENDADO | Menor | sim |
| `CUS-NPR-01` | Ambiente não produtivo com schedule de desligamento ou escala a zero | RECOMENDADO | Menor | sim |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ CUS-RET-01**
```
resource "aws_cloudwatch_log_group" "app" {} # sem retention_in_days
```

**✅ CUS-RET-01**
```
resource "aws_cloudwatch_log_group" "app" { retention_in_days = 30 }
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Revisar custo só na fatura | Nenhum esforço inicial | Surpresa mensal e retenção infinita de logs | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 0 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0016)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Mudança de contrato de custo ou de provedor. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `CUS`.
