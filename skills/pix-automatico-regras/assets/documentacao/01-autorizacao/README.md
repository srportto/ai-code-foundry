---
titulo: Autorização
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Autorização

O cliente autoriza a empresa a cobrar por Pix Automático. A autorização é a **recorrência confirmada**: sem ela, nenhum agendamento pode começar.

**Vem antes:** nada. É o primeiro passo. **Vem depois:** o [agendamento](../03-agendamento/README.md) de cada cobrança, e a [gestão da autorização](../02-gestao-autorizacao/README.md), se houver cancelamento ou alteração.

## Qual documento ler

| Se você quer saber sobre | Leia |
|---|---|
| A jornada em que o cliente vê o pedido no app | [Jornada 1](direto-jornada-01.md) |
| A jornada em que o cliente lê um QR Code | [Jornada 2](direto-jornada-02.md) |
| A jornada em que o cliente paga e autoriza juntos | [Jornada 3](direto-jornada-03.md) |
| A jornada em que o cliente paga e recebe uma proposta | [Jornada 4](direto-jornada-04.md) |
| O caso em que há liquidantes no caminho | [Indireto](indireto.md) |
| O consentimento pela API | [Open Finance](open-finance.md) |

## Comparação das jornadas

| Jornada | Como o cliente chega | Pagamento junto? | Quando a autorização fica pronta | Quando usar |
|---|---|---|---|---|
| 1 | Pedido enviado pelo PSP da empresa, no app do cliente | Não | Depois da confirmação do cliente | A empresa quer autorizar antes de qualquer cobrança |
| 2 | QR Code com os dados da recorrência, lido no app do cliente | Não | Depois da confirmação do cliente | A empresa quer usar um canal fora do Pix, como um site ou uma fatura |
| 3 | QR Code com a primeira cobrança e a recorrência | Sim | Depois do pagamento liquidado | A empresa quer cobrar já na primeira vez |
| 4 | QR Code com a cobrança, e a proposta depois do pagamento | Sim | Depois do aceite | A empresa quer a autorização depois do pagamento, sem pressionar o cliente antes |
| Open Finance | Consentimento criado pela API, confirmado no PSP do cliente | Não | Quando o consentimento fica `AUTHORISED` | A empresa usa um PSI |

## Pontos fortes e limitações

| Jornada | Pontos fortes | Limitações |
|---|---|---|
| 1 | Autorização explícita, antes de qualquer cobrança | Depende de o cliente ver o pedido no app |
| 2 | Funciona fora do ecossistema Pix | O QR Code expira, e a empresa precisa gerar outro |
| 3 | Já traz a primeira cobrança paga | Se o pagamento falha, a autorização não sai |
| 4 | O cliente só recebe a proposta depois de pagar | Se recusar, a empresa cobra por outro meio |
| Open Finance | Consentimento padronizado pela API | Exige um PSI e a API do Open Finance |

## O que é igual em todas

- O cliente confirma no PSP dele, e o PSP do pagador é quem guarda a conta.
- Prazo de 30 dias para responder, ou menos se a empresa definir.
- Valor máximo definido pelo cliente, com piso da empresa, se houver.
- Os mesmos tipos de conta, e as mesmas recusas básicas.

## Para manter atualizado

Veja [como atualizar a documentação](../00-referencias/como-atualizar.md). Cada documento tem a seção 17, com as mudanças anunciadas.
