# Refatorações e Object Calisthenics — exemplos (Java)

Exemplos longos movidos de `qualidade-codigo-java` (SKILL mantém o resumo). São **heurísticas de design**: aplique quando reduzem um problema concreto do código em mãos; não as trate como bug automático.

## Sumário

- [Tell, Don't Ask & No Getters/Setters (Object Calisthenics)](#tell-dont-ask--no-getterssetters-object-calisthenics)
- [Primitive Obsession & Wrap All Primitives And Strings (Object Calisthenics)](#primitive-obsession--wrap-all-primitives-and-strings-object-calisthenics)
- [First Class Collections (Object Calisthenics)](#first-class-collections-object-calisthenics)
- [One Dot Per Line / Law of Demeter (Object Calisthenics)](#one-dot-per-line--law-of-demeter-object-calisthenics)
- [No Classes With More Than Two Instance Variables (Object Calisthenics)](#no-classes-with-more-than-two-instance-variables-object-calisthenics)
- [Replace Magic Number with Symbolic Constant (regra de negocio)](#replace-magic-number-with-symbolic-constant-regra-de-negocio)
- [Guard Clauses & Don't Use Else (Object Calisthenics)](#guard-clauses--dont-use-else-object-calisthenics)
- [Clean Code for AI (arquitetura para o agente)](#clean-code-for-ai-arquitetura-para-o-agente)
- [Bloaters e Change Preventers (centralizacao de mudanca)](#bloaters-e-change-preventers-centralizacao-de-mudanca)
- [Refactorings do Fowler - guia rapido](#refactorings-do-fowler---guia-rapido)
- [Remove Parameter](#remove-parameter)
- [Extract Method](#extract-method)
- [Replace Conditional with Polymorphism](#replace-conditional-with-polymorphism)
- [Introduce Parameter Object](#introduce-parameter-object)
- [Replace Flag Argument](#replace-flag-argument)
- [Replace Loop with Pipeline](#replace-loop-with-pipeline)
- [Regras de correcao - antes/depois](#regras-de-correcao---antesdepois-qcj-imu-02-qcj-rec-01-qcj-ent-01-qcj-swt-01)

## Tell, Don't Ask & No Getters/Setters (Object Calisthenics)

O codigo cliente **nao deve** perguntar o estado interno de um objeto para tomar uma decisao por
ele - a propria classe deve expor **metodos comportamentais** que realizam a acao com seus
proprios dados. A regra "No Getters/Setters/Properties" do Object Calisthenics foca no
encapsulamento de comportamentos e evita a exposicao indevida que viola a orientacao a objetos.
Getters/setters em entidades e value objects de dominio produzem **dominio anemico**: as regras
ficam espalhadas no service e a classe vira so um saco de dados. Uma classe exposta a manipulacao
de estado por fora gera separacao entre dados e comportamento.

> **Quando NAO aplicar:** DTOs de borda (request/response HTTP, mensagens de fila) sao `record`
> imutavel (`EST-DTO-01`): o Jackson 3 serializa records sem getters nem setters. A regra "sem
> getters/setters" vale para entidades de dominio e value objects. Ver `java-moderno` secao
> "Records" para quando usar `record` vs classe cheia. Regra verificavel relacionada: `QCJ-HEU-01`
> (Tell, Don't Ask, RECOMENDADO, ajustavel).

**[Codigo Nao Aderente]:**
```java
// Dominio anemico: o objeto e um saco de dados, a acao e feita de fora
public void aplicarDesconto(Produto produto) {
    if (produto.getPreco().compareTo(new BigDecimal("50")) > 0) {
        produto.setPreco(produto.getPreco().subtract(new BigDecimal("10")));
    }
}
```

**[Violacao e Explicacao]:**
1. **Ferimento de encapsulamento e do principio "Tell, Don't Ask"**: o cliente pergunta o preco
   para decidir a regra de negocio.
2. **Object-Orientation Abuser** (Refactoring Guru): a classe `Produto` e um saco de dados; toda
   a regra "desconto" vive no `Service`, espalhada.
3. **Concorrencia**: duas operacoes simultaneas podem ler o mesmo preco e terminar em
   inconsistencia (lost update) - encapsular permite usar lock otimista dentro de `Produto`.
4. **Janela de contexto do LLM**: o agente precisa ler 2 arquivos (Produto + Service) para
   entender uma unica regra; encapsular reduz para 1.
5. Se a regra mudar, sera necessario cacar onde esse getter/setter foi usado no codigo.

**[Exemplo de Refatoracao]:**
```java
public class Produto {
    private BigDecimal preco;

    // O objeto controla e protege sua propria regra
    public void aplicarDesconto(BigDecimal valorDesconto) {
        if (this.preco.compareTo(new BigDecimal("50")) > 0) {
            this.preco = this.preco.subtract(valorDesconto);
        }
    }
}

// O cliente so envia o comando
public void processar(Produto produto) {
    produto.aplicarDesconto(new BigDecimal("10"));
}
```

## Primitive Obsession & Wrap All Primitives And Strings (Object Calisthenics)

Nao use tipos primitivos (`long`, `int`, `String`, `double`, `BigDecimal` solto) para
representar conceitos com comportamento, validacao ou semantica proprios. A regra "Wrap All
Primitives And Strings" do Object Calisthenics determina que variaveis primitivas com
comportamento especifico de dominio (como validacoes proprias) devem ser encapsuladas em Objetos
(value objects imutaveis) que carregam parsing, validacao e operacoes.

> **Candidatos tipicos a value object (recomendacao do foundry, fora do registro; vale quando o valor
> tem invariante validada em varios lugares, `QCJ-HEU-01`):** `Money` (valor + moeda), `Cpf`, `Cnpj`,
> `AutorizacaoId`, `IdContrato`, `PartitionId`, `PurgeRange`, `PeriodoVigencia` (inicio + fim),
> `ChavePix`. Campo sem regra propria nao precisa ser embrulhado.

**[Codigo Nao Aderente]:**
```java
public class Pessoa {
    private String cpf; // Obsessao por tipo primitivo

    public Pessoa(String cpf) {
        if (cpf == null || cpf.length() != 11) {
            throw new IllegalArgumentException("CPF invalido");
        }
        this.cpf = cpf;
    }
}
```

**[Violacao e Explicacao]:** o CPF em formato `String` espalha logica de validacao pela classe.
O agente de IA precisa inferir o formato, consumindo janela de contexto. A regra de validacao
nao pertence estruturalmente a `Pessoa`.

**[Exemplo de Refatoracao]:**
```java
public record Cpf(String numero) { // Value object imutavel que contem suas regras
    public Cpf {
        if (numero == null || numero.length() != 11) {
            throw new IllegalArgumentException("CPF invalido");
        }
    }
}

public class Pessoa {
    private final Cpf cpf; // Propriedade tipada, protegida e imutavel (QCJ-IMU-01)

    public Pessoa(Cpf cpf) {
        this.cpf = cpf;
    }
}
```

Exemplo mais rico (com operacoes de dominio):

**[Codigo Nao Aderente]:**
```java
public class PixBufferRingPartitionPurgeManager {
    public void executePurge(String particaoStr, String rangeStr) {
        // parsing fragil + regra de dominio solta em if
        int inicio = Integer.parseInt(rangeStr.split("-")[0]);
        int fim    = Integer.parseInt(rangeStr.split("-")[1]);
        int part   = Integer.parseInt(particaoStr);
        if (part >= inicio && part <= fim) {
            bufferRing.purge(part);
        }
    }
}
```

**[Violacao e Explicacao]:**
1. **Primitive Obsession** (Refactoring Guru): `String` carregando semantica de range, parsing
   repetido em todo lugar, validacao fragil (`split("-")` quebra com `"900-999-1000"`).
2. **Nomes nao grepaveis**: `Handler`/`Manager` solto, parametros `p`/`rng` ilegiveis.
3. **Janela de contexto do LLM**: o agente precisa inferir o formato da string e a regra de
   range a cada leitura. Encapsular torna o tipo auto-documentado.

**[Exemplo de Refatoracao]:**
```java
public record PartitionId(int value) {
    public PartitionId {
        if (value < 0) throw new IllegalArgumentException("partition deve ser >= 0");
    }
}

public record PurgeRange(int inicio, int fim) {
    public PurgeRange {
        if (inicio > fim) throw new IllegalArgumentException("range invalido");
    }
    public boolean contains(PartitionId p) {
        return p.value() >= inicio && p.value() <= fim;
    }
}

public class PixBufferRingPartitionPurgeManager {
    public void executePurge(PartitionId currentPartition, PurgeRange purgeRange) {
        if (purgeRange.contains(currentPartition)) {
            bufferRing.purge(currentPartition);
        }
    }
}
```

## First Class Collections (Object Calisthenics)

Qualquer classe que contenha uma colecao nao deve conter **outras** variaveis de membro. Se voce
tem um conjunto de elementos, crie uma classe dedicada exclusivamente a essa colecao, com seus
comportamentos de filtro, agrupamento e adicao encapsulados.

**[Codigo Nao Aderente]:**
```java
// ❌ Colecao misturada com outros atributos; cargo como String livre (QCJ-ENM-01)
public class Empresa {
    private String razaoSocial;
    private List<Funcionario> funcionarios;

    // Metodos que manipulam a lista se misturam com metodos da empresa
    public List<Funcionario> buscarContadores() {
        return funcionarios.stream()
            .filter(f -> f.getCargo().equals("contador"))
            .toList();
    }
}
```

**[Violacao e Explicacao]:** os comportamentos de filtro e agrupamento de funcionarios poluem a
classe `Empresa`. O acoplamento entre a colecao e a classe hospedeira dificulta evolucao e teste
isolado.

**[Exemplo de Refatoracao]:**
```java
public enum Cargo { CONTADOR, ANALISTA, GERENTE } // conjunto fechado: enum, nao String (QCJ-ENM-01)

public class QuadroFuncionarios { // First Class Collection
    private final List<Funcionario> funcionarios;

    public QuadroFuncionarios(List<Funcionario> funcionarios) {
        this.funcionarios = List.copyOf(funcionarios); // copia defensiva
    }

    // Comportamentos especificos tem um lar
    public List<Funcionario> buscarContadores() {
        return funcionarios.stream()
            .filter(f -> f.cargo() == Cargo.CONTADOR)
            .toList();
    }
}

public class Empresa {
    private final String razaoSocial;
    private final QuadroFuncionarios quadro;

    public Empresa(String razaoSocial, QuadroFuncionarios quadro) {
        this.razaoSocial = razaoSocial;
        this.quadro = quadro;
    }
}
```

## One Dot Per Line / Law of Demeter (Object Calisthenics)

Evite cadeias extensas de chamadas que atravessam varios objetos. Se voce usa mais de um ponto
na mesma linha, o seu objeto e um intermediario sabendo demais sobre a estrutura dos outros
(quebra de encapsulamento - "Only talk to your immediate friends").

**[Codigo Nao Aderente]:**
```java
// Navegando a estrutura interna (quebra de encapsulamento)
String nomeChefe = funcionario.getDepartamento().getChefe().getNome();
```

**[Violacao e Explicacao]:** a estrutura interna do objeto fica exposta, dificultando a leitura
e acoplando fortemente as classes. Mudancas na hierarquia `Funcionario -> Departamento -> Chefe`
quebram todos os call sites.

**[Exemplo de Refatoracao]:**
```java
// O objeto expressa intencoes via metodos comportamentais diretos
String nomeChefe = funcionario.getNomeChefeDepartamento();
```

> **Excecoes controladas:** DTOs flattenizados para transporte de borda (`endereco.cidade.uf`)
> e fluent builders encadeados (`PedidoBuilder.com(cliente).com(item).build()`) sao
> aceitaveis - a regra se aplica a chamadas de **comportamento** que atravessam dominios.

## No Classes With More Than Two Instance Variables (Object Calisthenics)

Heuristica do Object Calisthenics (**recomendacao do foundry, fora do registro**): o que o registro
cobra e o resultado, em `QCJ-SRP-01` (classe com um unico motivo para mudar, DEVERIA, ajustavel) e
`QCJ-HEU-01` (heuristicas de design, RECOMENDADO). O limite de **duas** variaveis de instancia forca coesao,
composicao e abstracao: o objetivo pratico e agrupar variaveis em logicas menores quando a classe
assume muitas responsabilidades - quem passa muito disso quase sempre tem mais de uma razao para
mudar (SRP ferida, ver [solid.md](solid.md)).

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-SRP-01: dados pessoais e contratuais na mesma classe
public class Funcionario {
    private String nome;
    private int idade;
    private String cargo;
    private String departamento;
}
```

**[Violacao e Explicacao]:** a classe tem muitos atributos e assume informacoes tanto pessoais
quanto contratuais. Mudancas em "informacoes pessoais" exigem mexer na mesma classe que cuida
de "informacoes de trabalho".

**[Exemplo de Refatoracao]:**
```java
public class Funcionario {
    private final InformacoesPessoais dadosPessoais;   // Agrupa nome e idade
    private final InformacoesTrabalho dadosTrabalho;   // Agrupa cargo e departamento

    public Funcionario(InformacoesPessoais dadosPessoais, InformacoesTrabalho dadosTrabalho) {
        this.dadosPessoais = dadosPessoais;
        this.dadosTrabalho = dadosTrabalho;
    }
}
```

> **Quando NAO aplicar a risca:** entidades JPA e DTOs de borda naturalmente carregam
> varios campos. A regra orienta o **codigo de dominio** (agregados, value objects,
> servicos); adapte para `record` quando o objeto for puramente dados, ou divida em
> composicoes de 2 grupos.

## Replace Magic Number with Symbolic Constant (regra de negocio)

Literal numerico ou `String` com **significado de dominio** no meio de validacoes, formulas ou
`switch`/`if` deve virar constante nomeada, `enum` ou value object (`QCJ-HEU-01`, RECOMENDADO,
ajustavel; **Importante** se o mesmo valor de regra aparece diferente em dois lugares). Conjunto
fechado de valores como `int tipo`/`String status` e tratado por `QCJ-ENM-01`.

> **Quando NAO aplicar:** constantes matematicas universais triviais (`0`, `1`, `100` como
> percentual, indices de array) podem permanecer. A regra se aplica a literais com semantica
> de negocio desconhecida para quem nao e SME do dominio.

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-HEU-01 e QCJ-ENM-01: literais sem nome e `int tipo` para conjunto fechado
public void validarTransacaoPix(Conta conta, BigDecimal valor, int tipo) {
    if (valor.compareTo(new BigDecimal("50000")) > 0) {           // 50000 = ?
        throw new BusinessException("valor excede limite");
    }
    if (tipo == 1) {                                               // 1 = ?
        conta.sacar(valor);
    } else if (tipo == 2) {                                        // 2 = ?
        conta.depositar(valor);
    }
}
```

**[Violacao e Explicacao]:**
1. **Magic Numbers** (Refactoring Guru + Object Calisthenics): o significado de `50000`, `1` e
   `2` esta oculto - o agente precisa adivinhar a regra de negocio.
2. **Acoplamento de mudanca**: se o Banco Central alterar o limite regulatorio, o agente tem
   que cacar `50000` no projeto inteiro (e pode errar um).
3. **Custo de janela de contexto**: cada literal exige uma volta ao dominio para entender.

**[Exemplo de Refatoracao]:**
```java
// Limite regulado pelo Banco Central na resolucao BCB 123/2024, art. 7o paragrafo 2o.
// Nao alterar sem alinhamento com compliance.
private static final BigDecimal LIMITE_MAXIMO_PIX_AUTOMATICO = new BigDecimal("50000");

public enum TipoTransacao { SAQUE, DEPOSITO }

public void validarTransacaoPix(Conta conta, Money valor, TipoTransacao tipo) {
    if (valor.isGreaterThan(LIMITE_MAXIMO_PIX_AUTOMATICO)) {
        throw new BusinessException(String.format(
            "Valor %s excede limite PIX Automatico de %s",
            valor, LIMITE_MAXIMO_PIX_AUTOMATICO));
    }
    switch (tipo) {
        case SAQUE    -> conta.sacar(valor);
        case DEPOSITO -> conta.depositar(valor);
    }
}
```

> **Por que `enum` em vez de `int`?** Porque o compilador garante exhaustive switch em
> `sealed` types, e o `rg "TipoTransacao.SAQUE"` cai direto onde o tipo e usado.

**Constantes tecnicas** (retry, timeouts, tamanhos de pagina) seguem o mesmo principio -
qualquer literal repetido em mais de um lugar vira constante nomeada:

**[Codigo Nao Aderente]:**
```java
if (tentativas > 3) { ... }
Thread.sleep(1000L);
```

**[Exemplo de Refatoracao]:**
```java
private static final int MAX_TENTATIVAS = 3;
private static final long INTERVALO_RETRY_MS = 1_000L;
```

## Guard Clauses & Don't Use Else (Object Calisthenics)

Recomendacao do foundry (fora do registro; o que o registro cobra e o aninhamento, `QCJ-CPX-01`:
**aninhamento <= 3**, RECOMENDADO, ajustavel): evite `else` quando o `if` ja retorna/lanca (regra "Don't
Use Else" do Object Calisthenics). Assuma o fluxo padrao e faca validacoes atraves de Fail-Fast,
Early Return ou Guard Clauses. Cada nivel de indentacao extra multiplica o custo cognitivo do LLM
para rastrear o estado da execucao. Um `else` curto e claro e aceitavel.

> **Excecao:** o `else` e tolerado em `switch` expressions (Java 14+) e em pattern matching
> exaustivo de `sealed` types, que sao esgotamento, nao aninhamento.

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-CPX-01: aninhamento de 4 niveis e `else` apos throw
public void processar(Pedido pedido) {
    if (pedido != null) {
        if (pedido.itens() != null) {
            if (!pedido.itens().isEmpty()) {
                if (pedido.valor().signum() > 0) {
                    executar(pedido);
                } else {
                    throw new BusinessException("valor invalido");
                }
            } else {
                throw new BusinessException("sem itens");
            }
        } else {
            throw new BusinessException("itens nulos");
        }
    }
}
```

**[Violacao e Explicacao]:**
1. **Aninhamento profundo (4 niveis)** - piramide de `if/else` torna impossivel seguir o fluxo
   principal sem perder o estado.
2. **Else explicito** - quando o `if` retorna/throw, o `else` e ruido.
3. **Metodo longo** - excede 20 linhas; viola regra de janela de contexto.
4. Para LLMs, o "else" desvia a atencao da logica continua.

**[Exemplo de Refatoracao]:**
```java
public void processar(Pedido pedido) {
    if (pedido == null || pedido.itens() == null || pedido.itens().isEmpty()) {
        return;
    }
    if (pedido.valor().signum() <= 0) {
        throw new BusinessException("valor invalido");
    }
    executar(pedido);
}
```

## Clean Code for AI (arquitetura para o agente)

Regras vitais para quando o LLM interage e edita a base de codigo:

Cada item abaixo aponta a regra do registro que o cobra; o que nao tem ID e **recomendacao do foundry
(fora do registro)**.

1. **Metodos pequenos** (`QCJ-MET-01`, DEVERIA, ajustavel): metodos curtos (referencia de 4-20 linhas)
   cabem na mesma tool call do LLM, evitando perda de contexto. Acima disso, **Extract Method** ate
   caber. Um nivel de indentacao por metodo e a meta ideal do Object Calisthenics; o registro
   limita o **aninhamento a 3** (`QCJ-CPX-01`).
2. **Tamanho de arquivo** (`QCJ-CPX-01`): 300-500 linhas. Acima disso, dividir por responsabilidade
   (SRP). Arquivos grandes sao truncados em diffs e forcam o agente a carregar contexto irrelevante.
3. **SRP (Responsabilidade Unica)** (`QCJ-SRP-01`, DEVERIA, ajustavel): permite edicoes isoladas via AI
   sem efeito colateral destrutivo. Uma classe com mais de uma razao para mudar gera conflitos de
   merge e dificuldade do agente em raciocinar sobre impacto.
4. **Comentarios de proveniencia** (`QCJ-COM-01`, RECOMENDADO): embora comentarios obvios (`// incrementa i`,
   `// verifica se o saldo e maior que zero`) consumam tokens de IA a toa e devam sumir,
   documentacoes que explicam o **motivo** da decisao de negocio sao cruciais. Regra pratica:
   se o `git blame` + nome do metodo ja respondem "o que", o comentario e redundante. Se a
   regra veio de um oficio, um ADR ou um workaround de bug antigo, **esse** comentario
   precisa existir.
5. **Testes que o agente consegue rodar (TDD headless rapido)**: testes automatizados
   funcionam como bussola, diferenciando o agente agil do que trabalha "chutando". Sem
   feedback rapido, o LLM nao consegue validar refactorings.
6. **Injecao de Dependencias**: instanciar dependencias hardcoded (`new EmailService()` no
   construtor) impede o isolamento no momento do teste. Usar DI por construtor facilita a
   refatoracao e as suites de teste.

**[Codigo Nao Aderente]:**
```java
// ruido que come janela de contexto
// incrementa i
i++;
// verifica se o saldo e maior que zero
if (saldo.compareTo(BigDecimal.ZERO) > 0) { ... }
```

**[Violacao e Explicacao]:** `// incrementa i` e `// verifica se o saldo e maior que zero` sao
traducoes literais do codigo - `git blame` + nome do metodo ja respondem "o que". Gastam tokens
e atrapalham a leitura do agente.

**[Exemplo de Refatoracao]:**
```java
// comentario de proveniencia: explica decisao nao-obvia
// Limite regulado pelo Banco Central na resolucao BCB 123/2024, art. 7o paragrafo 2o.
// Nao alterar sem alinhamento com compliance.
private static final BigDecimal LIMITE_MAXIMO_PIX_AUTOMATICO = new BigDecimal("50000");
```

**Tipagem explicita:** assinaturas devem ser fortemente tipadas. `Map`/`List`/`Set` sem tipo,
`Object`, `String` para tudo, ou raw types obrigam o agente a inferir tipos a cada leitura.

## Bloaters e Change Preventers (centralizacao de mudanca)

Se uma unica alteracao de regra de negocio exige editar 20 arquivos diferentes, o codigo esta
mal distribuido. Tipos comuns a vigiar:

- **Primitive Obsession** (ver secao acima) - quando a regra de dominio esta no `if` solto, mudar
  a regra exige varrer o projeto.
- **Shotgun Surgery** - uma feature nova precisa tocar 5 classes? Falta um *aggregate root* ou
  *use case* que concentre a operacao. Ver `arquitetura-limpa-java`.
- **Divergent Change** - uma classe muda por motivos nao-relacionados? Extrair por
  responsabilidade (SRP).
- **Configuracao dispersa** - `@Value("${limite.pix}")` espalhado por 10 arquivos? Mover para
  um unico `@ConfigurationProperties` injetado por construtor.

---

## Refactorings do Fowler - guia rapido

Repositório dos refactorings mais comuns em Java moderno, com exemplo (Codigo Nao Aderente /
Violacao e Explicacao / Exemplo de Refatoracao) unificado com a skill `revisao-de-codigo-java`.
Cada refactoring resolve um **cheiro** (code smell) especifico - nao aplique por aplicar.

> **Mapeamento smell -> refactoring:** Tell-Don't-Ask, Primitive Obsession, Magic Numbers e
> Guard Clauses tem secoes dedicadas acima. Esta parte cobre os refactorings mecanicos
> (Remove Parameter, Extract Method, Replace Conditional with Polymorphism, Replace Flag Argument, Introduce Parameter
> Object, Replace Loop with Pipeline) sem duplicar conteudo ja presente.

## Remove Parameter

Aplique o refactoring **Remove Parameter** do repositório do Fowler quando um parâmetro de método
está **não usado** ou é **redundante** (valor obtível de campo da classe, constante ou outra
chamada de método).

**Quando:** um parametro nunca e usado, ou seu valor pode ser obtido de outro lugar (campo da classe,
constante, chamada de metodo).

### Quando aplicar

- **Parâmetro nunca referenciado** no corpo (verifique com Grep pelo nome, **incluindo** Javadoc,
  anotações, generics e tipos em assinatura).
- **Valor redundante com campo da classe** — o método pode usar o campo diretamente.
- **Valor constante** — sempre passado com o mesmo valor; vira constante.

**[Codigo Nao Aderente]:**
```java
// "isCloud" e recebido mas nunca influencia o resultado
public Backend selecionarBackend(long tableId, ConnectContext context, boolean isCloud) {
    return sistemaInfo.getBackend(selecionarBackendInterno(tableId, context.getCluster()));
}
```

**[Violacao e Explicacao]:** parametro morto infla a assinatura, confunde o caller sobre
qual valor passar, e e candidato permanente a "ser usado no futuro" - abstracao especulativa
(YAGNI).

**[Exemplo de Refatoracao]:**
```java
public Backend selecionarBackend(long tableId, ConnectContext context) {
    return sistemaInfo.getBackend(selecionarBackendInterno(tableId, context.getCluster()));
}
```

### Code Before / After

**Antes** (❌ `isCloud` morto; 3 parametros, no limite de `QCJ-MET-01`; o tratamento de erro ja segue
`ERR-CAU-01`/`ERR-CAT-01`: excecao especifica, causa preservada, contexto da operacao):

```java
public Backend selectBackendForGroupCommit(long tableId, ConnectContext context, boolean isCloud)
        throws LoadException, DdlException {
    if (Env.getCurrentEnv().isMaster()) {
        return Env.getCurrentSystemInfo()
                .getBackend(selectBackendForGroupCommitInternal(tableId, context.getCloudCluster(), isCloud));
    }
    try {
        long backendId = new MasterOpExecutor(context)
                .getGroupCommitLoadBeId(tableId, context.getCloudCluster(), isCloud);
        return Env.getCurrentSystemInfo().getBackend(backendId);
    } catch (MasterOpException e) {
        // preserva a causa e diz o que estava sendo feito (ERR-CAU-01)
        throw new LoadException("falha ao obter backend de group commit, tableId=" + tableId, e);
    }
}
```

**Depois** (✅):

```java
// parametro removido: isCloud (nao era usado, so repassado a chamadas que tambem o ignoravam)
public Backend selectBackendForGroupCommit(long tableId, ConnectContext context)
        throws LoadException, DdlException {
    if (Env.getCurrentEnv().isMaster()) {
        return Env.getCurrentSystemInfo()
                .getBackend(selectBackendForGroupCommitInternal(tableId, context.getCloudCluster()));
    }
    try {
        long backendId = new MasterOpExecutor(context)
                .getGroupCommitLoadBeId(tableId, context.getCloudCluster());
        return Env.getCurrentSystemInfo().getBackend(backendId);
    } catch (MasterOpException e) {
        throw new LoadException("falha ao obter backend de group commit, tableId=" + tableId, e);
    }
}
```

`isCloud` foi removido: não era usado dentro do método (era apenas repassado às chamadas internas
que também não o utilizavam de fato).

### Quando NÃO aplicar

- **Parâmetro de interface/override** — exige remover também da interface e de **todos** os
  callers, custo alto; pondere.
- **Parâmetro reservado para extensão futura** — abstração especulativa, YAGNI; só remova com
  certeza de que não será usado (ver `qualidade-codigo-java`, seção YAGNI).
- **Parâmetro de callback/API pública** — parte de um contrato; remover quebra o cliente.

### Task — passos internos

Realize internamente, sem expor esses passos no output:

1. Identifique, em cada método, parâmetros não usados ou redundantes (valor obtível de campo da
   classe, constante ou outra chamada de método).
2. Remova o parâmetro da assinatura **e de todas as chamadas internas** que o recebem.
3. Garanta que o método continua funcionando após a remoção.
4. Output **apenas o código refatorado** em um único bloco `java`.
5. Não remova nenhuma funcionalidade do método original.
6. Inclua um comentário de uma linha acima de cada método modificado, indicando o parâmetro
   removido e por quê.

### Validação

Depois de aplicar o refactoring:

- Rode o build (`mvn clean compile`) — confirmação mecânica de que nada quebrou.
- Rode a suite de testes daquele módulo — se existirem.
- Peça revisão ao agent `java-revisor` com o diff, referenciando esta skill.

## Extract Method

Regra verificável: `QCJ-MET-01` (método enxuto: uma coisa, ≤ 20 linhas de referência, ≤ 3 parâmetros, sem `boolean` que escolhe comportamento). Para 4+ parâmetros, veja [Introduce Parameter Object](#introduce-parameter-object).

**Quando:** um trecho de codigo tem um proposito claro e pode ser nomeado, ou voce quer reusa-lo.
**Regra pratica:** metodo com mais de 20 linhas, ou que misture "preparar/validar" com "executar",
sempre tem um `Extract Method` a oferecer.

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-MET-01: validar e executar no mesmo metodo (na pratica, dezenas de linhas)
public void processar(Pedido pedido) {
    if (pedido.getValor() == null || pedido.getValor().signum() <= 0) {
        throw new BusinessException("Valor invalido");
    }
    if (pedido.getItens() == null || pedido.getItens().isEmpty()) {
        throw new BusinessException("Pedido sem itens");
    }
    // ... logica principal comeca aqui
}
```

**[Violacao e Explicacao]:** metodo com 2 responsabilidades (validar + executar) e > 20
linhas; validacao inline polui o fluxo principal e impede teste isolado da regra.

**[Exemplo de Refatoracao]:**
```java
public void processar(Pedido pedido) {
    validar(pedido);
    // ... logica principal comeca aqui
}

private void validar(Pedido pedido) {
    if (pedido.getValor() == null || pedido.getValor().signum() <= 0) {
        throw new BusinessException("Valor invalido");
    }
    if (pedido.getItens() == null || pedido.getItens().isEmpty()) {
        throw new BusinessException("Pedido sem itens");
    }
}
```

## Replace Conditional with Polymorphism

Regra verificavel: `QCJ-OCP-01` (RECOMENDADO, ajustavel; **Importante** se a mesma decisao por tipo
diverge entre lugares). Um unico `switch` exaustivo sobre `sealed`/`enum` nao e violacao (`QCJ-SWT-01`).

**Quando:** um `switch`/`if` chain decide por **tipo** e cada ramo tem logica distinta.

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-OCP-01: instanceof chain decide por tipo, com throw generico para tipo desconhecido
public BigDecimal calcularTaxa(Pagamento pagamento) {
    if (pagamento instanceof Pix) return BigDecimal.ZERO;
    if (pagamento instanceof Cartao) return new BigDecimal("0.03");
    throw new IllegalStateException("Tipo desconhecido");
}
```

**[Violacao e Explicacao]:** `instanceof` chain e aberta a extensao (cada novo tipo exige
editar o metodo) e o `throw` final so e detectado em runtime; o compilador nao ajuda a lembrar
todos os tipos.

**[Exemplo de Refatoracao]:**
```java
// sealed type + switch exaustivo (ver java-moderno)
public BigDecimal calcularTaxa(Pagamento pagamento) {
    return switch (pagamento) {
        case Pix _    -> BigDecimal.ZERO;
        case Cartao _ -> new BigDecimal("0.03");
        // compilador exige todos os casos se Pagamento for sealed, sem `default` (QCJ-SWT-01)
    };
}
```

## Introduce Parameter Object

Regra verificavel: `QCJ-MET-01` (ate 3 parametros; 4 ou mais pedem objeto de parametro).

**Quando:** um grupo de parametros viaja junto em varios metodos (e o oposto de "Primitive
Obsession" - aqui o grupo e heterogeneo, mas sempre os mesmos campos).

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-MET-01: 4 parametros, grupo que viaja junto em varios metodos; `String status` para conjunto fechado (QCJ-ENM-01)
public void buscar(LocalDate inicio, LocalDate fim, String status, int pagina) { ... }
public void exportar(LocalDate inicio, LocalDate fim, String status) { ... }
```

**[Violacao e Explicacao]:** os mesmos 4 parametros se repetem; adicionar/remover um campo
exige editar a assinatura de cada metodo e cada caller; propensao a erros de ordem (trocar
`inicio` por `fim`).

**[Exemplo de Refatoracao]:**
```java
public enum StatusPedido { ABERTO, PAGO, CANCELADO } // conjunto fechado: enum (QCJ-ENM-01)

public record FiltroPedido(LocalDate inicio, LocalDate fim, StatusPedido status) {}

public void buscar(FiltroPedido filtro, int pagina) { ... }
public void exportar(FiltroPedido filtro) { ... }
```

## Replace Flag Argument

Regra verificavel: `QCJ-MET-01` (sem argumento `boolean` que escolhe o comportamento).

**Quando:** um parametro `boolean` seguido de `if (flag)` faz o metodo ter dois comportamentos; o
ponto de chamada (`fechar(pedido, true)`) nao diz o que `true` significa. Separe em metodos com nome
de intencao (ou use um `enum` quando houver mais de duas variantes).

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-MET-01: flag boolean escolhe o comportamento; o chamador le `fechar(p, true)` sem saber o que muda
public void fechar(Pedido pedido, boolean urgente) {
    if (urgente) {
        notificador.avisarAgora(pedido);
        fila.priorizar(pedido);
    } else {
        fila.enfileirar(pedido);
    }
}
```

**[Violacao e Explicacao]:** o metodo faz duas coisas; cada nova variante vira mais um `if`; testar
exige cobrir as duas ramificacoes do mesmo metodo.

**[Exemplo de Refatoracao]:**
```java
// ✅ cada metodo tem um nome de intencao e uma unica responsabilidade
public void fecharComUrgencia(Pedido pedido) {
    notificador.avisarAgora(pedido);
    fila.priorizar(pedido);
}

public void fecharNormalmente(Pedido pedido) {
    fila.enfileirar(pedido);
}
```

> Preserve o comportamento ao dividir: ordem das chamadas, transacao e liberacao de recursos nao mudam.

## Replace Loop with Pipeline

**Quando:** um loop acumula resultado em uma colecao com transformacoes triviais.

**[Codigo Nao Aderente]:**
```java
// loop mutando lista externa
List<String> nomes = new ArrayList<>();
for (Produto p : produtos) {
    if (p.isAtivo()) {
        nomes.add(p.getNome().toUpperCase());
    }
}
```

**[Violacao e Explicacao]:** loop imperativo com mutacao; impede paralelizacao futura e e
mais verboso que um pipeline curto para transformacoes triviais.

**[Exemplo de Refatoracao]:**
```java
List<String> nomes = produtos.stream()
    .filter(Produto::isAtivo)
    .map(p -> p.getNome().toUpperCase())
    .toList();
```

> Ver `revisao-de-codigo-java` (item 4 - Streams) e `java-moderno` (secao Stream) para quando loop
> e preferivel a pipeline (clareza > "tudo em stream"). Regra verificavel: `QCJ-STR-01`.

---

## Regras de correcao - antes/depois (`QCJ-IMU-02`, `QCJ-REC-01`, `QCJ-ENT-01`, `QCJ-SWT-01`)

Quatro regras de correcao do registro (`checklist-correcao.md`) com o par antes/depois. Aplicam-se
sempre que o sintoma aparece; nao sao heuristicas de estilo.

### Record com componente mutavel faz copia defensiva (`QCJ-IMU-02`, DEVERIA, ajustavel)

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-IMU-02: o record guarda a lista do chamador; quem alterar a lista altera o "imutavel"
public record Carrinho(String id, List<Item> itens) {}
```

**[Exemplo de Refatoracao]:**
```java
// ✅ copia defensiva no construtor compacto: List.copyOf, Map.copyOf, Set.copyOf, array.clone(), Date -> Instant
public record Carrinho(String id, List<Item> itens) {
    public Carrinho {
        itens = List.copyOf(itens); // imutavel; lanca NPE se houver null, o que tambem protege a invariante
    }
}
```

### Recurso `AutoCloseable` fechado com try-with-resources (`QCJ-REC-01`, DEVE, nao ajustavel)

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-REC-01: se `executar` lancar, a conexao vaza; o close() manual no fim nao roda
Connection conexao = dataSource.getConnection();
PreparedStatement stmt = conexao.prepareStatement(SQL);
stmt.executeUpdate();
stmt.close();
conexao.close();
```

**[Exemplo de Refatoracao]:**
```java
// ✅ try-with-resources fecha na ordem inversa, mesmo com excecao
try (Connection conexao = dataSource.getConnection();
     PreparedStatement stmt = conexao.prepareStatement(SQL)) {
    stmt.executeUpdate();
} catch (SQLException e) {
    throw new PersistenciaException("falha ao gravar pedido, id=" + id, e); // preserva a causa (ERR-CAU-01)
}
```

### Classe `@SpringBootApplication` mantem `public static void main(String[] args)` (`QCJ-ENT-01`, DEVE, nao ajustavel)

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-ENT-01: instance main do JDK 25 nao funciona com o repackage do spring-boot-maven-plugin
@SpringBootApplication
public class PedidosApplication {
    void main() {
        SpringApplication.run(PedidosApplication.class);
    }
}
```

**[Exemplo de Refatoracao]:**
```java
// ✅ entrypoint classico, exigido pelo spring-boot-maven-plugin
@SpringBootApplication
public class PedidosApplication {
    public static void main(String[] args) {
        SpringApplication.run(PedidosApplication.class, args);
    }
}
```

### `switch` sobre `sealed`/`enum` do dominio e exaustivo, sem `default` (`QCJ-SWT-01`, DEVERIA, ajustavel)

**[Codigo Nao Aderente]:**
```java
// ❌ QCJ-SWT-01: o `default` esconde o tipo novo; o compilador nao avisa que faltou tratar
return switch (pagamento) {
    case Pix p    -> taxaPix(p);
    case Cartao c -> taxaCartao(c);
    default       -> BigDecimal.ZERO;
};
```

**[Exemplo de Refatoracao]:**
```java
// ✅ sem `default`: ao acrescentar um subtipo de `Pagamento`, o build quebra ate o caso ser tratado
return switch (pagamento) {
    case Pix p    -> taxaPix(p);
    case Cartao c -> taxaCartao(c);
};
```

---

