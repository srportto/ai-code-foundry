# ADR-0011: Conhecimento do Pix Automático embutido no plugin

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry

## Contexto

O plugin distribui só `skills/` e `agents/`, e o Devin CLI não expõe `docs/` ao agente do projeto alvo. A documentação do Pix Automático (`docs/01-pix-auto-documentacao-vigente`), as normas, os books do SPI e o material do NotebookLM ficam no repositório, mas o revisor e as skills de um projeto que instala o plugin não os alcançariam. O problema já foi resolvido para as ADRs de time pela [ADR-0010](0010-adrs-de-time-embutidas-no-review.md).

Além disso, as respostas sobre Pix Automático dependem de datas: uma regra publicada pode ainda não valer, e uma regra que já valia pode ter sido revogada. Sem data de referência, a resposta pode misturar o que foi publicado com o que está valendo.

## Decisão

- **Fonte única em `docs/`.** A documentação e as ADRs Pix Automático (`docs/ADRsPixauto`) são editadas ali. Uma cópia é gerada por `scripts/sincronizar_pixauto.py` em `skills/pix-automatico-regras/assets/`, e o `validar.py` exige que ela seja idêntica à geração em memória.
- **Uma só cópia, na skill de regras.** As skills `pix-automatico-fluxos` e `pix-automatico-comparativo` leem essa cópia por caminho relativo.
- **Três skills por modo de uso.** `pix-automatico-regras` julga, `pix-automatico-fluxos` explica e `pix-automatico-comparativo` compara produtos. A divisão é por modo, e não por assunto, para que os gatilhos não disputem a mesma pergunta.
- **Regras verificáveis `PXA-*`.** As regras ficam em tabelas das ADRs `ADR-PIXAUTO-NNNN`, com vigência por regra e data de referência. Interpretações e divergências são marcadas com `Ajustável: sim` e podem ficar INDETERMINADAS.
- **Desenhos só em Mermaid.** Os `.drawio` e os `.svg` foram removidos, com aprovação do mantenedor, e os desenhos viraram blocos Mermaid nos próprios documentos.
- **Agent somente leitura.** `validador-pix-automatico` tem `read`, `grep` e `glob`, e dá veredicto CONFORME, NÃO CONFORME ou INDETERMINADO.
- **Validação no `validar.py`.** Cópia idêntica, ausência de binários e de cópias irmãs, anatomia `PXA`, vigência agendada, checklist igual às regras críticas e avisos de revisão vencida.

Detalhes em [openspec/changes/pix-automatico-skills](../../openspec/changes/pix-automatico-skills/proposal.md).

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Apontar as skills para `docs/` | Uma cópia só, sem sincronização | Não funciona fora do repositório | O plugin não distribui `docs/` (ADR-0010) |
| Mover a documentação para dentro da skill | Tudo num lugar | Mistura material de manutenção (PDF, book) com o pacote distribuído | Peso e divisão de responsabilidades |
| Uma skill com três modos | Um gatilho só | Descrição de 1024 caracteres não cobre três gatilhos | Ver a decisão de três skills por modo |
| Só `docs/`, com link para o BCB | Sem duplicação | O agent não lê o que não está no projeto alvo | Requisito de uso em qualquer projeto |

## Consequências

- **Ganhos:** o conhecimento regulatório chega a qualquer projeto que instala o plugin, com rastreabilidade até a norma, e as respostas dependem de data explícita.
- **Perdas aceitas:** o repositório carrega cerca de 60 MB de binários (PDF e planilhas) em `docs/`. A cópia embutida é regenerada a cada mudança, e a conferência das normas continua humana.
- **Riscos e dependências novas:** o Devin CLI precisa resolver links relativos entre skills (`../pix-automatico-regras/assets/`). Esse ponto fica para o teste de fumaça, como já listado em `docs/devin-compat.md`.
- **Complexidade operacional:** rodar `scripts/sincronizar_pixauto.py` e `scripts/validar.py` a cada atualização de norma, book ou ADR.

## Gatilhos de revisão

- O repositório passar de 100 MB de binários em `docs/`. Nesse caso, avaliar Git LFS para os PDFs e as planilhas.
- Antes de 01/01/2027, conferir a Res. CMN 4.790 e a Res. BCB 51 na redação vigente, e qualquer prorrogação do prazo de tributos e convênios (lacunas L16 e L17 do débito automático).
- O Devin CLI passar a expor `docs/` ao agente do projeto alvo. Nesse caso, a cópia embutida pode ser descontinuada.

## Referências

- [ADR-0010](0010-adrs-de-time-embutidas-no-review.md), que embutiu as ADRs de time pelo mesmo motivo.
- [ADR-0006](0006-adrs-e-code-review.md), sobre ADRs e code review guiado por ADR.
- [ADRs do Pix Automático](../ADRsPixauto/README.md).
- [Como atualizar a documentação](../01-pix-auto-documentacao-vigente/00-referencias/como-atualizar.md).
