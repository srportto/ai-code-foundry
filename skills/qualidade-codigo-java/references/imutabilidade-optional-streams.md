# Imutabilidade, Optional e Streams

Leia este arquivo ao modelar DTO/value object (setters publicos, estado mutavel), ao usar `Optional.get()` ou ao escrever pipeline de stream com `forEach` mutando lista externa.

Regras verificaveis (em [checklist-correcao](../../revisao-de-codigo-java/references/checklist-correcao.md) e
[checklist-estilo](../../revisao-de-codigo-java/references/checklist-estilo.md)): `QCJ-IMU-01` (RECOMENDADO), `QCJ-IMU-02`
(DEVERIA: copia defensiva em record), `QCJ-OPT-01` (DEVE: sem `Optional.get()` solto), `QCJ-STR-01` (RECOMENDADO).

## Imutabilidade

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-IMU-01: classe com setters publicos, estado mutavel depois da construcao
public class Mercado {
    private Long id;
    private String nome;
    public void setId(Long id) { this.id = id; }
    public void setNome(String nome) { this.nome = nome; }
}
```

**[Violacao e Explicacao]:** setters publicos expoem o estado interno mutavel; o chamador
pode alterar `id`/`nome` apos a construcao, quebrando invariantes do dominio e criando bugs
sutis em fluxos assincronos.

**[Exemplo de Refatoracao]:**
```java
// ✅ record para DTOs e value objects (imutavel, equals/hashCode/toString gerados)
public record MercadoDto(Long id, String nome, StatusMercado status) {}

// ou classe com campos final e getters apenas
public class Mercado {
    private final Long id;
    private final String nome;

    public Mercado(Long id, String nome) {
        this.id = id;
        this.nome = nome;
    }

    public Long id() { return id; }
    public String nome() { return nome; }
}
```

Records sao o padrao do foundry (ver `java-moderno`): use para DTOs, value objects, chaves
compostas (`IdAutorizacao`). Nao use records quando precisar de mutabilidade ou heranca. Record com
componente mutavel (`List`, `Map`, `Set`, array, `Date`) faz copia defensiva no construtor compacto
(`QCJ-IMU-02`, antes/depois em [refatoracoes-fowler.md](refatoracoes-fowler.md)).

## Optional - uso correto

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-OPT-01: get() sem verificar presenca
public Mercado buscarPorSlug(String slug) {
    Optional<Mercado> mercado = mercadoRepository.findBySlug(slug);
    return mercado.get();   // NoSuchElementException se vazio
}
```

**[Violacao e Explicacao]:** `Optional.get()` sem `.orElse`/`.orElseThrow`/`.isPresent()` joga
a decisao para o `NoSuchElementException` em runtime; o caller nao tem como reagir.

**[Exemplo de Refatoracao]:**
```java
// ✅ retorne Optional de metodos find*, use map/flatMap em vez de get() direto
public Mercado buscarPorSlug(String slug) {
    return mercadoRepository.findBySlug(slug)
        .orElseThrow(() -> new MercadoNaoEncontradoException(slug)); // padrao *NaoEncontradoException (ERR-EXC-01)
}
```

## Streams - pipelines curtos, sem efeito colateral

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-STR-01: forEach com mutacao de lista externa
List<String> nomesAtivos = new ArrayList<>();
mercados.stream().forEach(m -> {
    if (m.ativo()) {
        nomesAtivos.add(m.nome().toUpperCase());
    }
});
```

**[Violacao e Explicacao]:** `forEach` capturando variavel externa e o anti-pattern classico
de stream; forca o agente a rastrear o efeito colateral e quebra paralelizacao futura.

**[Exemplo de Refatoracao]:**
```java
// ✅ pipeline curto, transformacao pura
List<String> nomes = mercados.stream()
    .filter(Mercado::ativo)
    .map(m -> m.nome().toUpperCase())
    .toList();
```

Quando o pipeline exigiria multiplos `flatMap`/estado acumulado so para simular um `for`, prefira o
loop explicito - clareza vale mais que "tudo em stream".
