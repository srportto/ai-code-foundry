# ADR-PIXAUTO-0001: Fonte única, data de referência e ritual de atualização

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry
- **Assunto/prefixo:** 0 fonte única

## Contexto

- A documentação do Pix Automático está em `docs/01-pix-auto-documentacao-vigente`, e as normas, os books e a agenda de vigência em `docs/00-normas-gerais-vigentes`, `docs/01-todos-books-spi` e `docs/02-pix-automatico-notebookLM`.
- As skills do plugin só recebem `skills/`. Sem uma fonte única, cada resposta poderia usar uma cópia de data diferente.

## Decisão

- A fonte é `docs/`. A cópia que as skills leem é gerada por `scripts/sincronizar_pixauto.py` (ADR-0010 do repositório) e verificada pelo `validar.py`.
- Toda resposta sobre regra declara a **data de referência**, que é `normas_conferidas_em` do README da documentação (hoje 2026-12-20). A regra válida é a que tem vigência nessa data.
- Publicado não é valendo: uma regra com `a partir de` só entra em vigor na data indicada. Até lá, a versão atual continua certa.
- **Ritual de atualização**: (1) conferir a norma na página oficial; (2) atualizar o doc de fluxo e a referência comum; (3) atualizar as ADRs afetadas e o índice; (4) rodar o sincronizador; (5) rodar o validador; (6) conferir `revisar_ate` e a agenda.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Apontar as skills para `docs/` | Uma fonte só | Não chega ao projeto alvo | Plugin só distribui `skills/` (ADR-0010) |
| Cópia manual | Sem ferramenta | Diverge sem aviso | Sem verificação automática |

## Consequências

- Ganhos: uma fonte, com cópia verificada e data explícita.
- Perdas aceitas: a cópia precisa ser regenerada a cada mudança.
- Complexidade: rodar o sincronizador e o validador a cada atualização.

## Gatilhos de revisão

- Uma norma alterada sem atualização da agenda por mais de 30 dias.
- A cópia embutida passar de 1 MB sem o material ser revisto.

## Referências

- [ADR-0010](../ADRs/0010-adrs-de-time-embutidas-no-review.md)
- [Como atualizar](../01-pix-auto-documentacao-vigente/00-referencias/como-atualizar.md)
