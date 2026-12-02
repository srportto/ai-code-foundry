# ADR-0008: ADRs de time derivadas do registro de regras

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-02
- **Responsáveis:** mantenedores do ai-code-foundry

## Contexto

O foundry tem um registro de regras verificáveis (`skills/revisao-de-codigo-java/references/checklist-*.md`) e a skill `adr-padroes-java`, que gera ADRs de padrão no projeto alvo. Faltava uma forma de o **time** formalizar, uma única vez, os combinados de codificação que o code review passa a cobrar, sem depender de um projeto específico.

## Decisão

- `docs/ADrsTeam/` guarda as ADRs de padrão do time: uma por assunto (16, mesma numeração e prefixos do registro), mais `README.md` (índice) e `checklist-pr.md` (só regras `DEVE`/`NÃO DEVE`).
- As ADRs adotam os níveis, severidades e `Ajustável` do registro **sem ajustes**; trazem só ID, resumo e metadados (a definição completa fica no checklist de origem).
- Foram promovidas a `Status: Aceita` em 2026-12-02 por decisão do mantenedor (ver ADR-0010); o `java-revisor` e o hook de sessão só tratam como regra ADR `Aceita`.
- Exceções do time entram em "Ajustes do projeto" de cada ADR, só para regras `Ajustável: sim`, com motivo e dono.
- O validador (`scripts/validar.py`) detecta deriva entre as ADRs de time e o registro (ID inexistente, nível/severidade/ajustável divergentes, prefixo errado, ajuste em regra não ajustável).
- `docs/ADRs/` continua sendo só das decisões do próprio repositório.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Gerar as ADRs só dentro de cada projeto alvo | Contexto local | Cada serviço repete o trabalho e diverge | O time quer um combinado único |
| Copiar as definições completas nas ADRs | Leitura autônoma | Duplicação e deriva do registro | Link para o checklist basta; o validador cobre a deriva |
| Uma ADR única com todas as regras | Um arquivo só | ~160 regras, difícil de revisar e de ajustar por assunto | Uma ADR por assunto escala melhor |

## Consequências

- **Ganhos:** combinados rastreáveis por ID, citáveis no review e no PR.
- **Perdas aceitas:** mudança no registro exige regenerar/atualizar as ADRs afetadas (o validador avisa).
- **Riscos:** ADR de time desatualizada em relação ao registro (o validador falha se a cópia embutida ou o índice divergirem).

## Evidência e verificação

`python scripts/validar.py` (checagem ADR de time ↔ registro) e `python -m unittest discover -s hooks -p "teste_*.py"`.

## Gatilhos de revisão

Mudança no formato do registro de regras ou decisão do time de adotar outro modelo de governança de padrões.

## Referências

- [docs/ADrsTeam/README.md](../ADrsTeam/README.md)
- [0006-adrs-e-code-review.md](0006-adrs-e-code-review.md)
