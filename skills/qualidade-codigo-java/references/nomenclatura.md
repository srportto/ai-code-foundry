# Nomenclatura (Don't Abbreviate)

Leia este arquivo ao nomear classe, metodo, campo, constante ou parametro, ou ao ver nomes genericos (`Handler`, `Util`, `get`) e abreviacoes. Cobre nomes grepaveis, unidades em parametros, enum no lugar de String e agrupamento de parametros.

Regras verificaveis: `QCJ-NOM-01` (nomes que revelam intencao, RECOMENDADO, ajustavel) e `QCJ-ENM-01`
(conjunto fechado de valores e `enum`, RECOMENDADO, ajustavel), em [checklist-estilo](../../revisao-de-codigo-java/references/checklist-estilo.md).

## Convencoes de nomenclatura (Object Calisthenics: Don't Abbreviate)

A regra do Object Calisthenics "Don't Abbreviate" orienta a nunca usar nomes abreviados: nomes
com significado completo ajudam no entendimento, tornam o `rg "NomeClasse"` efetivo e previnem
falhas de design. Nomes com 3+ letras continuam legiveis para o LLM.

```java
// Classes/Records: PascalCase
public class ServicoDePedidos {}
public record Dinheiro(BigDecimal valor, Currency moeda) {}

// Metodos/campos: camelCase
private final PedidoRepository pedidoRepository;
public Pedido buscarPorCodigo(String codigo) {}

// Constantes: UPPER_SNAKE_CASE
private static final int TAMANHO_MAXIMO_PAGINA = 100;
```

**Nomes que revelam intencao e sao grepaveis** (nao abrevie sem motivo):

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-NOM-01: abreviacoes obscuras e nomes genericos nao sao grepaveis
public List<Produto> get(String s) { ... }
public boolean chk(String str) { ... }
private static final int N = 100;
public class Handler { public void handle(String p, String rng) { ... } }
```

**[Violacao e Explicacao]:** nomes genericos (`Handler`, `get`, `N`, `chk`, `p`, `rng`)
poluem a busca lexical, escondem a intencao e violam a regra "Don't Abbreviate" do Object
Calisthenics. O agente tem que ler o corpo para descobrir o que o metodo faz. Se pesquisar pelo
nome retorna coisas irrelevantes, o nome esta ruim para a IA.

**[Exemplo de Refatoracao]:**
```java
// ✅ nome diz o que faz; busca lexical (rg "AutorizacaoExpiradaHandler") cai direto
public List<Produto> buscarAtivosPorCategoria(String categoria) { ... }
public boolean precoEhValido(BigDecimal preco) { ... }
private static final int TAMANHO_MAXIMO_PAGINA = 100;
public class AutorizacaoExpiradaHandler {
    public void expirarAutorizacao(AutorizacaoId id, MotivoExpiracao motivo) { ... }
}
```

> **Nomes genericos a evitar** (poluem `grep`, escondem intencao; `QCJ-NOM-01`): `Handler`, `Manager`,
> `Helper`, `Util`, `Data`, `Info`, `Common`, `Base` **sem qualificador**. Use nomes de dominio.
> Excecao: `Manager` e aceitavel **quando** o dominio e o proprio gerenciado
> (`ParticaoBufferPurgeManager`), nunca sozinho; nome qualificado (`AutorizacaoExpiradaHandler`) nao
> e violacao.

> Use portugues ou ingles consistentemente dentro do mesmo pacote/classe - nao misture
> (recomendacao do foundry, fora do registro).

### Parametros de metodo ricos e nao abreviados

A regra "Don't Abbreviate" vale tambem para **parametros**: nome completo, sem sigla, que revela o
que o valor representa - inclusive a unidade de medida quando for numerico ou temporal.

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-NOM-01: parametros abreviados obrigam o agente a abrir o corpo do metodo para decifrar o dominio;
// ❌ QCJ-MET-01: 4 parametros e `double` para dinheiro
public void register(String fn, String ln, int age, double amt) { ... }
public void schedule(long timeout, long delay) { ... }
```

**[Violacao e Explicacao]:** `fn`, `ln`, `amt` escondem nome/sobrenome/valor; `timeout` e `delay`
sem unidade obrigam o caller a abrir a implementacao (ou a documentacao) para saber se e
milissegundos ou segundos - erro classico de integracao entre servicos.

**[Exemplo de Refatoracao]:**
```java
// ✅ nomes completos; unidade explicita no nome; nome e sobrenome agrupados (3 parametros, QCJ-MET-01);
// dinheiro em BigDecimal, nao double
public void cadastrarUsuario(NomeCompleto nomeCompleto, int idadeEmAnos, BigDecimal valorTransacao) { ... }
public void agendar(long timeoutEmMilissegundos, long atrasoEmSegundos) { ... }
```

> **Grupo de parametros relacionados:** quando os mesmos parametros viajam juntos em varios
> metodos (ex.: `latitude`/`longitude` sempre juntos), nao adicione mais parametros individuais -
> agrupe em um value object (`Coordenada`) - ver "Introduce Parameter Object" e "Primitive
> Obsession" em [refatoracoes-fowler.md](refatoracoes-fowler.md).

### Valor restrito a um conjunto conhecido: `enum` (`QCJ-ENM-01`)

Parametro ou campo `String status`/`int tipo` que so aceita alguns valores validos deve virar `enum`,
nao um primitivo generico. Excecao: valor aberto vindo de fora que o sistema nao controla (ex.:
codigo de pais) e constantes obvias (`0`, `1`, `-1`).

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-ENM-01: o compilador nao impede "aprovado", "APROVADA" ou "ok"
if ("APROVADO".equals(reserva.status())) { ... }
```

**[Exemplo de Refatoracao]:**
```java
// ✅ conjunto fechado: o compilador acusa valor inexistente e o `switch` exaustivo acusa caso esquecido
public enum StatusReserva { PENDENTE, APROVADA, CANCELADA }

if (reserva.status() == StatusReserva.APROVADA) { ... }
```

Para numeros de regra de negocio (limites, percentuais), veja "Replace Magic Number with Symbolic
Constant" em [refatoracoes-fowler.md](refatoracoes-fowler.md) (`QCJ-HEU-01`).
