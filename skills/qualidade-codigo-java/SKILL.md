---
name: qualidade-codigo-java
description: 'Guia de clean code aplicado a Java — DRY, KISS, YAGNI, SOLID com contexto, naming, imutabilidade, `Optional`, streams, tratamento de exceção, Object Calisthenics — e refactorings do Fowler (Remove Parameter, Extract Method, Replace Magic Number, etc.). É o lado "ativo" da revisão: `revisao-de-codigo-java` diz o que revisar; esta diz como aplicar.'
license: MIT
metadata:
  author: https://github.com/srportto/srportto
  version: "1.4.0"
  domain: code-quality
  triggers: clean code, boas praticas, refatorar, DRY, KISS, YAGNI, SOLID, SRP, Liskov, LSP, Interface Segregation, ISP, UnsupportedOperationException, imutabilidade, Optional, streams, Fowler, Object Calisthenics, Wrap All Primitives, First Class Collections, Law of Demeter, Tell Don't Ask
  role: reference
  scope: code-quality
  output-format: code
  related-skills: revisao-de-codigo-java, padroes-de-projeto-java, java-moderno
---

# Qualidade de Codigo Java (clean code + refactoring + Object Calisthenics)

Guia de **aplicacao** de clean code em Java e de refactorings do Fowler. E o "lado ativo" da revisao:
a `revisao-de-codigo-java` diz **o que revisar**; esta skill diz **como aplicar**.

**Carregamento proativo:** esta skill deve ser consultada **durante a geracao** de codigo Java -
nao so depois, na revisao. Ao escrever classe, metodo ou refactoring novo, aplique DRY/KISS/YAGNI,
Object Calisthenics e as convencoes de nomenclatura antes de entregar - nao espere o `java-revisor`
apontar a violacao.

> **Principio-mestre (Clean Code for AI):** todo codigo gerado ou revisado pelo foundry deve estar **otimizado para a
> janela de contexto do LLM** - nomes grepaveis, metodos curtos, arquivos pequenos, tipos explicitos
> e comentarios "por que".

## Quando usar / Quando NAO usar

- **Usar:** ao gerar ou alterar codigo Java, ao refatorar, ao corrigir o que a revisao apontou.
- **NAO usar:** revisar diff/PR com checklist por severidade -> `revisao-de-codigo-java`; regra de
  dependencia entre camadas -> `arquitetura-limpa-java`; JPA/Hibernate (N+1, dirty checking) ->
  `persistencia-jpa`; logging (formato, MDC) -> `monitoramento-java`.

## Entradas

Trecho de codigo Java (novo ou existente) e, se houver, o achado da revisao (sintoma). Sem testes
cobrindo o trecho, escreva a prova antes de refatorar (`testes-sistemas-java`).

## Decisao: sintoma -> regra -> reference -> refactoring

A coluna **Regra** e o ID do registro (`revisao-de-codigo-java/references/checklist-*.md`): e o que o code review cobra, com
nivel (DEVE/DEVERIA/RECOMENDADO) e `Ajustavel` definidos la. Sintoma sem ID e **recomendacao do foundry (fora do registro)**.

