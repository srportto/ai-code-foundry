# ADR-PIXAUTO-0006: Gestão do agendamento

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry
- **Assunto/prefixo:** GAG

## Contexto

- O cliente pode cancelar um agendamento até 23h59 da véspera. A empresa pode cancelar até 22h. Depois, o pagamento segue.

## Decisão

- Os prazos da IN 513 valem. A possibilidade de o cliente cancelar uma NTAG é **divergência D2**, e a resposta é **INDETERMINADO** até a confirmação do BCB. Não se afirma nenhum dos dois lados.

### Regras verificáveis

Em revisão, o achado cita o ID e esta ADR. Regra com `Ajustável: não` é normativa, e a de `sim` registra decisão do projeto sobre divergência ou lacuna.

| ID | Regra | Nível | Severidade | Ajustável | Variante | Vigência | Fonte normativa | Como detectar | Não é violação | Explicação |
|---|---|---|---|---|---|---|---|---|---|---|
| PXA-GAG-01 | Cliente pode cancelar um agendamento até 23h59 da véspera. Depois disso, o pagamento segue. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 8º, I | Cancelamento aceito depois de 23h59 da véspera | Cancelamento feito dentro do prazo, mesmo com o pagamento já pedido pelo PSP | [ver](../01-pix-auto-documentacao-vigente/04-gestao-agendamento/direto.md#4-regras-de-tempo) |
| PXA-GAG-02 | PSP do recebedor DEVE enviar o pedido de cancelamento da empresa ao PSP do pagador até as 22h da véspera. Depois disso, o PSP do pagador recusa com FBRD. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 8º, II; código FBRD do Catálogo do SPI 5.13.2 | Cancelamento da empresa aceito depois das 22h da véspera | Pedido feito até 22h, mesmo que chegue depois (o prazo vale para a chegada ao PSP do pagador) | [ver](../01-pix-auto-documentacao-vigente/04-gestao-agendamento/direto.md#4-regras-de-tempo) |
| PXA-GAG-03 | NTAG cancelada pelo cliente: a norma é divergente. Pelo art. 8º, I, da IN 513, o cancelamento é obrigatório até 23h59; pelo Manual de Padrões 2.11.0, o cliente não pode cancelar NTAG. Valor em aberto: INDETERMINADO até confirmação do BCB. | NÃO DEVE | Crítico | sim | todas | desde 2025-06-16 | Manual de Padrões 2.11.0, Anexo IV, 3.3.7, contra IN BCB 513/2024, art. 8º, I (divergência D2) | Cancelamento de NTAG pelo cliente aceito, ou recusado sem o código correto | Cancelamento de agendamento que não é NTAG (ver PXA-GAG-01) | [ver](../01-pix-auto-documentacao-vigente/00-referencias/divergencias-e-lacunas.md) |
| PXA-GAG-04 | PSP do pagador DEVERIA responder ao cancelamento (camt.055) em 12 horas. Passado esse prazo, vale como cancelado. | DEVERIA | Importante | não | todas | desde 2025-06-16 | Manual de Tempos 7.0, 3.4 | Resposta a camt.055 depois de 12 horas | Cancelamento já concluído antes da resposta | [ver](../01-pix-auto-documentacao-vigente/04-gestao-agendamento/direto.md#4-regras-de-tempo) |

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Permitir sempre o cancelamento de NTAG | Atende o cliente | Pode contrariar o Manual de Padrões | Divergência em aberto |

## Consequências

- Ganhos: a incerteza fica registrada e rastreável.
- Perdas aceitas: a regra PXA-GAG-03 fica INDETERMINADA até a resposta do BCB.

## Gatilhos de revisão

- Resposta do BCB sobre D2.
- Nova versão do Manual de Padrões.

## Referências

- [Gestão do agendamento, direto](../01-pix-auto-documentacao-vigente/04-gestao-agendamento/direto.md)
