# ADR-PIXAUTO-0009: Limites, prazos, tipos de conta

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry
- **Assunto/prefixo:** LIM, CTA

## Contexto

- Limites de valor, de quantidade e tipos de conta aceitos ficam em referências comuns. A conta-salário muda a partir de 01/07/2027 pela Res. BCB 587.

## Decisão

- O valor máximo começa desligado. O limite diário é verificado na efetivação. A conta-salário é recusada até 30/06/2027 (SA01), e a partir de 01/07/2027 só pode pagar por Pix Automático.

### Regras verificáveis

Em revisão, o achado cita o ID e esta ADR. Regra com `Ajustável: não` é normativa, e a de `sim` registra decisão do projeto sobre divergência ou lacuna.

| ID | Regra | Nível | Severidade | Ajustável | Variante | Vigência | Fonte normativa | Como detectar | Não é violação | Explicação |
|---|---|---|---|---|---|---|---|---|---|---|
| PXA-LIM-01 | PSP do pagador DEVE verificar o limite diário do dia em que o pagamento é feito, e não o do dia do agendamento. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 512/2024, arts. 9º a 12 | Limite diário checado no dia do agendamento | Agendamento em um dia e pagamento em outro, com o limite do dia do pagamento | [ver](../01-pix-auto-documentacao-vigente/00-referencias/limites.md#limites-de-valor) |
| PXA-LIM-02 | O valor máximo começa desligado e só vale para agendamentos futuros. O PSP DEVE tratar como sem limite até o cliente ligá-lo. | DEVE | Crítico | não | todas | desde 2025-06-16 | Requisitos Mínimos para a Experiência do Usuário 7.3, itens 28 a 31 | Recusa por valor máximo que o cliente não ligou | Valor máximo ligado: aí vale a regra de PXA-AGD-03 | [ver](../01-pix-auto-documentacao-vigente/00-referencias/limites.md#valor-máximo) |
| PXA-LIM-03 | PSP do pagador DEVERIA responder ao pedido de aumento do limite diário em até 8 horas. | DEVERIA | Importante | não | todas | desde 2025-06-16 | IN BCB 512/2024, art. 12, § 2º | Pedido de aumento sem resposta em 8 horas | Redução do limite, que é imediata e não tem prazo de resposta | [ver](../01-pix-auto-documentacao-vigente/00-referencias/limites.md#limite-diário) |
| PXA-LIM-04 | Não DEVE haver mais de uma cobrança por ciclo (sem contar RIFL e NTAG). A recusa do agendamento é a consequência. | NÃO DEVE | Crítico | não | todas | desde 2025-06-16 | Manual de Padrões 2.11.0, Anexo IV, 4.3.1 | Segunda cobrança agendada no mesmo ciclo | RIFL ou NTAG no mesmo ciclo | [ver](../01-pix-auto-documentacao-vigente/00-referencias/limites.md#limites-de-quantidade) |
| PXA-LIM-05 | Uma pain.013 NÃO DEVE conter mais de 500 cobranças. | NÃO DEVE | Crítico | não | todas | desde 2025-06-16 | Catálogo do SPI 5.13.2, pain.013 | Arquivo ou mensagem com 501 ou mais cobranças | Mensagens em lote dentro do limite | [ver](../01-pix-auto-documentacao-vigente/00-referencias/limites.md#limites-de-quantidade) |
| PXA-CTA-01 | O recebedor DEVE ser empresa, com CNPJ ativo há pelo menos 6 meses e sem indícios de fraude. | DEVE | Crítico | sim | todas | desde 2025-06-16 | Regulamento do Pix (Res. BCB 1/2020), art. 11-T, § 1º (divergência D6) | Recebedor pessoa física, ou CNPJ com menos de 6 meses | Empresa com CNPJ antigo, mas sob suspeita de fraude: não é o caso | [ver](../01-pix-auto-documentacao-vigente/00-referencias/tipos-de-conta.md#quais-contas-servem) |
| PXA-CTA-02 | Até 30/06/2027, PSP do pagador NÃO DEVE autorizar débito de conta-salário: a autorização é recusada com SA01. | NÃO DEVE | Crítico | não | todas | 2025-06-16 a 2027-06-30 | Catálogo do SPI 5.13.2, pain.012, código SA01 | Autorização aceita para conta de salário | Conta de poupança, corrente ou pagamento (aceitas) | [ver](../01-pix-auto-documentacao-vigente/00-referencias/tipos-de-conta.md#quais-contas-servem) |
| PXA-CTA-03 | A partir de 01/07/2027, a conta-salário só PODE pagar por Pix Automático, e NÃO DEVE receber outros Pix (exceto os enviados pelo Tesouro Nacional e as devoluções). | NÃO DEVE | Crítico | não | todas | a partir de 2027-07-01 | Res. BCB 587/2026, art. 3º, alínea f, do Regulamento do Pix | Conta-salário recebendo Pix que não seja do Tesouro nem devolução | Pix Automático pago por conta-salário, que passa a ser permitido | [ver](../01-pix-auto-documentacao-vigente/00-referencias/tipos-de-conta.md#mudanças-já-anunciadas) |
| PXA-CTA-04 | Número da conta: até 20 dígitos, com dígito verificador. Agência: até 4 dígitos, sem dígito verificador. Letra vira 0. | DEVE | Crítico | não | todas | desde 2025-06-16 | Catálogo do SPI 5.13.2, campos de conta da pain.013 e pacs.008 | Número com mais de 20 dígitos, ou agência com dígito verificador | Conta sem agência, em que o campo de agência fica vazio | [ver](../01-pix-auto-documentacao-vigente/00-referencias/tipos-de-conta.md#como-preencher) |

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Manter a conta-salário fora em todo o período | Mais simples | Ignora a Res. BCB 587 a partir de 2027 | Regra com vigência explícita |

## Consequências

- Ganhos: vigência explícita por regra.
- Perdas aceitas: a regra futura depende da agenda.

## Gatilhos de revisão

- Confirmação do efeito da Res. BCB 587 na conta-salário (lacuna L18).

## Referências

- [Limites](../01-pix-auto-documentacao-vigente/00-referencias/limites.md)
- [Tipos de conta](../01-pix-auto-documentacao-vigente/00-referencias/tipos-de-conta.md)
