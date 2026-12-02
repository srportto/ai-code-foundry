---
name: mensageria-sqs-kafka
description: "Referência de mensageria em apps Java/Spring Boot hexagonais — SQS (visibility timeout e renovação, DLQ com `RedrivePolicy`, mensagens em voo limitadas), SNS (fan-out para SQS: assinatura com DLQ, policy da fila, filtro, FIFO) e Kafka (ordenação por chave, consumer group, pause/resume, commit do concluído, retry/DLT, rebalance), idempotência transacional, outbox/inbox, replay controlado e ponto central de decisão de erro. Use em dúvida de ack/offset, DLQ, idempotência, retry de listener, backlog ou replay."
license: MIT
metadata:
  author: https://github.com/srportto/srportto
  version: "2.0.0"
  domain: messaging
  triggers: DLQ, SQS, SNS, fan-out, Kafka, idempotência, visibility timeout, consumer group, retry, listener, DLT, redrive, outbox, offset, ack, replay, backlog, pause, rebalance
  role: specialist
  scope: messaging
  output-format: code
  related-skills: arquitetura-limpa-java, criar-aplicacao-java, persistencia-jpa, monitoramento-java, resiliencia-controle-fluxo-java, testes-sistemas-java
---

# Mensageria SQS e Kafka

Garantias concretas de consumo e publicação em aplicações Java/Spring Boot hexagonais: **quando confirmar**,
**como limitar o trabalho em voo**, **como não duplicar efeitos** e **como recuperar** sem perder mensagens.
Mecanismos gerais de proteção (deadline, retry, breaker) estão em `resiliencia-controle-fluxo-java`; esta skill é
dona de ack, offset, DLQ/DLT, outbox e replay.

## Quando usar / Quando NÃO usar

- **Usar:** dúvida de ack/offset, DLQ, idempotência, retry de listener, backlog, replay, outbox, escolha de broker,
  publicação em SNS e fan-out SNS → SQS.
- **NÃO usar:** gerar aplicação nova → `criar-aplicacao-java`; dúvida de camada → `arquitetura-limpa-java`;
  o que logar → `monitoramento-java/references/logs-por-camada.md`; métricas de lag/backlog → `monitoramento-java`;
  deadline/retry/breaker gerais → `resiliencia-controle-fluxo-java`.

## Entradas

Broker (SQS, SNS → SQS, Kafka ou combinação); quem declara tópico, fila e assinatura; efeito do consumo (banco, HTTP, publicação); tolerância a duplicata e a perda;
tempo máximo de processamento; taxa de chegada e capacidade downstream; necessidade de ordem e de replay.

## Regras DEVE/NÃO DEVE (nível Crítico, não ajustáveis)

Definição completa em [checklist-mensageria](../revisao-de-codigo-java/references/checklist-mensageria.md) (ADR-TIME-0005 e ADR-TIME-0004):

1. `MSG-SQS-01` — **toda fila SQS nasce com DLQ + `RedrivePolicy`** (sem DLQ é Crítico), em Terraform, CLI e Floci local.
2. `ERR-MSG-01` — **ponto central de decisão de erro**: toda falha de consumo passa por um único ponto que decide
   confirmar, reentregar ou quarentenar; sem `try/catch` decidindo ack inline.
3. `MSG-ACK-01` — **ack/commit só depois do efeito durável** (ou da cópia durável em quarentena).
4. `MSG-VOO-01` — **poll mantido dentro de `max.poll.interval.ms`** com `pause`/`resume`; trabalho em voo limitado.
5. `MSG-DSC-01` — NÃO DEVE descartar (confirmar sem destino) mensagem inválida sem cópia durável em quarentena.
6. `MSG-KAF-01` — offset confirmado só do último registro concluído em sequência (sem auto-commit com processamento assíncrono).
7. `MSG-KAF-02` — produtor com `acks=all`, tópico com `replication.factor=3` e `min.insync.replicas ≥ 2`.
8. `MSG-OUT-01` — evento de domínio gravado na outbox na mesma transação do efeito.
9. `MSG-SNS-01` — assinatura SQS de tópico SNS com DLQ própria (`redrive_policy` na assinatura).
10. `RES-IDP-01` — idempotência persistida (restrição única na transação do efeito), nunca em memória (ADR-TIME-0007).

As regras `DEVERIA` (visibility timeout `MSG-SQS-02`, chave de partição `MSG-KAF-03`, relay `MSG-OUT-02`, replay
`MSG-RPL-01`, policy e filtro SNS) estão no checklist com severidade Importante e, quando `Ajustável: sim`, podem ser ajustadas por ADR do projeto.

## Garantias em uma tabela

