Leia este arquivo quando a dúvida deixar de ser "em qual camada" e passar a ser "como modelar o domínio": aggregate, value object, domain event, specification, anti-corruption layer e as armadilhas de modelagem.

## DDD tático — blocos de construção do domain/model

Quando o problema deixa de ser "em qual camada" e passa a ser **"como modelar o domínio"**, use os
blocos táticos do DDD dentro de `domain/model/` (Java puro, sem framework).

Regras verificáveis (em [checklist-logs-arquitetura](../../revisao-de-codigo-java/references/checklist-logs-arquitetura.md)):
`EST-DEP-01` (DEVE, não ajustável: `domain` não importa `org.springframework.*` nem `jakarta.persistence.*`), `EST-PRT-01`
(recurso externo por `port/out` do `domain`) e `EST-TRX-01` (`@Transactional` no use case). Tudo o que segue respeita essas três:
**`@Entity`, `@Transient`, `Specification` do Spring Data e `ApplicationEventPublisher` ficam na infraestrutura**, nunca no agregado.

### Aggregate (agregado)

- Um repositório por **aggregate root** (porta em `domain/port/out`, adapter JPA em `infrastructure/persistence`).
- Código externo só acessa o agregado pela **raiz** — nunca entidade filha diretamente.
- Agregados referenciam outros agregados **por ID**, não por referência de objeto.
- Mantenha agregados pequenos — mais de 3-4 entidades filhas, divida.
- O agregado é **classe pura**; o mapeamento para o banco é uma `*JpaEntity` em `infrastructure/persistence`, convertida
  por um mapper no adapter do repositório.

```java
// ✅ A raiz controla todo o acesso aos filhos
pedido.adicionarItem(produtoId, quantidade);
pedido.removerItem(itemId);

// ❌ Acesso direto ao filho de fora — viola invariantes
pedido.itens().add(new ItemPedido(...));
```

### Value Object

Imutável, sem identidade, igualdade por valor. Use `record` (Java 16+).

```java
public record Dinheiro(BigDecimal valor, Currency moeda) {
    public Dinheiro {
        Objects.requireNonNull(moeda);
        if (valor.compareTo(BigDecimal.ZERO) < 0)
            throw new ValorNegativoException(valor);
    }

    public Dinheiro somar(Dinheiro outro) {
        if (!moeda.equals(outro.moeda))
            throw new MoedaDivergenteException(moeda, outro.moeda);
        return new Dinheiro(valor.add(outro.valor), moeda);
    }
}

public record Email(String valor) {
    public Email {
        if (!valor.matches("^[\\w.-]+@[\\w.-]+\\.[a-z]{2,}$"))
            throw new EmailInvalidoException(valor);
    }
}
```

### Domain Events

Eventos são **records imutáveis** coletados no agregado e publicados **depois do commit**, por uma **porta**
(`PublicadorEventos`, em `domain/port/out`) que o use case chama. O agregado não conhece Spring.

```java
public record PedidoRealizado(PedidoId id, ClienteId clienteId, Dinheiro total, Instant ocorridoEm) {
    public static PedidoRealizado de(Pedido pedido) {
        return new PedidoRealizado(pedido.id(), pedido.clienteId(), pedido.total(), Instant.now());
    }
}

// ✅ No agregado (domain/model): classe pura, sem @Entity nem @Transient
public class Pedido {
    private final List<Object> eventos = new ArrayList<>();
    private StatusPedido status;

    public void realizar() {
        this.status = StatusPedido.REALIZADO;
        eventos.add(PedidoRealizado.de(this));
    }

    public List<Object> pullEventos() {
        var coletados = List.copyOf(eventos);
        eventos.clear();
        return coletados;
    }
}

// Porta de saída do domínio
public interface PublicadorEventos { void publicar(Object evento); }

// No use case (application): a transação é do use case (EST-TRX-01)
@Transactional
public Pedido realizar(RealizarPedidoCommand cmd) {
    Pedido pedido = repository.buscarPorId(cmd.pedidoId())
            .orElseThrow(() -> new PedidoNaoEncontradoException(cmd.pedidoId())); // ERR-EXC-01
    pedido.realizar();
    repository.salvar(pedido);
    pedido.pullEventos().forEach(publicador::publicar); // o adapter só entrega depois do commit (abaixo)
    return pedido;
}

// Adapter (infrastructure): entrega o evento somente após o commit da transação do use case
@Component
class PublicadorEventosSpring implements PublicadorEventos {
    private final ApplicationEventPublisher publisher;

    PublicadorEventosSpring(ApplicationEventPublisher publisher) { this.publisher = publisher; }

    @Override
    public void publicar(Object evento) { publisher.publishEvent(evento); }
}
// quem consome usa @TransactionalEventListener(phase = AFTER_COMMIT); se a entrega não pode se perder, use outbox (MSG-OUT-01)
```