| Sintoma no codigo | Regra | Principio | Reference | Refactoring |
|---|---|---|---|---|
| `Optional.get()` sem checagem | `QCJ-OPT-01` (DEVE) | Optional correto | [imutabilidade-optional-streams.md](references/imutabilidade-optional-streams.md) | `orElseThrow`/`map` |
| `AutoCloseable` aberto sem try-with-resources | `QCJ-REC-01` (DEVE) | Recursos | [refatoracoes-fowler.md](references/refatoracoes-fowler.md) (secao "Regras de correcao") | try-with-resources |
| `@SpringBootApplication` sem `public static void main(String[] args)` | `QCJ-ENT-01` (DEVE) | Entrypoint | [refatoracoes-fowler.md](references/refatoracoes-fowler.md) (secao "Regras de correcao") | Restaurar o `main` classico |
| `switch` com `default` sobre `sealed`/`enum` do dominio | `QCJ-SWT-01` (DEVERIA) | Exaustividade | [refatoracoes-fowler.md](references/refatoracoes-fowler.md) (secao "Regras de correcao") | Remover o `default` |
| Record com `List`/`Map`/`Set`/array/`Date` sem copia defensiva | `QCJ-IMU-02` (DEVERIA) | Imutabilidade | [imutabilidade-optional-streams.md](references/imutabilidade-optional-streams.md) | `List.copyOf` no construtor compacto |
| Setters publicos, estado mutavel pos-construcao | `QCJ-IMU-01` (RECOMENDADO) | Imutabilidade | [imutabilidade-optional-streams.md](references/imutabilidade-optional-streams.md) | Converter em `record` / `final` |
| `forEach` mutando lista externa | `QCJ-STR-01` (RECOMENDADO) | Stream sem efeito colateral | [imutabilidade-optional-streams.md](references/imutabilidade-optional-streams.md) | Replace Loop with Pipeline |
| `catch` amplo, causa perdida, `RuntimeException` generica | `ERR-CAT-01`, `ERR-CAU-01`, `ERR-EXC-01` | Exception handling | [excecoes.md](references/excecoes.md) | Excecao de dominio + causa preservada |
| **God Class**: classe com varios motivos para mudar (regra + SQL + evento) | `QCJ-SRP-01` (DEVERIA) | SRP | [solid.md](references/solid.md) | Extract Class; porta em `port/out` |
| **Metodo longo** (> ~20 linhas, etapas numeradas em comentario), 4+ parametros, flag `boolean` | `QCJ-MET-01` (DEVERIA) | Metodo enxuto | [refatoracoes-fowler.md](references/refatoracoes-fowler.md) | Extract Method; Introduce Parameter Object; Replace Flag Argument |
| Arquivo > 500 linhas ou aninhamento > 3 | `QCJ-CPX-01` (RECOMENDADO) | Complexidade | [refatoracoes-fowler.md](references/refatoracoes-fowler.md) | Guard Clause; Extract Method |
| Override que lanca `UnsupportedOperationException` ou fica vazio; `instanceof` no cliente; interface "gorda" | `QCJ-LSP-01` (DEVERIA) | LSP / ISP | [solid.md](references/solid.md) | Interface de capacidade (*role interface*); composicao no lugar de heranca |
| Mesmo `switch`/`if` por tipo em 2+ lugares | `QCJ-OCP-01` (RECOMENDADO) | OCP | [refatoracoes-fowler.md](references/refatoracoes-fowler.md) | Replace Conditional with Polymorphism; `sealed` + `switch` |
| `String status`/`int tipo` restrito a poucos valores | `QCJ-ENM-01` (RECOMENDADO) | Tipos expressivos | [nomenclatura.md](references/nomenclatura.md) | `enum` |
| Raw type (`List`, `Map` sem parametro) | `QCJ-RAW-01` (DEVERIA) | Type safety | [genericos-tipos.md](references/genericos-tipos.md) | Generic explicito |
| Parametro/retorno `ArrayList`/`HashMap` concreto | `QCJ-TIP-01` (RECOMENDADO) | Type safety | [genericos-tipos.md](references/genericos-tipos.md) | Interface no parametro |
| Nome generico (`Handler`, `Util`, `get`), sigla, parametro sem unidade | `QCJ-NOM-01` (RECOMENDADO) | Don't Abbreviate | [nomenclatura.md](references/nomenclatura.md) | Rename |
| Comentario que repete o codigo; codigo comentado | `QCJ-COM-01` (RECOMENDADO) | Comentario explica o porque | [clean-code-principios.md](references/clean-code-principios.md) | Remover; manter so o comentario de proveniencia |
| Mesma validacao/regra em 2+ lugares; interface com implementacao unica "para o futuro" | `QCJ-DRY-01` (RECOMENDADO) | DRY (3a ocorrencia) / KISS / YAGNI | [clean-code-principios.md](references/clean-code-principios.md) | Extract Method; Inline |
| Primitivo com invariante, colecao com regra, cadeia `a.b().c()`, magic number | `QCJ-HEU-01` (RECOMENDADO) | Object Calisthenics | [object-calisthenics.md](references/object-calisthenics.md) e [refatoracoes-fowler.md](references/refatoracoes-fowler.md) | Wrap primitives, First Class Collection, Replace Magic Number |
| Parametro nao usado/redundante | `QCJ-MET-01` | Fowler | [refatoracoes-fowler.md](references/refatoracoes-fowler.md) | Remove Parameter |
| Pedido de "aplicar SOLID" sem sintoma (interface para cada classe, uma classe por metodo) | — | SOLID com contexto (SRP = motivo de mudanca) | [solid.md](references/solid.md) (secao "Quando NAO aplicar") | Nenhum ate haver sintoma; Extract Class so entre atores distintos |

