# ADR-PIXAUTO-0011: Débito automático × Pix Automático

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry
- **Assunto/prefixo:** DEB

## Contexto

- O débito automático é regido por norma própria (Res. CMN 4.790/2020 e Res. BCB 51/2020), e não é mensagem do SPI. O art. 2º-A (Res. CMN 5.251/2025 e Res. BCB 505/2025) exige Pix Automático para PJ ou entidade não autorizada, a partir de 13/10/2025.
- Há quatro marcos: 01/01/2027 (fim da exceção de tributos e convênios em conta de depósito), 01/02/2027 e 01/07/2027 (Res. BCB 587 e 565) e 01/01/2028 (pré-pagas, Res. BCB 631).

## Decisão

- O alcance de 'PJ ou entidade não autorizada' é **INDETERMINADO** (L15). A permanência do art. 2º-A na Res. BCB 51 a partir de 01/07/2027 é **INDETERMINADA** (L17). O prazo de 01/01/2028 em conta de depósito após a revogação da 4.790 é **INDETERMINADO** (L16).

### Regras verificáveis

Em revisão, o achado cita o ID e esta ADR. Regra com `Ajustável: não` é normativa, e a de `sim` registra decisão do projeto sobre divergência ou lacuna.

| ID | Regra | Nível | Severidade | Ajustável | Variante | Vigência | Fonte normativa | Como detectar | Não é violação | Explicação |
|---|---|---|---|---|---|---|---|---|---|---|
| PXA-DEB-01 | Recebedor PJ ou entidade não autorizada pelo BCB DEVE cobrar exclusivamente por Pix Automático, e não por débito automático (art. 2º-A). O alcance da expressão é INDETERMINADO (lacuna L15). | DEVE | Crítico | sim | todas | desde 2025-10-13 | Res. CMN 5.251/2025 e Res. BCB 505/2025, art. 2º-A (lacuna L15) | Débito automático cobrado de PJ ou de entidade não autorizada, fora da exceção do § 1º | Mesma instituição depositária da destinatária (art. 2º-A, § 1º) | [ver](../01-pix-auto-documentacao-vigente/00-referencias/debito-automatico.md) |
| PXA-DEB-02 | Até 01/01/2027, tributos, convênios de serviços públicos e planos de saúde em conta de depósito PODEM usar débito automático. A partir de 01/01/2027, NÃO DEVEM (lacuna L16 sobre o prazo após 01/07/2027). | NÃO DEVE | Crítico | sim | todas | a partir de 2027-01-01 | Res. CMN 5.278/2025 e Res. BCB 544/2025 (prazo de 01/01/2027); Res. BCB 631/2026 (pré-pagas até 01/01/2028); lacuna L16 sobre o prazo após 01/07/2027 | Débito automático de tributo ou convênio em conta de depósito depois de 01/01/2027 | Mesmos recebedores em conta pré-paga até 01/01/2028 (Res. BCB 631) | [ver](../01-pix-auto-documentacao-vigente/00-referencias/debito-automatico.md) |
| PXA-DEB-03 | A partir de 01/07/2027, a Res. BCB 565 reescreve a Res. BCB 51 e exige autorização prévia e expressa para o débito automático, com recusa pela depositária só com justificativa. A permanência do art. 2º-A nessa norma é INDETERMINADA (lacuna L17). | DEVE | Crítico | sim | todas | a partir de 2027-07-01 | Res. BCB 565/2026, que reescreve a Res. BCB 51/2020, art. 3º, caput e art. 5º, § 3º (lacuna L17) | Autorização de débito automático sem ser prévia e expressa, a partir de 01/07/2027 | Débito automático anterior a 01/07/2027, pela redação da 4.790 | [ver](../01-pix-auto-documentacao-vigente/00-referencias/debito-automatico.md) |
| PXA-DEB-04 | A Res. CMN 4.790/2020 é revogada em 01/07/2027 pela Res. CMN 5.299/2026. Até essa data, a 4.790 continua a reger as contas de depósito e a conta-salário. | DEVE | Crítico | não | todas | 2025-06-16 a 2027-06-30 | Res. CMN 5.299/2026, art. 6º | Aplicação da 4.790 depois de 30/06/2027 | Aplicação da 4.790 antes de 01/07/2027 | [ver](../01-pix-auto-documentacao-vigente/00-referencias/debito-automatico.md) |

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Afirmar o alcance mais amplo do art. 2º-A | Regra simples | Pode obrigar instituição autorizada a mudar a cobrança | Ambiguidade registrada |

## Consequências

- Ganhos: a regra de convivência fica explícita.
- Perdas aceitas: três regras ficam INDETERMINADAS até a confirmação do BCB.

## Gatilhos de revisão

- Antes de 01/01/2027: conferir a 4.790 e a Res. BCB 51 na redação vigente, e a publicação de qualquer prorrogação.
- Publicação de resposta do BCB sobre L15, L16 ou L17.

## Referências

- [Débito automático](../01-pix-auto-documentacao-vigente/00-referencias/debito-automatico.md)
- [Normas: débito automático](../00-normas-gerais-vigentes/13-debito-automatico/README.md)