> `@DomainEvents`/`@AfterDomainEventPublication` do Spring Data exigem anotar o **agregado**, o que o acopla ao
> framework (`EST-DEP-01`). Se quiser usá-los, aplique-os à `*JpaEntity` da infraestrutura, não ao agregado do domínio.

### Specifications (queries complexas)

O domínio descreve o **filtro** (record) numa porta de consulta; a `Specification` do Spring Data JPA é detalhe do adapter e
vive em `infrastructure/persistence` (nunca em `domain` nem em `application`, que não importam JPA).

```java
// domain/port/out: a porta fala a linguagem do domínio
public record FiltroPedido(StatusPedido status, ClienteId clienteId) {}
public interface ConsultaPedidos { Page<Pedido> buscar(FiltroPedido filtro, Pageable pageable); }

// infrastructure/persistence: o adapter traduz o filtro para Specification
class ConsultaPedidosJpa implements ConsultaPedidos {
    static Specification<PedidoJpaEntity> porStatus(StatusPedido status) {
        return (root, query, cb) -> cb.equal(root.get("status"), status);
    }

    static Specification<PedidoJpaEntity> porCliente(UUID clienteId) {
        return (root, query, cb) -> cb.equal(root.get("clienteId"), clienteId);
    }

    @Override
    public Page<Pedido> buscar(FiltroPedido filtro, Pageable pageable) {
        var spec = porStatus(filtro.status()).and(porCliente(filtro.clienteId().valor()));
        return repository.findAll(spec, pageable).map(mapper::paraDominio);
    }
}
```

### Anti-Corruption Layer (ACL)

Quando integrar com sistema externo ou legado, **não deixe o modelo dele vazar para o seu domínio**.
O ACL é o adapter que traduz o modelo alheio para o seu `domain/model`.

```java
@Component
public class PagamentoGatewayAdapter implements PagamentoPort {

    private final PagamentoExternoClient client;  // SDK de terceiro

    public PagamentoGatewayAdapter(PagamentoExternoClient client) {
        this.client = client;
    }

    @Override
    public ConfirmacaoPagamento cobrar(PedidoId pedidoId, Dinheiro valor) {
        // Traduz domínio → externo (dinheiro como texto decimal, nunca double)
        var request = new PagamentoApiRequest(
            pedidoId.valor().toString(),
            valor.valor().toPlainString(),
            valor.moeda().getCurrencyCode());

        var response = client.cobrar(request);

        // Traduz externo → domínio
        return new ConfirmacaoPagamento(
            PagamentoId.de(response.getTransactionId()),
            response.isSucesso() ? StatusPagamento.CONFIRMADO : StatusPagamento.RECUSADO);
    }
}
```

### Armadilhas de modelagem

| # | Armadilha | Correção |
|---|---|---|
| 1 | Modelo anêmico (só getters/setters) | Comportamento vive no próprio objeto (`Pedido.adicionarItem()`) |
| 2 | `Long`/`String` para ID de entidade | Use value objects tipados (`PedidoId`, `ClienteId`) |
| 3 | Regra de negócio em service | Service orquestra; regra decide no agregado |
| 4 | Acesso a filho fora da raiz | Sempre pela aggregate root |
| 5 | Publicar evento antes do save/commit | Publique depois do commit (adapter + `AFTER_COMMIT`) ou use outbox |
| 6 | Modelo externo vazando para o domínio | Use ACL para traduzir |
| 7 | `@Entity`, `@Transient` ou `Specification` no `domain` | Classe pura no `domain`; `*JpaEntity` e `Specification` na infraestrutura (`EST-DEP-01`) |
