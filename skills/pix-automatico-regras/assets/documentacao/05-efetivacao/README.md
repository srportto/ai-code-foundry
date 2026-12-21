---
titulo: Efetivação
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Efetivação

No dia previsto, o dinheiro sai da conta do cliente e entra na conta da empresa. É a única etapa em que o dinheiro se move.

**Vem antes:** o [agendamento](../03-agendamento/README.md), se a cobrança não foi cancelada. **Vem depois:** a devolução, se houver, em [devolução e MED](devolucao-e-med.md).

## Janelas

| Janela | Horário | O que acontece |
|---|---|---|
| Primeira | 0h às 8h | O PSP pagador envia a ordem ao SPI |
| Segunda | 18h às 21h | Nova tentativa, se a primeira falhou por saldo ou limite |

## Qual documento ler

| Se você quer saber sobre | Leia |
|---|---|
| Pagamento no direto, pelo SPI | [Direto](direto.md) |
| Pagamento no indireto, pelos liquidantes | [Indireto](indireto.md) |
| Pagamento pela API, com o PSI | [Open Finance](open-finance.md) |
| Devolução e MED | [Devolução e MED](devolucao-e-med.md) |

## Quem faz o quê

| Etapa | Quem faz | Mensagem |
|---|---|---|
| Enviar a ordem | PSP pagador | `pacs.008` |
| Validar a conta e creditar | PSP recebedor | `pacs.002` |
| Transferir entre as Contas PI | SPI | Não há mensagem própria |
| Avisar o cliente | PSP pagador | Aviso ao cliente |

## O que é igual em todas

- As janelas são as mesmas: 0h às 8h e 18h às 21h.
- Falta de saldo ou limite gera uma nova tentativa no mesmo dia, se a primeira janela falhar.
- O cliente é avisado de cada resultado, e a empresa é avisada pelo próprio PSP.

## Para manter atualizado

Veja [como atualizar a documentação](../00-referencias/como-atualizar.md). Cada documento tem a seção 17, com as mudanças anunciadas.
