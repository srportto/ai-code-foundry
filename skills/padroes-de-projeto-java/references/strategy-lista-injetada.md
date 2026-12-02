# Strategy por lista injetada

Leia este arquivo quando o problema for "escolher um serviço/produto entre vários candidatos em runtime" em código Spring: ele mostra a forma recomendada pelo foundry (Strategy com `List<Interface>` injetada, sem factory dedicada), um antes/depois e quando preferir `sealed` + `switch` no lugar.

Regras verificáveis (em [checklist-estilo](../../revisao-de-codigo-java/references/checklist-estilo.md)): `QCJ-OCP-01` (`switch`/`if` por tipo
repetido vira polimorfismo, `sealed` + `switch` ou Strategy; RECOMENDADO, ajustável) e `QCJ-PAD-01` (padrão GoF só diante de
problema concreto). A preferência por lista injetada em vez de factory é **recomendação do foundry (fora do registro)**.

## Strategy por lista injetada

Quando o problema é "escolher um serviço/produto entre vários candidatos em runtime", a recomendação do
foundry é **não** criar uma factory dedicada: use `List<Interface>` injetada pelo Spring, com cada
implementação se autodeclarando capaz (ou não) de tratar o pedido. O exemplo abaixo é ilustrativo.

```java
// ✅ O contrato usa um comando da aplicação (record), não o DTO de borda HTTP (EST-DTO-01)
public record ContratarProduto(TipoProduto tipoProduto, String contratante) {}

// Cada produto se autodeclara capaz de tratar o pedido — sem factory dedicada
public interface ContratacaoService {
    boolean suporta(ContratarProduto comando);
    Autorizacao contratar(ContratarProduto comando);
}

@Service
public class PixAutoService implements ContratacaoService {
    @Override
    public boolean suporta(ContratarProduto comando) {
        return comando.tipoProduto() == TipoProduto.PIX_AUTO;
    }
    // ...
}
// DdaAutoService, BoletoAutoService etc. seguem o mesmo formato — um @Service por produto

// Spring injeta TODAS as implementações de ContratacaoService automaticamente; sem factory,
// sem if/switch por tipo — adicionar produto novo = criar um @Service novo, nada existente muda
@Service
public class ContratarProdutoUseCase {
    private final List<ContratacaoService> servicos;

    public ContratarProdutoUseCase(List<ContratacaoService> servicos) { this.servicos = servicos; }

    public Autorizacao executar(ContratarProduto comando) {
        return servicos.stream()
                .filter(servico -> servico.suporta(comando))
                .findFirst()
                .orElseThrow(() -> new ProdutoNaoSuportadoException(comando.tipoProduto())) // exceção de domínio (ERR-EXC-01)
                .contratar(comando);
    }
}
```

O controller (infraestrutura) converte o DTO de request em `ContratarProduto` e a `Autorizacao` em DTO de resposta;
o mapeamento do erro para HTTP fica no handler central (`ERR-HTTP-02`).

Prefira esta forma (Strategy + lista injetada) a uma `ProdutoStrategyFactory` sempre que as
implementações já são beans do Spring e a seleção pode virar um predicado simples
(`suporta(comando)`).

## Antes → depois (Java 25)

**Antes:** `if/switch` por tipo dentro do orquestrador — todo produto novo mexe em código existente.

```java
@Service
public class ContratarProdutoUseCase {
    public Autorizacao executar(ContratarProduto comando) {
        // ❌ QCJ-OCP-01: cada produto novo exige editar este método (viola aberto/fechado);
        // o `default` sobre enum ainda esconde o tipo novo (QCJ-SWT-01)
        return switch (comando.tipoProduto()) {
            case PIX_AUTO -> pixAutoService.contratar(comando);
            case DDA_AUTO -> ddaAutoService.contratar(comando);
            default -> throw new ProdutoNaoSuportadoException(comando.tipoProduto());
        };
    }
}
```

**Depois:** a lista injetada acima — adicionar produto = criar um `@Service` novo; o orquestrador não muda.

## Alternativa sem Spring: `sealed` + `switch` exaustivo

Quando o conjunto de variantes é **fechado e conhecido** (meios de pagamento, por exemplo), um tipo selado com
`switch` exaustivo e sem `default` é mais simples que Strategy: um subtipo novo quebra a compilação onde falta
tratar. Exemplo executável:
[`Pagamento`](../assets/exemplos/Pagamento.java) (hierarquia
selada) e [`Tarifacao`](../assets/exemplos/Tarifacao.java)
(`switch` exaustivo com padrões de record), provados em
[`TarifacaoTest`](../assets/exemplos/TarifacaoTest.java).
Prefira Strategy por lista injetada quando as implementações são beans independentes e abertas a extensão.
