# ADR-TIME-0005: Padrão de engenharia — Mensageria (Kafka, SQS, SNS) (MSG)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 05 Mensageria (Kafka, SQS, SNS) — `MSG`

## Contexto

Mensagem perdida ou duplicada é incidente silencioso. Os combinados cobrem ack/commit só após efeito durável, DLQ com redrive, trabalho em voo limitado, outbox, replay controlado e fan-out SNS→SQS.

- Escopo: aplica-se só quando há Kafka, SQS ou SNS; regras `MSG-SQS-*`, `MSG-KAF-*` e `MSG-SNS-*` valem apenas para a tecnologia correspondente.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-mensageria.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 17 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0005) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `MSG-ACK-01` | Ack/commit só depois do efeito durável ou da cópia durável em quarentena — senão há perda silenciosa | DEVE | Crítico | não |
| `MSG-SQS-01` | Toda fila SQS nasce com DLQ e `RedrivePolicy`, inclusive local (Floci) | DEVE | Crítico | não |
| `MSG-VOO-01` | Trabalho em voo é limitado e o poll é mantido (`pause`/`resume`) dentro de `max.poll.interval.ms` | DEVE | Crítico | não |
| `MSG-DSC-01` | Descartar (confirmar sem destino) mensagem inválida ou não processável sem cópia durável em quarentena | NÃO DEVE | Crítico | não |
| `MSG-KAF-01` | Offset confirmado é só o do último registro concluído em sequência; sem auto-commit quando o processamento é assíncrono | DEVE | Crítico | não |
| `MSG-KAF-02` | Produtor com `acks=all` e tópico com `replication.factor=3` e `min.insync.replicas` ≥ 2 | DEVE | Crítico | não |
| `MSG-KAF-03` | Chave de partição é o id de negócio cuja ordem importa (pedido, conta, agregado) | DEVERIA | Importante | sim |
| `MSG-SQS-02` | Visibility timeout maior que o processamento típico, ou renovado (`ChangeMessageVisibility`) em processamento longo | DEVERIA | Importante; Crítico se o efeito não é idempotente | não |
| `MSG-OUT-01` | Evento de domínio é gravado na outbox na mesma transação do efeito e publicado por um relay | DEVE | Crítico | não |
| `MSG-OUT-02` | Relay da outbox não segura conexão do banco durante a publicação e remove publicados após a retenção | DEVERIA | Importante | sim |
| `MSG-RPL-01` | Replay de DLQ/DLT só após a correção da causa, em taxa limitada, com destino saudável e idempotência | DEVERIA | Importante | não |
| `MSG-SNS-01` | Assinatura SQS de tópico SNS tem DLQ própria (`redrive_policy` na assinatura) | DEVE | Crítico | não |
| `MSG-SNS-02` | Policy da fila aceita `sns:SendMessage` só do tópico assinado (`aws:SourceArn`) | DEVERIA | Importante | não |
| `MSG-SNS-03` | Filtrar por `filter_policy` na assinatura em vez de receber tudo e descartar no consumidor | DEVERIA | Importante | sim |
| `MSG-SNS-04` | Formato entregue coerente com a desserialização: `raw_message_delivery = true` ou desembrulho explícito do envelope | DEVERIA | Importante | não |
| `MSG-SNS-05` | Tópico FIFO publica com `MessageGroupId` = id de negócio da ordem e deduplicação definida | DEVERIA | Importante | sim |
| `MSG-SNS-06` | Fila, DLQ, assinatura e policy da fila no repositório do consumidor; o produtor só declara o tópico | DEVERIA | Importante | sim |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ MSG-SQS-01**
```
resource "aws_sqs_queue" "pagamentos" {} # sem redrive_policy
```

**✅ MSG-SQS-01**
```
resource "aws_sqs_queue" "pagamentos" { redrive_policy = jsonencode({ deadLetterTargetArn = aws_sqs_queue.pagamentos_dlq.arn, maxReceiveCount = 5 }) }
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Ack antes do efeito para simplificar | Nenhum esforço inicial | Perda silenciosa de mensagem quando o processo cai entre ack e efeito | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 8 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0005)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Adoção de novo broker ou mudança de garantia de entrega. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `MSG`.
