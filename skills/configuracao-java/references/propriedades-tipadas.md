# Propriedades tipadas e validadas

Leia este arquivo ao agrupar configuração da aplicação em `@ConfigurationProperties`, validar no startup ou
substituir `@Value` espalhado. Regra: `CFG-PRP-01`.

## Por que

`@Value("${app.limite}")` em dez classes é a "Configuração dispersa" listada em
[refatoracoes-fowler](../../qualidade-codigo-java/references/refatoracoes-fowler.md): sem tipo, sem validação e
sem um lugar para ver o contrato de configuração. Um record validado concentra tudo e **faz o startup falhar**
quando o valor é inválido.

## Padrão

Escopo: configuração **própria da aplicação** (prefixo `app.*`). Propriedades do próprio Spring (`spring.*`,
`server.*`, `management.*`) continuam no YAML sem record. Exemplo testado: `HttpProperties` no esqueleto de
[criar-aplicacao-java](../../criar-aplicacao-java/SKILL.md) (`app.http.limite-corpo`, registrado com
`@EnableConfigurationProperties` e injetado por construtor; sem default no código).

```java
// Propriedades da aplicação: imutáveis (record) e validadas no startup
@Validated
@ConfigurationProperties(prefix = "app.pagamentos")
public record PagamentosProperties(
        @NotBlank String urlBase,
        @Positive int limiteConcorrencia,
        @NotNull @DurationUnit(ChronoUnit.MILLIS) Duration timeout,
        @Valid Retry retry) {

    public record Retry(@Min(1) @Max(5) int tentativas, @NotNull Duration espera) {}
}
```

```java
// Registro: varre os records anotados do pacote (ou @EnableConfigurationProperties(PagamentosProperties.class) em @Configuration)
@SpringBootApplication
@ConfigurationPropertiesScan
public class Aplicacao {
    public static void main(String[] args) { SpringApplication.run(Aplicacao.class, args); }   // QCJ-ENT-01
}
```

```yaml
app:
  pagamentos:
    url-base: ${PAGAMENTOS_URL}      # varia por ambiente: sem default
    limite-concorrencia: 50          # igual em todos os ambientes: literal
    timeout: 2s
    retry:
      tentativas: 3
      espera: 200ms
```

Restrições úteis: `@NotBlank`, `@NotNull`, `@Positive`, `@Min`/`@Max`, `@DurationUnit`, `@Valid` em record
aninhado. Valor ausente ou inválido derruba o startup com mensagem do binder.

## Troca de `@Value` disperso

```java
// ❌ Antes (CFG-PRP-01): @Value espalhado, sem validação
@Value("${app.pagamentos.limite-concorrencia}") private int limite;
```

```java
// ✅ Depois: injeção por construtor do record validado
public ClientePagamentos(PagamentosProperties props) { this.limite = props.limiteConcorrencia(); }
```

## Não é violação

O `@Value` é aceito **somente** para propriedade única do framework lida uma vez numa `@Configuration` (ex.:
`@Value("${spring.application.name}")` para um nome de métrica); configuração `app.*` sempre em record.

## Prova

Teste de contexto (`ApplicationContextRunner`) com valor inválido (`limite-concorrencia: 0`) deve falhar com
`BindValidationException`; com o valor correto, o bean sobe.
