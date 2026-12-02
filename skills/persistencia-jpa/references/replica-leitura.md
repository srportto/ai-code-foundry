Leia este arquivo quando a aplicação lê de réplica de leitura, quando o usuário não vê o que acabou de gravar (read-your-writes) ou ao decidir o que nunca pode ser lido de réplica.

## Leitura em réplica com atraso

Réplicas de leitura têm atraso (segundos, às vezes minutos sob carga). Consequências:

- **Read-your-writes** quebra: o usuário cria o pedido (primário) e a listagem (réplica) não mostra. Leia do
  primário logo após escrever (por sessão/tempo), ou devolva o recurso criado na própria resposta.
- Decisão de negócio (saldo, estoque, idempotência) **sempre** no primário.
- **`readOnly` não basta como critério de roteamento** (`DAD-RPL-01`, NÃO DEVE, Crítico): `@Transactional(readOnly = true)` também
  aparece em fluxos que decidem ou leem logo após gravar. Rotear só por `readOnly` manda essas leituras à réplica; use um
  marcador explícito (ex.: `@LeituraEmReplica`, só em consulta tolerante a atraso) e mantenha o primário como padrão.
- Roteamento: `AbstractRoutingDataSource` com marcador explícito de réplica → réplica é comum; meça o lag
  (`pg_stat_replication`, `Seconds_Behind_Source`) e tire a réplica do roteamento quando passar do tolerado.


## Antes/depois: roteamento primário/réplica sem quebrar read-your-writes

```java
// ANTES - tudo no primário: a réplica fica ociosa e relatórios disputam conexão com o fluxo transacional
@Transactional(readOnly = true)
public List<PedidoResumo> relatorio() { /* vai ao primário */ }
```

```java
// DEPOIS - só leitura que declara tolerar atraso vai à réplica; escrita, decisão e read-your-writes ficam no primário
public class RoteadorLeituraEscrita extends AbstractRoutingDataSource {

    @Override
    protected Object determineCurrentLookupKey() {
        // padrão = primário; só vai à réplica quem declarou tolerar atraso (DAD-RPL-01): readOnly sozinho não decide
        return ContextoLeitura.toleraAtraso() && TransactionSynchronizationManager.isCurrentTransactionReadOnly()
                ? "replica" : "primario";
    }
}

@Configuration
class DataSourceConfig {

    @Bean
    DataSource dataSource(@Qualifier("primario") DataSource primario,
                          @Qualifier("replica") DataSource replica) {
        var roteador = new RoteadorLeituraEscrita();
        roteador.setTargetDataSources(Map.of("primario", primario, "replica", replica));
        roteador.setDefaultTargetDataSource(primario);
        roteador.afterPropertiesSet();
        // Lazy: a conexão só é escolhida depois que o Spring definiu readOnly na transação
        return new LazyConnectionDataSourceProxy(roteador);
    }
}
```

Regras que o roteamento **não** resolve sozinho: logo após escrever, leia do primário (ou devolva o recurso
criado na resposta); saldo, estoque e idempotência nunca leem de réplica. Para medir o atraso e tirar a
réplica do roteamento, use a consulta de lag de
[diagnostico-postgresql.sql](../../banco-de-dados-performance/assets/diagnostico-postgresql.sql) e o
detalhe em [jsonb-vacuum-replicacao](../../banco-de-dados-performance/references/jsonb-vacuum-replicacao.md).