## Passo a passo (checklist)

- [ ] Identifique o sintoma na tabela e leia **so** a reference indicada.
- [ ] Garanta teste verde antes de mexer (ou escreva a prova primeiro).
- [ ] Aplique uma tecnica por vez, sem mudar comportamento.
- [ ] Rode os testes; remova imports nao usados (`remover-imports-nao-usados`).

## Saida

Codigo Java que preserva o comportamento, com nomes grepaveis, tipos explicitos e menos acoplamento.

## Validacao

Testes antes e depois verdes. **Refatorar preserva comportamento** - inclusive o que nao aparece no
tipo: ordem de processamento, momento do ack/commit, transacao, liberacao de recursos em `finally`,
cancelamento e timeouts.

## Gotchas

- Object Calisthenics sao **heuristicas de design**, nao bugs: aplique quando reduzem um problema
  concreto; classe coesa com 3 atributos nao precisa ser quebrada.
- DRY com bom senso: na 1a e 2a ocorrencia duplicar pode ser mais barato que a abstracao errada.
- SOLID vale onde ha **variacao real ou esperada**; SRP mede motivo de mudanca, nao numero de metodos.
  Corrigir LSP trocando o `throw` por override vazio troca falha ruidosa por falha silenciosa.
- Records sao o padrao para DTO/value object (ver `java-moderno`); nao use quando precisar de
  mutabilidade ou heranca.
- Use portugues ou ingles de forma consistente dentro do mesmo pacote/classe (recomendacao do foundry, fora do registro).
- Regras com ID tem nivel e `Ajustavel` no registro; o que a skill chama de "evite" sem ID nao e regra de time.

## Guia de references

| Arquivo | Quando ler |
|---|---|
| [clean-code-principios.md](references/clean-code-principios.md) | Duplicacao de regra ou abstracao especulativa (DRY, KISS, YAGNI) |
| [solid.md](references/solid.md) | Classe com varios motivos para mudar, subtipo que nao cumpre o contrato do pai, interface que obriga a implementar metodo inutil, ou duvida se um principio SOLID justifica a abstracao |
| [nomenclatura.md](references/nomenclatura.md) | Nomear classe/metodo/campo/parametro; nomes genericos e siglas |
| [imutabilidade-optional-streams.md](references/imutabilidade-optional-streams.md) | Setters, `Optional.get()`, streams com efeito colateral |
| [excecoes.md](references/excecoes.md) | `try/catch`, excecao de dominio, try-with-resources |
| [genericos-tipos.md](references/genericos-tipos.md) | Raw types e parametros com tipo concreto |
| [object-calisthenics.md](references/object-calisthenics.md) | Decidir quando uma tecnica vale a pena (tabela) e mapa das heuristicas para as regras do registro |
| [refatoracoes-fowler.md](references/refatoracoes-fowler.md) | Passo a passo e exemplos completos de refactorings do Fowler (inclui Replace Flag Argument) e antes/depois de `QCJ-IMU-02`, `QCJ-REC-01`, `QCJ-ENT-01`, `QCJ-SWT-01` |

# Quem aplica o que

| Situacao | Quem | Skill |
|---|---|---|
| Aplicar refactoring em uma classe/metodo | sessao principal | esta skill |
| Revisar diff/PR com checklist de severidade | agent `java-revisor` | `revisao-de-codigo-java` |
| Remocao de parametro focada (passo-a-passo) | sessao principal | esta skill (`references/refatoracoes-fowler.md#remove-parameter`) |
| Limpar imports nao usados | sessao principal | `remover-imports-nao-usados` |
| Centralizar configuracao dispersa (Shotgun Surgery) | session/engenheiro-devops | `arquitetura-limpa-java` (`references/modulos-spring.md`) |
| Decidir onde mora um value object novo | session/java-construtor | `arquitetura-limpa-java` |
