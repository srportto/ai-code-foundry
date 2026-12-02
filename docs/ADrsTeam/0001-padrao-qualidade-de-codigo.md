# ADR-TIME-0001: Padrão de engenharia — Qualidade de código (QCJ)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 01 Qualidade de código — `QCJ`

## Contexto

Código legível, imutável e simples reduz o custo de revisão e de manutenção. Os combinados cobrem `Optional`, recursos, imutabilidade, nomes, **classes com um único motivo para mudar (sem God Class)**, **métodos enxutos**, condicionais por tipo, enums no lugar de strings livres, genéricos sem raw types, comentários que explicam o porquê, DRY, subtipos e uso de recursos modernos do Java 25 sem preview.

- Escopo: vale para todo serviço do time.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-correcao.md`, `checklist-estilo.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 22 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0001) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `QCJ-OPT-01` | `Optional` é consumido com `orElse`/`orElseThrow`/`map`, nunca com `get()` sem checagem | DEVE | Crítico | não |
| `QCJ-REC-01` | Recurso `AutoCloseable` aberto no método é fechado com try-with-resources | DEVE | Crítico | não |
| `QCJ-SWT-01` | `switch` sobre `sealed` ou `enum` do próprio domínio é exaustivo, sem `default` — o compilador acusa o tipo novo | DEVERIA | Importante | sim |
| `QCJ-IMU-02` | Record com componente mutável (`List`, `Map`, `Set`, array, `Date`) faz cópia defensiva no construtor compacto | DEVERIA | Importante | sim |
| `QCJ-PRV-01` | Usar feature preview do JDK (ex.: padrão primitivo em `switch`, JEP 507) em código de produção | NÃO DEVERIA | Importante | não |
| `QCJ-ENT-01` | Classe `@SpringBootApplication` mantém `public static void main(String[] args)` | DEVE | Crítico | não |
| `QCJ-IMU-01` | Dados como `record` ou campos `final`, sem setter desnecessário | RECOMENDADO | Menor; Importante se o setter permite quebrar invariante | sim |
| `QCJ-STR-01` | Pipeline de stream curto e sem efeito colateral; loop quando for mais claro | RECOMENDADO | Menor | sim |
| `QCJ-NOM-01` | Nomes que revelam intenção e são grepáveis; sem `Handler`/`Manager`/`Helper`/`Util`/`Data`/`Info`/`Common`/`Base` sem qualificador; unidade no nome de valor numérico/temporal | RECOMENDADO | Menor | sim |
| `QCJ-CPX-01` | Arquivo até 300–500 linhas e aninhamento ≤ 3 (tamanho de método: `QCJ-MET-01`) | RECOMENDADO | Menor; Importante se a complexidade esconde bug ou impede testar | sim |
| `QCJ-SRP-01` | Classe tem um único motivo para mudar: sem *God Class* (regra de negócio + persistência + mensageria/HTTP no mesmo tipo; `*Service`/`*Manager` que cresce a cada feature) | DEVERIA | Importante | sim |
| `QCJ-MET-01` | Método faz uma coisa em um só nível de abstração: enxuto (referência ≤ 20 linhas), até 3 parâmetros (acima disso, objeto de parâmetro) e sem argumento `boolean` que escolhe o comportamento | DEVERIA | Importante | sim |
| `QCJ-OCP-01` | `switch`/`if` por tipo repetido em vários lugares vira polimorfismo, `sealed` + `switch` ou Strategy por lista injetada | RECOMENDADO | Menor; Importante se a mesma decisão por tipo diverge entre os lugares | sim |
| `QCJ-ENM-01` | Conjunto fechado de valores é `enum` (ou `sealed`), não `String`/`int` livre | RECOMENDADO | Menor; Importante se o mesmo valor aparece grafado de formas diferentes | sim |
| `QCJ-RAW-01` | Sem *raw types*: coleções e genéricos sempre parametrizados; `@SuppressWarnings("unchecked")` só com justificativa | DEVERIA | Importante | sim |
| `QCJ-COM-01` | Comentário explica o **porquê** (decisão de negócio, restrição, armadilha), não o **quê**; sem código comentado | RECOMENDADO | Menor | sim |
| `QCJ-HEU-01` | Heurísticas de design (magic number, Tell Don't Ask, Primitive Obsession, Demeter, Object Calisthenics) aplicadas quando reduzem problema concreto | RECOMENDADO | Menor; Importante se o mesmo valor de regra aparece diferente em dois lugares | sim |
| `QCJ-LSP-01` | Subtipo cumpre o contrato do tipo-pai; interface pequena por capacidade | DEVERIA | Importante; Crítico se caminho real de produção alcança ou override vazio engole efeito de negócio | não |
| `QCJ-DRY-01` | Extrair duplicação na 3ª ocorrência; sem abstração especulativa | RECOMENDADO | Menor | sim |
| `QCJ-TIP-01` | Assinatura pública recebe e retorna interface (`List`, `Map`, `Set`, `Collection`), não implementação concreta | RECOMENDADO | Menor | sim |
| `QCJ-VAR-01` | `var` só em variável local cujo tipo fica evidente no lado direito | RECOMENDADO | Menor | sim |
| `QCJ-PAD-01` | Padrão GoF aplicado só diante de problema concreto: sem fábrica que só faz `new`, `getInstance()` estático em app com injeção, `Cloneable` | RECOMENDADO | Menor | sim |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ QCJ-OPT-01**
```
var nome = repositorio.buscar(id).get(); // explode com NoSuchElementException
```

**✅ QCJ-OPT-01**
```
var nome = repositorio.buscar(id).orElseThrow(() -> new PedidoNaoEncontradoException(id));
```

**❌ QCJ-SRP-01**
```
class PedidoService { // God Class: regra + SQL + Kafka no mesmo tipo
    void processar(Pedido p) { validar(p); jdbc.update(SQL, p.id()); kafka.send("pedidos", p); }
}
```

**✅ QCJ-SRP-01**
```
class ProcessarPedido { // use case: só orquestra portas
    void executar(Pedido p) { regras.validar(p); repositorio.salvar(p); publicador.publicar(p); }
}
```

**❌ QCJ-MET-01**
```
void fechar(Pedido p, boolean urgente, String a, String b, String c) {
    // 1. valida ... 2. calcula ... 3. salva ... (60 linhas num método só)
}
```

**✅ QCJ-MET-01**
```
void fechar(Pedido p, OpcoesFechamento opcoes) { // cada etapa é um método pequeno
    validar(p);
    var total = calcular(p, opcoes);
    salvar(p, total);
}
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Deixar estilo a cargo de cada pessoa | Nenhum esforço inicial | Revisão vira debate de gosto e o mesmo defeito reaparece em serviços diferentes | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 3 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0001)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Equipe adotar nova versão do Java (feature final nova) mudança relevante no registro de regras de qualidade. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `QCJ`.
