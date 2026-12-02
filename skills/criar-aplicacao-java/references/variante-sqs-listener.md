# Variantes: sqs-listener e sqs-para-banco

Leia este arquivo quando a aplicação **consome uma fila SQS**: `sqs-listener` (o efeito é naturalmente idempotente,
ex.: upsert por chave) ou `sqs-para-banco` (efeito gravado com **idempotência persistida** na mesma transação). Efeito
sujeito a repetição exige idempotência **persistida** (`RES-IDP-01`, DEVE, não ajustável): deduplicação em memória não
vale (perde-se no restart e não vale entre réplicas); serve no máximo como otimização. As regras de DLQ, `RedrivePolicy`,
ack e erro central vivem em [mensageria-sqs-kafka](../../mensageria-sqs-kafka/SKILL.md) — aqui está só o que
acrescentar ao `assets/esqueleto`.

## O que adicionar sobre `assets/esqueleto`

**Dependência:** o exemplo executável do repositório usa o AWS SDK v2 direto (`software.amazon.awssdk:sqs`, ver
`assets/exemplos/` desta skill e o `pom.xml` do projeto). Se preferir Spring Cloud AWS, confira antes a versão compatível com Spring Boot 4
(não validada neste repositório). Para `sqs-para-banco`, some `spring-boot-starter-data-jpa` e o driver — ver
[variante-crud-banco](variante-crud-banco.md).

```xml
<dependency>
    <groupId>software.amazon.awssdk</groupId>
    <artifactId>sqs</artifactId>
    <!-- versão: use a versão compatível com o Spring Boot do projeto -->
</dependency>
```

**Pacotes novos:** `domain/port/in/Processar<Evento>UseCase`, `application/usecase/*`,
`infrastructure/messaging/{Sqs<Evento>Listener, <Evento>ErrorInterceptor}` e `infrastructure/config/SqsConfig`
(cliente com timeouts explícitos). Em `sqs-para-banco`: `domain/port/out/<Entidade>RepositoryPort` +
`infrastructure/persistence/*` e a tabela de idempotência.

**`application.yml`** (acrescente; sem placeholder com default, `CFG-DEF-01`):

```yaml
app:
  sqs:
    fila-url: ${SQS_FILA_URL}            # fila JÁ criada com DLQ + RedrivePolicy
    max-mensagens-em-voo: 10             # trabalho em voo limitado (MSG-VOO-01)
    visibility-timeout: 60s              # maior que o p99 do processamento (ou renove durante o trabalho; MSG-SQS-02)
```

Propriedades tipadas e validadas (`CFG-PRP-01`), no mesmo padrão do `HttpProperties` do esqueleto (registre com
`@EnableConfigurationProperties(SqsProperties.class)` em `SqsConfig`):

```java
@Validated
@ConfigurationProperties(prefix = "app.sqs")
public record SqsProperties(@NotBlank String filaUrl, @Positive int maxMensagensEmVoo,
                            @NotNull Duration visibilityTimeout, String endpoint) {}   // endpoint: só no perfil local
```

O endpoint do emulador vale só no perfil local; em produção não há override (o SDK usa o padrão da região) —
`CFG-DEF-01`, `CFG-LOC-01`:

```yaml
# application-local.yml
app:
  sqs:
    endpoint: http://localhost:4566      # Floci
```

Fila e DLQ nascem juntas (Terraform/CLI/Floci). Receita e `RedrivePolicy`:
[sqs-dlq-redrive](../../mensageria-sqs-kafka/references/sqs-dlq-redrive.md).

## Componentes (da definição da skill)

| Variante | O que gerar | Skill de referência |
|----------|-------------|----------------------|
| **sqs-listener** | Listener (driving adapter) em `infrastructure/messaging/` para efeito naturalmente idempotente (se houver efeito repetível, use `sqs-para-banco`), **interceptor central de erro de consumo** (`infrastructure/messaging/*ErrorInterceptor`, `ERR-MSG-01`) e **fila provisionada com DLQ + `RedrivePolicy`** (nunca uma sem a outra, `MSG-SQS-01`). | `mensageria-sqs-kafka` (`sqs-dlq-redrive.md`, `erro-central-interceptor.md`) |
| **sqs-para-banco** | Como acima + idempotência **persistente** (constraint única) + gravação via `port/out` e adapter JPA. | `mensageria-sqs-kafka`, `persistencia-jpa` |

