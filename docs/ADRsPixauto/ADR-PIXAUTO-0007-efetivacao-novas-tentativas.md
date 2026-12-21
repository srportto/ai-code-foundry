# ADR-PIXAUTO-0007: Efetivação e novas tentativas

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry
- **Assunto/prefixo:** EFT

## Contexto

- A efetivação ocorre nas janelas de 0h às 8h e de 18h às 21h, no canal secundário. Há análise de fraude que pode adiar a ordem.

## Decisão

- A efetivação segue as janelas da IN 513, art. 7º. A análise de fraude de 30 e 60 minutos (Manual de Tempos 7.0, seção 2) é aplicada ao Pix Automático por interpretação (lacuna L3).

### Regras verificáveis

Em revisão, o achado cita o ID e esta ADR. Regra com `Ajustável: não` é normativa, e a de `sim` registra decisão do projeto sobre divergência ou lacuna.

| ID | Regra | Nível | Severidade | Ajustável | Variante | Vigência | Fonte normativa | Como detectar | Não é violação | Explicação |
|---|---|---|---|---|---|---|---|---|---|---|
| PXA-EFT-01 | PSP do pagador NÃO DEVE efetivar a cobrança fora das janelas de 0h às 8h e de 18h às 21h. | NÃO DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 7º, §§ 1º e 4º | Liquidação ou débito registrado fora das duas janelas | Análise de fraude que atrasa a ordem dentro da janela (ver PXA-EFT-05) | [ver](../01-pix-auto-documentacao-vigente/05-efetivacao/direto.md#4-regras-de-tempo) |
| PXA-EFT-02 | PSP do pagador DEVE verificar o saldo e o limite diário na efetivação. Falta de saldo gera AM04 ou AB10 na tentativa. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 512/2024, arts. 9º a 12; Catálogo do SPI 5.13.2, código AM04 | Pagamento sem checagem de saldo ou de limite diário | Pagamento que cabe no limite do dia em que é feito, mesmo que o agendamento tenha sido em outro dia | [ver](../01-pix-auto-documentacao-vigente/05-efetivacao/direto.md#7-validações) |
| PXA-EFT-03 | PSP do pagador DEVE liquidar a ordem no canal secundário em até 45 minutos. Passado esse prazo, o SPI rejeita. | DEVE | Crítico | não | todas | desde 2025-06-16 | Manual de Tempos 7.0, 1.2 | Liquidação depois de 45 minutos sem rejeição registrada | Ordem rejeitada pelo SPI por prazo, que é o resultado esperado | [ver](../01-pix-auto-documentacao-vigente/05-efetivacao/direto.md#4-regras-de-tempo) |
| PXA-EFT-04 | PSP do pagador DEVERIA informar ao BCB, em até 30 dias após a liquidação, o pagamento liquidado fora do SPI (trck.002). | DEVERIA | Importante | não | todas | desde 2025-06-16 | Manual de Tempos 7.0, 1.4 | Pagamento fora do SPI sem trck.002 depois de 30 dias | Pagamento dentro do SPI, que não usa trck.002 | [ver](../01-pix-auto-documentacao-vigente/05-efetivacao/direto.md#4-regras-de-tempo) |
| PXA-EFT-05 | Com suspeita de fraude, o PSP do pagador DEVERIA concluir a análise em 30 minutos (dias úteis, 8h às 20h) ou 60 minutos (demais horários), avisar o cliente e oferecer o cancelamento durante a análise. | DEVERIA | Importante | sim | todas | desde 2026-12-20 | Manual de Tempos 7.0, seção 2, aplicado ao Pix Automático por interpretação (lacuna L3) | Análise que passa do prazo sem aviso ao cliente | Análise dentro do prazo, ainda que o efeito sobre o fim da janela siga em aberto | [ver](../01-pix-auto-documentacao-vigente/05-efetivacao/direto.md#15-interpretações-e-dúvidas-em-aberto) |

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Efetivar fora das janelas | Mais chances de pagamento | Contraria a norma | Janelas são obrigatórias |

## Consequências

- Ganhos: a regra de janela é verificável.
- Perdas aceitas: o efeito da análise sobre o fim da janela segue em aberto.

## Gatilhos de revisão

- Nova versão do Manual de Tempos, na seção 2.

## Referências

- [Efetivação, direto](../01-pix-auto-documentacao-vigente/05-efetivacao/direto.md)
