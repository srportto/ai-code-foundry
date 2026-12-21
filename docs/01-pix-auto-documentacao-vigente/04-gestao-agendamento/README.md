---
titulo: Gestão do agendamento
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Gestão do agendamento

Depois que a cobrança foi agendada, o agendamento pode ser **cancelado**, pelo cliente ou pela empresa, até um prazo. Um agendamento **não é alterado**: para mudar valor ou data, a empresa cancela e cria outra cobrança.

**Vem antes:** o [agendamento](../03-agendamento/README.md). **Vem depois:** a [efetivação](../05-efetivacao/README.md), se o agendamento não for cancelado.

## Qual documento ler

| Se você quer saber sobre | Leia |
|---|---|
| Cancelamento no direto, com as mensagens `camt` | [Direto](direto.md) |
| Cancelamento no indireto, com os liquidantes | [Indireto](indireto.md) |
| Cancelamento pela API, com o PSI | [Open Finance](open-finance.md) |

## Prazos de cancelamento

| Quem cancela | Até quando | Observação |
|---|---|---|
| Cliente | 23h59 da véspera | Pelo PSP dele |
| Empresa | 22h da véspera | Depois disso, o pedido é recusado com `FBRD` |
| Empresa, nova tentativa em outro dia | 22h | Só a empresa pode cancelar |

Veja [prazos](../00-referencias/prazos.md).

## Quem pode fazer o quê

| Ação | Cliente | Empresa | Observação |
|---|---|---|---|
| Cancelar um agendamento | Sim, até 23h59 da véspera | Sim, até 22h da véspera | Quem cancela, o PSP da outra ponta avisa |
| Cancelar uma nova tentativa (`NTAG`) | Não | Sim, até 22h | O Manual de Padrões diz que o cliente não pode |
| Alterar valor ou data | Não | Não. Cancela e cria outra | A `pain.013` não pode ser alterada |
| Alterar o valor máximo | Sim | Não | Não muda o que já está agendado |

## O que é igual em todas

- O cancelamento é o mesmo pedido, com quem pediu e o prazo de cada lado.
- Quem cancela é avisado pelo próprio PSP, e a empresa é avisada pelo PSP dela.
- A resposta tem o prazo de 12 horas.

## Para manter atualizado

Veja [como atualizar a documentação](../00-referencias/como-atualizar.md). Cada documento tem a seção 17, com as mudanças anunciadas.