**Toda variante que envolva SQS DEVE nascer com DLQ na fila e com o interceptor central de erro de
consumo** — não é opcional, é parte da definição da variante (`MSG-SQS-01` e `ERR-MSG-01`, DEVE, não ajustáveis;
mecanismo em [sqs-dlq-redrive](../../mensageria-sqs-kafka/references/sqs-dlq-redrive.md) e
[erro-central-interceptor](../../mensageria-sqs-kafka/references/erro-central-interceptor.md)).

## Proteções e provas

| Variante | Proteções (registro: `MSG-SQS-01`, `MSG-ACK-01`, `MSG-VOO-01`, `RES-IDP-01` DEVE; `MSG-SQS-02` DEVERIA) | Prova mínima gerada |
|---|---|---|
| sqs-listener / sqs-para-banco | Mensagens em voo limitadas, visibility timeout coerente (ou renovação), DLQ + RedrivePolicy, idempotência persistida quando o efeito se repete (`sqs-para-banco`), delete só após efeito | Duplicata não repete efeito; falha não apaga mensagem |

## Antes / depois: ack só depois do efeito, decisão em um ponto

```java
// ❌ ANTES (MSG-ACK-01, ERR-MSG-01, ERR-CAT-01): try/catch decide o ack inline e engole a falha; a mensagem some sem efeito
void tratar(Message msg) {
    try {
        service.processar(msg.body());
    } catch (Exception e) {
        log.error("falhou", e);            // erro engolido
    } finally {
        sqs.deleteMessage(b -> b.queueUrl(fila).receiptHandle(msg.receiptHandle()));   // apaga SEMPRE
    }
}
```

```java
// ✅ DEPOIS: um ponto central classifica a falha; delete só em CONFIRMAR (efeito durável ou cópia em quarentena)
void tratar(Message msg) {
    switch (erroInterceptor.executar(msg, () -> useCase.processar(msg.body()))) {
        case CONFIRMAR -> sqs.deleteMessage(b -> b.queueUrl(fila).receiptHandle(msg.receiptHandle()));
        case REENTREGAR -> { /* não apaga: a mensagem reaparece após o visibility timeout */ }
    }
}
```

Esgotadas as tentativas, é a `RedrivePolicy` da fila que move a mensagem para a DLQ — o código não "conta tentativas"
por conta própria. Idempotência: duplicata não repete o efeito (em `sqs-para-banco`, restrição única na mesma transação do efeito).

## Fontes únicas e exemplos executáveis

- DLQ/visibility/mensagens em voo: [sqs-dlq-redrive](../../mensageria-sqs-kafka/references/sqs-dlq-redrive.md); ponto central de erro:
  [erro-central-interceptor](../../mensageria-sqs-kafka/references/erro-central-interceptor.md); idempotência persistida:
  [idempotencia-outbox-replay-java](../../mensageria-sqs-kafka/references/idempotencia-outbox-replay-java.md).
- Consumo com mensagens em voo limitadas, renovação de visibilidade e delete só após CONFIRMAR:
  [ConsumidorSqsLimitado](../assets/exemplos/ConsumidorSqsLimitado.java),
  decisão central em [ConsumoControlado](../assets/exemplos/ConsumoControlado.java);
  provas em [ConsumidorSqsLimitadoTest](../assets/exemplos/ConsumidorSqsLimitadoTest.java)
  e [ConsumidorSqsLimitadoExternoIT](../assets/exemplos/ConsumidorSqsLimitadoExternoIT.java)
  (Floci via Testcontainers; perfil `integracao`, Docker obrigatório).
- Idempotência persistente (restrição única na transação do efeito): [ProcessadorIdempotente](../assets/exemplos/ProcessadorIdempotente.java);
  Flyway com a unique constraint em [variante-crud-banco](variante-crud-banco.md).
