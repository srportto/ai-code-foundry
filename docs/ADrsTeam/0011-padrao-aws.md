# ADR-TIME-0011: Padrão de engenharia — AWS (AWS)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 11 AWS — `AWS`

## Contexto

Exposição de rede e identidade na AWS têm alto raio de impacto. Os combinados cobrem origem de tráfego, security groups, ownership e endpoints.

- Escopo: aplica-se a serviços na AWS.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-runtime-cloud.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 11 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0011) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `AWS-IAM-01` | Policy da aplicação com `Action` ou `Resource` curinga | NÃO DEVE | Crítico | não |
| `AWS-ENC-01` | Dado em repouso e em trânsito criptografado (S3, EBS, RDS, SQS, tópicos) | DEVERIA | Importante; Crítico com dado sensível | não |
| `AWS-S3-01` | Bucket S3 sem bloqueio de acesso público | NÃO DEVE | Crítico | não |
| `AWS-TAG-01` | Recurso AWS com tags de alocação de custo (serviço, time, ambiente) | DEVERIA | Importante | sim |
| `AWS-NET-01` | Serviço atrás de API Gateway exposto por LB ou IP público que contorne o gateway | NÃO DEVE | Crítico | não |
| `AWS-NET-02` | Security group do serviço aceitando entrada de `0.0.0.0/0` (ou `::/0`) | NÃO DEVE | Crítico | não |
| `AWS-NET-03` | Timeout de integração do gateway maior que o deadline do serviço e menor que o timeout do cliente | DEVERIA | Importante | não |
| `AWS-NET-04` | Health check do target group em HTTP na readiness da aplicação | DEVERIA | Importante | não |
| `AWS-NET-05` | `deregistration_delay` do target group menor que o tempo de encerramento da aplicação, ou default de 300 s acima do `terminationGracePeriodSeconds` | DEVERIA | Importante | não |
| `AWS-NET-06` | Stage do API Gateway com throttling e access log | DEVERIA | Importante | sim |
| `AWS-OWN-01` | Fila SQS ponto a ponto e sua DLQ declaradas no repositório do consumidor; produtor só com `sqs:SendMessage` no ARN recebido | DEVERIA | Importante | sim |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ AWS-NET-01**
```
resource "aws_lb" "pagamentos" { internal = false } # LB público: contorna o API Gateway
```

**✅ AWS-NET-01**
```
resource "aws_lb" "pagamentos" { internal = true } # só o API Gateway (VPC Link) alcança o serviço
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Segurança de rede por serviço, sem padrão | Nenhum esforço inicial | Serviço exposto à internet sem querer | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 4 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0011)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Mudança de conta/landing zone ou de provedor. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `AWS`.
