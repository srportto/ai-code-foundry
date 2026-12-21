---
titulo: Gestão da autorização
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Gestão da autorização

Depois de confirmada, a autorização pode ser **alterada** ou **cancelada**. Quem muda pode ser o cliente, a empresa ou o próprio PSP. Cancelar a autorização derruba os agendamentos que ainda não foram liquidados.

**Vem antes:** a [autorização](../01-autorizacao/README.md). **Vem depois:** a [gestão do agendamento](../04-gestao-agendamento/README.md), se houver cancelamento de uma cobrança específica.

## Qual documento ler

| Se você quer saber sobre | Leia |
|---|---|
| Autorização no direto, com as mensagens do SPI | [Direto](direto.md) |
| Autorização no indireto, com os liquidantes | [Indireto](indireto.md) |
| Revogação e edição pela API | [Open Finance](open-finance.md) |

## Quem pode fazer o quê

| Ação | Cliente | Empresa | PSP | Observação |
|---|---|---|---|---|
| Cancelar a autorização | Sim | Sim | Sim, em casos previstos | Cancela os agendamentos seguintes |
| Alterar o valor máximo | Sim | Não | Não | Vale para os agendamentos futuros |
| Alterar a linha de crédito | Sim | Não | Não | Vale para os agendamentos futuros |
| Alterar a validade | Não | Sim, no Open Finance | Não | Só no Open Finance, pela API |
| Alterar a location do QR Code ou o nome do devedor | Não | Sim, antes ou depois de autorizada | Não | Só no direto e no indireto |

## Os quatro casos de cancelamento

| Origem | Quando acontece | Mensagem | Prazo para os agendamentos |
|---|---|---|---|
| Cliente | O cliente pede no PSP dele | `pain.011` (`SLDB`) | A partir do dia seguinte |
| Empresa | A empresa pede no PSP dela | `pain.011` (`SLCR`) | A partir do dia seguinte, até 22h. Entre 22h e 23h59, o do dia seguinte segue |
| PSP recebedor | Pedido pendente que não teve resposta, ou que foi confirmado por outra jornada | `pain.011` (`NRES`, `PCFD`, `ERSL`) | Não há agendamentos ainda |
| PSP pagador | Fraude, ordem judicial, conta encerrada ou falecimento | `pain.011` (`FRUD`, `SJUD`, `ACCL`, `CPCL`, `DCSD`) | A partir do dia seguinte |

Essa divisão em quatro origens é nossa leitura dos códigos de motivo do `pain.011`. Veja [direto, seção 15](direto.md#15-interpretações-e-dúvidas-em-aberto).

## O que é igual em todas

- O cliente vê as autorizações ativas e pode cancelar cada uma.
- Ao cancelar, o cliente é avisado. Ao mudar o valor máximo, é avisado de que a mudança vale só para os próximos agendamentos.
- O valor máximo e a linha de crédito podem ser mudados pelo cliente, e não pela empresa.

## Para manter atualizado

Veja [como atualizar a documentação](../00-referencias/como-atualizar.md). Cada documento tem a seção 17, com as mudanças anunciadas.
