# Variante: rest-crud-banco

Leia este arquivo quando o pedido for **REST com persistência relacional** (CRUD). É a única variante da base
que passa a exigir um banco no ar — por isso o contexto de teste precisa de um banco. O banco é o mesmo para
todas as réplicas, então **não** entra na readiness: ele vai para o grupo `dependencias` (alerta) e a aplicação
degrada explicitamente (503 + `Retry-After`), conforme `monitoramento-java`
([alertas-dashboards-probes](../../monitoramento-java/references/alertas-dashboards-probes.md#health--readiness-probes)).

## O que adicionar sobre `assets/esqueleto`

**Dependências** (`pom.xml`):

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-data-jpa</artifactId>
</dependency>
<dependency>
    <groupId>org.postgresql</groupId>
    <artifactId>postgresql</artifactId>
    <scope>runtime</scope>
</dependency>
<!-- mapeamento entidade <-> modelo de domínio; confira a versão estável vigente -->
<dependency>
    <groupId>org.mapstruct</groupId>
    <artifactId>mapstruct</artifactId>
    <version>1.6.3</version>
</dependency>
```

MapStruct também exige o processador de anotações no `maven-compiler-plugin`
(`<annotationProcessorPaths>` com `org.mapstruct:mapstruct-processor`).

**Migrations (`DAD-MIG-01`, `DAD-DDL-01`):** o schema nasce de migration versionada, nunca do Hibernate. Acrescente o
Flyway (confira o starter na versão do Spring Boot do projeto) e a primeira migration, com a **unique constraint**
que arbitra a unicidade (`DAD-UNQ-01`: constraint no banco, nunca `existsBy` seguido de `save`):

```xml
<dependency>
    <groupId>org.springframework.boot</groupId>
    <artifactId>spring-boot-starter-flyway</artifactId>
</dependency>
<dependency>
    <groupId>org.flywaydb</groupId>
    <artifactId>flyway-database-postgresql</artifactId>
</dependency>
```

```sql
-- src/main/resources/db/migration/V1__criar_pedido.sql
CREATE TABLE pedido (
    id                 BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    cliente            VARCHAR(80)  NOT NULL,
    quantidade         INTEGER      NOT NULL CHECK (quantidade > 0),
    chave_idempotencia VARCHAR(64)  NOT NULL,
    versao             BIGINT       NOT NULL DEFAULT 0,
    CONSTRAINT uk_pedido_chave_idempotencia UNIQUE (chave_idempotencia)
);
```

Evolução do schema segue expand/contract: `../../persistencia-jpa/references/migrations-expand-contract.md`.

**Pacotes novos:** `domain/model/<Entidade>`, `domain/port/out/<Entidade>RepositoryPort`,
`application/usecase/*`, `infrastructure/persistence/{<Entidade>Entity, <Entidade>JpaRepository, <Entidade>RepositoryAdapter, <Entidade>Mapper}`.

**`application.yml`** (acrescente ao do esqueleto). Sem valor de desenvolvimento no arquivo base e sem placeholder
com default (`CFG-DEF-01`, `CFG-LOC-01`): a aplicação falha ao subir se a variável faltar.

```yaml
spring:
  datasource:
    url: ${DB_URL}                    # sem default: ❌ ${DB_URL:jdbc:postgresql://localhost:5432/app}
    username: ${DB_USERNAME}
    password: ${DB_PASSWORD}          # nunca no repositório
    hikari:
      maximum-pool-size: 10           # dentro do orçamento: instâncias x pool <= max_connections do banco
      connection-timeout: 2000        # ms; falhar rápido em vez de empilhar requisições
  jpa:
    open-in-view: false               # sem sessão aberta até a view: evita LazyInitialization mascarado e N+1 na borda
    hibernate:
      ddl-auto: validate              # o schema é das migrations, nunca do Hibernate (DAD-DDL-01)
  data:
    web:
      pageable:
        max-page-size: 100            # teto de página; cliente não pede 1 milhão de linhas

management:
  endpoint:
    health:
      group:
        dependencias:
          include: db                 # diagnóstico + alerta; readiness e liveness continuam sem o banco
```

O endereço do banco local fica **só** no perfil local (o esqueleto traz `application-local.yml`; o Spring o ativa por
`spring.profiles.default: local`):

```yaml
# application-local.yml (CFG-LOC-01: valor de desenvolvimento só aqui)
spring:
  datasource:
    url: jdbc:postgresql://localhost:5432/app
    username: app
    password: app-local
```

Todo manifest de produção define `SPRING_PROFILES_ACTIVE` (`CFG-PRF-01`, NÃO DEVE omitir) e injeta `DB_URL`,
`DB_USERNAME` e `DB_PASSWORD` por variável de ambiente/segredo.

## Componentes (da definição da skill)

| Variante | O que gerar | Skill de referência |
|----------|-------------|----------------------|
| **rest-crud-banco** | Modelo puro em `domain/model/`, `port/out` de repositório, use case em `application/usecase/`, e em `infrastructure/persistence/` a entidade JPA + Spring Data repo + adapter que implementa a porta (mapeamento via MapStruct). | `persistencia-jpa` |

## Proteções e provas

| Variante | Proteções (registro: `DAD-UNQ-01` DEVE; `DAD-POL-01`, `DAD-LCK-01`, `DAD-MIG-01`, `RES-PAG-01` DEVERIA) | Prova mínima gerada |
|---|---|---|
| rest-crud-banco | Pool dentro do orçamento (`maximum-pool-size`, `connection-timeout`), timeout de consulta/transação, paginação, limite de payload (herdado do esqueleto, `app.http.limite-corpo`), PUT com versão conferida (`@Version`) | Teste de repositório + teste do limite de página + PUT com versão antiga → 409 e dois PUTs seguidos com a versão devolvida → 200 |

## Antes / depois: porta de saída e listagem paginada

```java
// ❌ ANTES (EST-PRT-01, EST-DTO-02, RES-PAG-01): use case injeta o JpaRepository, devolve a entidade e lista tudo
@Service
class ListarPedidos {
    private final PedidoJpaRepository repo;
    List<PedidoEntity> todos() { return repo.findAll(); }   // sem limite: derruba heap e banco
}
```

```java
// ✅ DEPOIS: o domínio declara a porta; o adapter conhece JPA e impõe o teto de página (RES-PAG-01)
// domain/port/out
public interface PedidoRepositoryPort {
    Pedido criar(Pedido pedido);
    Optional<Pedido> buscar(long id);
    Pedido atualizar(Pedido pedido);   // pedido.versao() = versão que o cliente leu (corpo do PUT ou If-Match)
    List<Pedido> listar(int pagina, int tamanho);
}

// infrastructure/persistence
@Repository
class PedidoRepositoryAdapter implements PedidoRepositoryPort {
    private static final int TAMANHO_MAXIMO = 100;
    private final PedidoJpaRepository jpa;
    private final PedidoMapper mapper;

    PedidoRepositoryAdapter(PedidoJpaRepository jpa, PedidoMapper mapper) {
        this.jpa = jpa;
        this.mapper = mapper;
    }

    @Override
    public Pedido criar(Pedido pedido) {
        return mapper.paraDominio(jpa.save(mapper.paraEntidade(pedido)));   // id e versao nulos: persist
    }

    @Override
    public Optional<Pedido> buscar(long id) {
        return jpa.findById(id).map(mapper::paraDominio);
    }

    @Override   // sem @Transactional aqui: a transação é do use case (EST-TRX-01)
    public Pedido atualizar(Pedido pedido) {
        PedidoEntity entidade = jpa.findById(pedido.id()).orElseThrow();   // mesma transação do use case: já existe
        mapper.copiarEditaveis(pedido, entidade);   // @MappingTarget; ignora id e versao
        return mapper.paraDominio(jpa.saveAndFlush(entidade));   // UPDATE ... WHERE versao = ?; devolve a versão nova
    }

    @Override
    public List<Pedido> listar(int pagina, int tamanho) {
        var pageable = PageRequest.of(pagina, Math.min(tamanho, TAMANHO_MAXIMO));
        return jpa.findAll(pageable).map(mapper::paraDominio).getContent();
    }
}
```

O caso de uso depende só de `PedidoRepositoryPort`; `domain` continua sem `jakarta.persistence`. A transação e a
regra de conflito de versão ficam no **use case** (`application`), nunca no adapter (`EST-TRX-01`, `EST-CAM-01`); o
adapter só traduz domínio ↔ JPA:

```java
// application/usecase: @Transactional aqui (Spring permitido em application); o bean nasce em BeansConfig
public class AtualizarPedidoService implements AtualizarPedidoUseCase {
    private final PedidoRepositoryPort repositorio;

    public AtualizarPedidoService(PedidoRepositoryPort repositorio) { this.repositorio = repositorio; }

    @Override
    @Transactional
    public Pedido atualizar(Pedido novo) {
        Pedido atual = repositorio.buscar(novo.id())
                .orElseThrow(() -> new PedidoNaoEncontradoException(novo.id()));   // → 404 (NaoEncontradoException)
        if (atual.versao() != novo.versao()) {
            throw new ConflitoDeVersaoException(novo.id());                       // → 409 (handler a adicionar)
        }
        return repositorio.atualizar(novo);   // chamada entre beans: passa pelo proxy; sem this.metodo() (DAD-TRX-01)
    }
}
```

Atualização **nunca** faz `save(mapper.paraEntidade(...))`. Com `@Version Long versao` nulo, isso vira `persist`
de entidade com id e o PUT falha. Com `long versao = 0`, todo PUT depois do primeiro dá conflito. Nos dois casos,
a versão lida pelo cliente não é comparada. O mapper de atualização é
`void copiarEditaveis(Pedido origem, @MappingTarget PedidoEntity destino)`, com
`@Mapping(target = "id", ignore = true)` e `@Mapping(target = "versao", ignore = true)`. A resposta do PUT devolve
a versão nova.

O `ApiExceptionHandler` do esqueleto já mapeia `NaoEncontradoException` → 404 (faça `PedidoNaoEncontradoException
extends NaoEncontradoException`, `ERR-EXC-01`) e devolve 500 genérico para o resto. Ao aplicar esta variante,
acrescente:
- `ConflitoDeVersaoException` → 409;
- `OptimisticLockingFailureException` → 409. Essa vem do `UPDATE ... WHERE versao = ?` no flush, quando a corrida
  acontece entre o `buscar` e o commit (`DAD-LCK-01`: conflito mapeado para 409).

Sem esses dois handlers, os conflitos viram 500 genérico (rede de segurança do esqueleto), o que é erro de contrato.
Regra completa e conflito no flush:
[locking](../../persistencia-jpa/references/locking.md#atualização-put-com-version).

## Fontes únicas e exemplos executáveis

- Problemas de JPA (N+1, transação, lock otimista, projeções): [persistencia-jpa](../../persistencia-jpa/SKILL.md),
  em especial [n-mais-um](../../persistencia-jpa/references/n-mais-um.md) e
  [transacoes](../../persistencia-jpa/references/transacoes.md).
- Idempotência transacional com constraint única contra Postgres real (Testcontainers):
  [ProcessadorIdempotente](../assets/exemplos/ProcessadorIdempotente.java) e
  [ProcessadorIdempotenteExternoIT](../assets/exemplos/ProcessadorIdempotenteExternoIT.java)
  (perfil `integracao`, Docker obrigatório).
- Teste de repositório e limite de página: estratégia em [testes-sistemas-java](../../testes-sistemas-java/SKILL.md).
- Pool, timeout e orçamento de conexões: [resiliencia-controle-fluxo-java](../../resiliencia-controle-fluxo-java/SKILL.md).