| Pergunta | SQS (standard) | Kafka |
|---|---|---|
| Entrega | At-least-once; duplicatas possíveis | At-least-once com commit após o processamento |
| O que é "ack" | `DeleteMessage` com o receipt handle da entrega | Commit do offset **seguinte** ao último processado da partição |
| Ordem | Nenhuma na standard; FIFO ordena por `MessageGroupId` | Por partição (chave define a partição) |
| Trabalho em voo | Mensagens recebidas e não apagadas (invisíveis) | Registros já entregues pelo `poll` e ainda não commitados |
| Falha repetida | `RedrivePolicy` move para DLQ após `maxReceiveCount` | Política da aplicação (ex.: N tentativas → DLT) |
| Replay | Só da DLQ (redrive) ou reenvio manual | Reset de offset / novo grupo, dentro da retenção |

**Exactly-once tem fronteira.** Produtor idempotente e transações Kafka evitam duplicatas *dentro do Kafka*
(read-process-write entre tópicos). Elas **não** tornam exatamente-uma-vez um efeito externo (banco, HTTP,
e-mail). Para efeitos externos: idempotência persistida + outbox/inbox.

**SNS → SQS (fan-out)** também é at-least-once e tem dois pontos de perda: a DLQ da fila cobre falha do consumidor;
a **DLQ da assinatura** cobre falha de entrega do SNS para a fila. Uma fila por consumidor, policy da fila restrita
ao tópico e infraestrutura da fila no repositório do consumidor: [sns-fanout.md](references/sns-fanout.md).

## Onde a mensageria vive na arquitetura

Listener SQS e consumer Kafka são **driving adapters** em `infrastructure/messaging/`: recebem a mensagem,
chamam uma `port/in` e devolvem a decisão de ack ao ponto central. Produtor é **driven adapter** que implementa
uma `port/out`. O domínio nunca conhece o broker.

```mermaid
flowchart LR
    L[PedidoSqsListener / PedidoKafkaConsumer<br/>infrastructure/messaging] --> D[Decisão central<br/>confirmar / reentregar / quarentena]
    D --> U[ProcessarPedidoService<br/>application, idempotente]
    U --> P[(Banco: efeito + idempotência + outbox)]
    R[Relay da outbox] --> P
    R --> K[(Kafka / SNS)]
```


## Decisão

| Pergunta | Onde ler |
|---|---|
| Criar/revisar fila SQS, DLQ, visibility timeout, mensagens em voo | `references/sqs-dlq-redrive.md` |
| Falha no consumo: confirmar, reentregar ou quarentenar; `DefaultErrorHandler`/DLT | `references/erro-central-interceptor.md` |
| Produtor/consumidor Kafka: chave, `acks`, commit, poll, rebalance | `references/kafka-produtor-consumidor.md` |
| Ritmo de consumo, pausa por partição, backlog | `references/controle-consumo-java.md` |
| Duplicata, outbox/inbox, replay | `references/idempotencia-outbox-replay-java.md` |
| Publicar em SNS, fan-out SNS → SQS, assinatura, filtro, FIFO | `references/sns-fanout.md` |
| SQS × Kafka × RabbitMQ | `references/escolha-broker.md` |

## Passo a passo

- [ ] Escolha o broker (`references/escolha-broker.md`).
- [ ] SQS: crie a DLQ, obtenha o ARN, crie a fila com `RedrivePolicy` (Floci para AWS local).
- [ ] Centralize a decisão de erro; o listener só delega.
- [ ] Limite o trabalho em voo; mantenha o backlog no broker.
- [ ] Confirme (delete/commit) só após o efeito durável; Kafka: `pause`/`resume` e commit do concluído.
- [ ] Idempotência persistida e, para publicar eventos, outbox.
- [ ] Execute as provas da seção Validação.

## Saída

Código dos adapters de mensageria (`infrastructure/messaging/`), IaC/CLI da fila com DLQ, ponto central de
decisão de erro, configuração Kafka (YAML) e a prova executada (duplicatas, falha de envio à quarentena, limite
em voo).

## Idempotência, outbox e replay

- **Idempotência persistida**: chave + escopo (tenant) + hash/campos do payload + resultado, gravados **na mesma
  transação** do efeito quando estão no mesmo banco; a restrição única arbitra corridas entre instâncias. Mesma chave
  com payload diferente = conflito, nunca sobrescrita.
- **Outbox**: o evento é gravado na mesma transação do efeito; um relay publica em ordem (sequência), marca como
  publicado e aceita duplicatas (at-least-once). **Inbox/deduplicação** no consumidor fecha o ciclo.
- **Replay** de DLQ/outbox em **taxa limitada** e com o destino saudável; a quarentena tem retenção, dono e acesso
  controlado.

Detalhes e provas: [idempotência, outbox e replay](references/idempotencia-outbox-replay-java.md).


## Gotchas (erros comuns)

