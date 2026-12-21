# ADR-PIXAUTO-0004: Gestão da autorização

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry
- **Assunto/prefixo:** GAU

## Contexto

- Depois de confirmada, a autorização pode ser cancelada pelo cliente ou pela empresa. O cancelamento derruba agendamentos futuros conforme o horário.

## Decisão

- O cancelamento até 22h derruba os agendamentos a partir do dia seguinte. Entre 22h e 23h59, mantém o do dia seguinte (IN BCB 513, art. 9º).

### Regras verificáveis

Em revisão, o achado cita o ID e esta ADR. Regra com `Ajustável: não` é normativa, e a de `sim` registra decisão do projeto sobre divergência ou lacuna.

| ID | Regra | Nível | Severidade | Ajustável | Variante | Vigência | Fonte normativa | Como detectar | Não é violação | Explicação |
|---|---|---|---|---|---|---|---|---|---|---|
| PXA-GAU-01 | Cancelamento da autorização pelo cliente DEVE derrubar os agendamentos a partir do dia seguinte. O agendamento do próprio dia segue. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 9º, § 1º | Agendamento de data futura mantido depois do cancelamento pelo cliente | Agendamento do próprio dia do cancelamento, que segue | [ver](../01-pix-auto-documentacao-vigente/02-gestao-autorizacao/direto.md#4-regras-de-tempo) |
| PXA-GAU-02 | Cancelamento da recorrência pela empresa, feito até as 22h, DEVE derrubar os agendamentos a partir do dia seguinte. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 9º, § 2º | Agendamento a partir do dia seguinte mantido após cancelamento até 22h | Cancelamento feito depois das 22h (ver PXA-GAU-03) | [ver](../01-pix-auto-documentacao-vigente/02-gestao-autorizacao/direto.md#4-regras-de-tempo) |
| PXA-GAU-03 | Cancelamento da recorrência pela empresa entre 22h e 23h59 DEVE manter também o agendamento do dia seguinte. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 9º, § 3º | Agendamento do dia seguinte cancelado nessa janela | Cancelamento até 22h (ver PXA-GAU-02) | [ver](../01-pix-auto-documentacao-vigente/02-gestao-autorizacao/direto.md#4-regras-de-tempo) |
| PXA-GAU-04 | PSP que recebe o cancelamento DEVE checar quem pediu e a qual PSP a autorização pertence, e recusar com AP10 ou AP11 se não conferir. | DEVE | Crítico | não | todas | desde 2025-06-16 | Catálogo do SPI 5.13.2, códigos AP10 e AP11 | Cancelamento aceito de quem não é parte da autorização | Cancelamento pedido pelo próprio titular | [ver](../01-pix-auto-documentacao-vigente/02-gestao-autorizacao/direto.md#7-validações) |

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Cancelamento imediato de todos os agendamentos | Simples | Contraria o art. 9º | A norma define o corte |

## Consequências

- Ganhos: regra por horário, sem ambiguidade.
- Perdas aceitas: o cliente pode ver o agendamento do dia seguinte cancelado de manhã.

## Gatilhos de revisão

- Reclamação recorrente sobre o corte das 22h.

## Referências

- [Gestão da autorização, direto](../01-pix-auto-documentacao-vigente/02-gestao-autorizacao/direto.md)
