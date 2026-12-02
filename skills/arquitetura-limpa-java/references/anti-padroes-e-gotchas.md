Leia este arquivo ao revisar uma classe ou PR em app hexagonal e suspeitar de violação de fronteira: traz a tabela de anti-padrões com correção (cada um com a regra do registro), o par ❌/✅ e os gotchas recorrentes de agents (JPA no domínio, `@Transactional` fora do lugar, `@MockBean` no Boot 4).

## Anti-padrões

| # | Anti-padrão | Regra | Por que é errado | Correção |
|---|---|---|---|---|
| 1 | Use case injetando `JpaRepository` direto | `EST-PRT-01` (DEVERIA) | `application` passa a depender de Spring Data; o domínio deixa de ditar o contrato | Injete a `port/out`; o `JpaRepository` fica escondido dentro do adapter |
| 2 | Entidade JPA usada como modelo de domínio | `EST-DEP-01` (DEVE) | `@Entity` + setters gerados = domínio anêmico acoplado ao schema do banco | `domain/model/` puro + `*JpaEntity` no adapter + mapper entre os dois |
| 3 | Chamada HTTP (`RestClient`) dentro do use case | `EST-PRT-01` (DEVERIA) | Detalhe de infraestrutura vazando para `application` | Declare uma `port/out` e implemente em `infrastructure/external/` |
| 4 | Lógica de negócio no controller | `EST-CAM-01` (DEVERIA) | Regra vaza para o adapter, fica não-reutilizável e só testável via HTTP | Regra no agregado (`Pedido.adicionarItem()`); controller só traduz DTO ⇄ command |
| 5 | Entidade JPA retornada como resposta HTTP | `EST-DTO-02` (NÃO DEVERIA) | Acopla contrato REST ao schema e expõe campo interno | DTO próprio de `infrastructure/web/` |
| 6 | Domínio anotado com `@Component`/`@Service`/`@Entity` | `EST-DEP-01` (DEVE) | Domínio passa a depender do container/ORM e perde o teste isolado | Domínio sem nenhuma anotação de framework |
| 7 | Service com parâmetro `HttpServletRequest` | `EST-DEP-01` (DEVE) | `application` depende de `jakarta.servlet.*` | Controller extrai o dado (`@RequestHeader`) e passa tipo simples no command |

```java
// ❌ ERRADO (EST-PRT-01, EST-DEP-01, QCJ-ENM-01) - infraestrutura vazando para o use case e dominio anemico
@Service
public class CriarPedidoService {
    private final PedidoJpaRepository repo;      // JPA direto, sem porta
    private final RestClient restClient;         // HTTP dentro da application

    public PedidoJpaEntity criar(CriarPedidoRequest req) {
        PedidoJpaEntity p = new PedidoJpaEntity();
        p.setStatus("PENDENTE");                 // regra fora do dominio, status como String
        restClient.post().uri("/reservar").body(req.itens()).retrieve();
        return repo.save(p);                     // devolve entidade JPA para a borda
    }
}

// ✅ CORRETO - ver "Exemplo minimo" acima: use case fala so com port/in e port/out
```

## Gotchas comuns

- Agent importa `jakarta.persistence` em `domain/` (`EST-DEP-01`) — a entidade JPA pertence a
  `infrastructure/persistence/`.
- Agent injeta `JpaRepository` no use case (`EST-PRT-01`) — use a `port/out`.
- Agent põe `@Transactional` em `domain/service` — pertence a `application/usecase` (`EST-TRX-01`).
- Agent confunde os dois lados (`EST-PRT-02`): `port/in` = o que a aplicação **oferece**, `port/out` = o que ela
  **precisa**.
- Agent cria domínio anêmico só com getters/setters (`QCJ-IMU-01`) — comportamento vive nos próprios objetos.
- Agent põe a regra no controller (`EST-CAM-01`) — regra no agregado, controller só traduz DTO ⇄ command.
- Agent expõe o `SpringDataXRepository` fora de `infrastructure/persistence/` — mantenha
  package-private.
- Agent usa `@MockBean` em teste — removido no Boot 4; use `@MockitoBean`.
- Agent usa `spring-boot-starter-aop` — renomeado para `spring-boot-starter-aspectj` no Boot 4.

## Como verificar a regra de dependência (`TST-ARQ-01`)

`EST-DEP-01` é DEVE e não ajustável; a prova recomendada é um teste de arquitetura (`TST-ARQ-01`, DEVERIA) que **falha** quando
o import proibido aparece (detalhes em `testes-sistemas-java`, `references/contratos-arquitetura.md`):

```java
// ✅ ArchUnit: domain não depende de Spring nem de JPA; application não depende de HTTP/JPA
@AnalyzeClasses(packages = "br.com.exemplo.app")
class ArquiteturaTest {
    @ArchTest
    static final ArchRule dominioPuro = noClasses().that().resideInAPackage("..domain..")
        .should().dependOnClassesThat().resideInAnyPackage("org.springframework..", "jakarta.persistence..");

    @ArchTest
    static final ArchRule applicationSemBorda = noClasses().that().resideInAPackage("..application..")
        .should().dependOnClassesThat().resideInAnyPackage("jakarta.servlet..", "jakarta.persistence..", "org.springframework.data..");
}
```