| Erro | Consequência | Correção |
|---|---|---|
| Fila SQS sem DLQ (`MSG-SQS-01`) | Mensagem venenosa reentrega para sempre | [sqs-dlq-redrive.md](references/sqs-dlq-redrive.md) |
| Assinatura SNS → SQS sem `redrive_policy` (`MSG-SNS-01`) | Falha de entrega do SNS descartada em silêncio | DLQ da assinatura ([sns-fanout.md](references/sns-fanout.md)) |
| Ack/commit antes do efeito durável (`MSG-ACK-01`) | Perda em queda | Confirmar só após efeito ou quarentena durável |
| Descarte genérico de mensagem "inválida" (`MSG-DSC-01`) | Dado de negócio some sem rastro | Quarentena durável e então confirmar |
| Receber mais mensagens do que processa (`MSG-VOO-01`) | Reentregas por visibility timeout, duplicatas | Limitar em voo; deixar backlog no broker |
| Parar o `poll()` durante processamento longo (`MSG-VOO-01`) | Rebalance, reprocessamento em cascata | `pause`/`resume` + poll contínuo; `max.poll.records` menor |
| Commit automático com processamento assíncrono (`MSG-KAF-01`) | Offset confirmado de trabalho não feito | Ack manual após conclusão |
| Idempotência em memória em produção (`RES-IDP-01`) | Duplica após reinício ou em várias instâncias | Restrição única no banco, na transação do efeito |
| `acks=all` com `min.insync.replicas=1` (`MSG-KAF-02`) | Perda se o líder cair | `min.insync.replicas ≥ 2` com RF 3 |
| Retry sem limite por partição | Partição travada por uma mensagem | Tentativas limitadas → DLT |
| Logar payload (`OBS-LOG-01`, NÃO DEVE, Crítico) | PII no log | Logar ids (`monitoramento-java`, logs) |


## Validação

- `java-revisor` (modo `auditoria`) verifica: DLQ + `RedrivePolicy` em toda fila; ponto central de decisão; ack só
  após efeito/quarentena; trabalho em voo limitado; idempotência persistida; poll mantido.
- **Provas executáveis** (`testes-sistemas-java`): duplicatas concorrentes e reinício sem efeito duplicado; falha
  de envio para DLQ/DLT sem confirmação; trabalho em voo nunca acima do limite; replay em taxa limitada. Referências:
  [ConsumidorKafkaLimitadoExternoIT](assets/exemplos/ConsumidorKafkaLimitadoExternoIT.java)
  e [ConsumidorSqsLimitadoExternoIT](assets/exemplos/ConsumidorSqsLimitadoExternoIT.java)
  (perfil `integracao`, Docker obrigatório).

## Guia de references

| Arquivo | Quando ler |
|---|---|
| [sqs-dlq-redrive.md](references/sqs-dlq-redrive.md) | Criar fila SQS com DLQ e `RedrivePolicy`, visibility timeout, mensagens em voo, Floci local |
| [erro-central-interceptor.md](references/erro-central-interceptor.md) | Decidir confirmar/reentregar/quarentenar; `DefaultErrorHandler` e DLT |
| [kafka-produtor-consumidor.md](references/kafka-produtor-consumidor.md) | Chave, `acks`, idempotência do produtor, consumer group, commit, poll, rebalance |
| [controle-consumo-java.md](references/controle-consumo-java.md) | Dimensionar consumo, pausa-por-partição, backlog no broker |
| [idempotencia-outbox-replay-java.md](references/idempotencia-outbox-replay-java.md) | Idempotência persistida, outbox/inbox, replay controlado |
| [sns-fanout.md](references/sns-fanout.md) | Publicar em tópico SNS ou consumir fila assinada em tópico: DLQ da assinatura, policy da fila, `filter_policy`, `raw_message_delivery`, FIFO, dono da infraestrutura |
| [escolha-broker.md](references/escolha-broker.md) | Escolher entre SQS, Kafka e RabbitMQ |

## Quem aplica o quê

| Situação | Use |
|---|---|
| Criar aplicação que nasce consumindo fila/publicando em Kafka | skill `criar-aplicacao-java` |
| Camada de uma classe de mensageria | skill `arquitetura-limpa-java` |
| Deadline, retry, breaker, limites gerais | skill `resiliencia-controle-fluxo-java` |
| Transação e restrição única com JPA | skill `persistencia-jpa` |
| Lag, idade do backlog, alertas | skill `monitoramento-java` |
| O que logar no consumer | skill `monitoramento-java` (`references/logs-por-camada.md`) |
| Implementar o mecanismo | agent `java-construtor` |
| Revisão de código de mensageria (DLQ, ponto central, ack) | agent `java-revisor` (modo `auditoria`) |

Fontes: [KafkaConsumer (javadoc 4.x)](https://kafka.apache.org/42/javadoc/org/apache/kafka/clients/consumer/KafkaConsumer.html),
[SQS visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html),
[SQS dead-letter queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html).
