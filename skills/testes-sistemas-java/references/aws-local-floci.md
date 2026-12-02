# AWS local com Floci

Leia este arquivo ao montar teste de integração ou ambiente de desenvolvimento que dependa de serviços AWS (SQS, SNS, DynamoDB, Secrets Manager, S3).

## Convenção

Serviços AWS em desenvolvimento e testes usam o **Floci** (imagem `floci/floci`), um emulador local:

| Item | Valor |
|---|---|
| Porta do endpoint | `4566` |
| Credenciais | `test` / `test` (qualquer região) |
| Imagem | `floci/floci:2.2.0` (alternativa `2.2.0-compat` se a CPU não suportar a imagem nativa) |
| Testes de integração | `FlociContainer` (`io.floci:testcontainers-floci`) |

Versões acima foram validadas com Testcontainers 2.0.5 e testcontainers-floci 2.16.1; confira o BOM do projeto alvo antes de fixar.

## Desenvolvimento local

```bash
docker run --rm -p 4566:4566 floci/floci:2.2.0
aws --endpoint-url http://localhost:4566 sqs create-queue --queue-name fila-teste
```

## Teste de integração

```java
// Comentário: o container sobe uma vez por classe; sem Docker o teste FALHA (nunca vira verde por skip).
@Testcontainers
class ConsumidorSqsExternoIT {
    @Container
    static final FlociContainer FLOCI = new FlociContainer("floci/floci:2.2.0");

    @DynamicPropertySource
    static void propriedades(DynamicPropertyRegistry registry) {
        registry.add("spring.cloud.aws.endpoint", FLOCI::getEndpoint);
        registry.add("spring.cloud.aws.credentials.access-key", () -> "test");
        registry.add("spring.cloud.aws.credentials.secret-key", () -> "test");
        registry.add("spring.cloud.aws.region.static", () -> "us-east-1");
    }
}
```

## Regras

- Ausência de Docker é falha, não skip (`TST-EVD-03` em `revisao-de-codigo-java`).
- Nunca aponte o teste para endpoint AWS real; credenciais `test/test` são o sinal de ambiente local.
- Filas de teste devem criar a DLQ e a `RedrivePolicy`, como em produção.
