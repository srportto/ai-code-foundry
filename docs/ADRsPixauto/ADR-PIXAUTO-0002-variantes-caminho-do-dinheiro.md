# ADR-PIXAUTO-0002: Variantes e caminho do dinheiro

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry
- **Assunto/prefixo:** VAR

## Contexto

- O Pix Automático tem três variantes: direto (PSP com Conta PI própria), indireto (PSP que liquida por meio de um liquidante) e Open Finance (iniciador PSI, pela API).

## Decisão

- Cada regra declara a variante a que se aplica. Regra sem variante declarada vale para todas.

### Regras verificáveis

Em revisão, o achado cita o ID e esta ADR. Regra com `Ajustável: não` é normativa, e a de `sim` registra decisão do projeto sobre divergência ou lacuna.

| ID | Regra | Nível | Severidade | Ajustável | Variante | Vigência | Fonte normativa | Como detectar | Não é violação | Explicação |
|---|---|---|---|---|---|---|---|---|---|---|
| PXA-VAR-01 | Dois PSPs diretos não compartilham liquidante: cada um liquida na própria Conta PI. | NÃO DEVE | Crítico | não | direto | desde 2025-06-16 | Regulamento do SPI (Res. BCB 195/2022), arts. 2º, 14 e 20, parágrafo único | Mesmo liquidante em PSPs diretos diferentes, no pagador e no recebedor | Mesmo PSP direto para pagador e recebedor (cenário 3) | [ver](../01-pix-auto-documentacao-vigente/03-agendamento/direto.md#cenário-2-psps-diferentes-mesmo-liquidante) |
| PXA-VAR-02 | PSP indireto liquida por meio de um liquidante direto, na Conta PI deste, conforme o contrato entre os dois. | DEVE | Crítico | não | indireto | desde 2025-06-16 | Regulamento do SPI (Res. BCB 195/2022), art. 7º, § 2º | Ordem de pagamento de PSP indireto enviada direto ao SPI, sem liquidante | Liquidante e indireto do mesmo grupo econômico, se o contrato assim disser | [ver](../01-pix-auto-documentacao-vigente/00-referencias/variantes.md) |
| PXA-VAR-03 | No Open Finance, o PSI dá a ordem pela API e NÃO DEVE receber, guardar ou liquidar o dinheiro do cliente. | NÃO DEVE | Crítico | não | open-finance | desde 2025-06-16 | Guia do Pix Automático no Open Finance (API Pagamentos Automáticos 2.2.1), seção 2.2 | PSI com Conta PI ou com conta de passagem para o dinheiro do cliente | PSI que só inicia o consentimento e os pagamentos | [ver](../01-pix-auto-documentacao-vigente/00-referencias/variantes.md) |

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Uma regra por fluxo, sem variante | Menos linhas | Mistura regras de caminhos diferentes | Regra certa, mas a variante é necessária para julgar |

## Consequências

- Ganhos: a regra certa para cada caso.
- Perdas aceitas: mais linhas na tabela.

## Gatilhos de revisão

- Uma nova variante de participação, ou uma mudança no caminho do dinheiro.

## Referências

- [Variantes](../01-pix-auto-documentacao-vigente/00-referencias/variantes.md)
