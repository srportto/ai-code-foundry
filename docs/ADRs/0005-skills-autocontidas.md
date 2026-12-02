# ADR-0005: Skills autocontidas, sem módulos Maven de apoio

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-02
- **Responsáveis:** mantenedores do ai-code-foundry

## Contexto

Cerca de 245 trechos de skills apontavam para `examples/java` e `validation/java`, que não fazem sentido num distribuidor de skills.

## Decisão

`examples/` e `validation/java` foram removidos. Código de exemplo usado por uma skill fica em `assets/exemplos/` da própria skill (ilustrativo, Java 25 / Spring Boot 4). A validação do repositório é o script `scripts/validar.py`.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Manter módulos Maven | Exemplos testados | Peso, escopo e CI Java num repo de skills | Foco mudou |
| Mover para outro repositório | Preserva testes | Links entre repositórios frágeis | Exemplos embutidos bastam |

## Consequências

- **Ganhos:** Pacote leve e instalável.
- **Perdas aceitas:** Exemplos embutidos não são compilados aqui.

## Evidência e verificação

`python scripts/validar.py` verifica a parte automatizável desta decisão.

## Gatilhos de revisão

Exemplos divergirem do comportamento documentado.

## Referências

- https://docs.devin.ai/cli/extensibility
