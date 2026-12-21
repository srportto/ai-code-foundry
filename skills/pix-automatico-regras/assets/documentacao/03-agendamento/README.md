---
titulo: Agendamento
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Agendamento

A empresa pede uma cobrança. O PSP do cliente compara com a autorização e agenda, ou recusa. O cliente não confirma nada, e nenhum dinheiro se move.

**Vem antes:** a autorização confirmada. **Vem depois:** a gestão do agendamento, se houver cancelamento, e a efetivação, no dia previsto.

## Qual documento ler

| Documento | Use quando |
|---|---|
| [Direto](direto.md) | Os dois PSPs se conectam ao BCB. **Comece por ele**: traz as regras completas |
| [Indireto](indireto.md) | Pelo menos um PSP depende de um liquidante |
| [Open Finance](open-finance.md) | Um iniciador (PSI) envia as cobranças por API |

Pagador e recebedor podem estar em variantes diferentes. Leia o documento do lado que você atende.

## O que muda entre as variantes

| Tema | Direto | Indireto | Open Finance |
|---|---|---|---|
| Quem pede | PSP do recebedor | PSP do recebedor, pelo liquidante | PSI |
| Como | `pain.013` | `pain.013`, enviada pelo liquidante | `POST /pix/recurring-payments` |
| Resposta | `pain.014` | `pain.014`, repassada | Resposta da API, webhook e consulta |
| Nova tentativa no mesmo dia | Até as 21h | Até as 21h | Até as **12h** |
| Nova tentativa em outro dia | 3 datas, em 7 dias | 3 datas, em 7 dias | 3 datas, em 7 dias, ou **5 se for semanal** |
| Data que não existe no mês | Definida no contrato | Definida no contrato | Dia **seguinte** |
| Clientes no mesmo PSP | Interno | Interno | Continua pela API |

A comparação completa, com o Pix comum, está na seção 10 de cada documento.

## O que é igual em todas

- Pedido de **10 a 2 dias** antes da data prevista.
- **2 horas** para o PSP do cliente agendar.
- **1 cobrança** por ciclo.
- O valor máximo do cliente é verificado no agendamento. O saldo e o limite diário, só no dia do pagamento.
- O aviso de agendamento feito é o único que o cliente pode desligar.

## Subfluxos

| Subfluxo | O que é | Direto | Indireto | Open Finance |
|---|---|---|---|---|
| Primeira cobrança | A cobrança normal do ciclo | [`AGND`](direto.md#agnd-e-ntag) | [`AGND`](indireto.md#agnd-e-ntag) | [Pagamento original](open-finance.md#primeira-cobrança) |
| Nova tentativa no mesmo dia | Depois que a ordem falhou e o E2E não serve mais | [`RIFL`](direto.md#rifl) | [`RIFL`](indireto.md#rifl) | [Intradia](open-finance.md#nova-tentativa-no-mesmo-dia) |
| Nova tentativa em outro dia | Depois que o dia acabou sem pagamento, se a autorização permitir | [`NTAG`](direto.md#agnd-e-ntag) | [`NTAG`](indireto.md#agnd-e-ntag) | [Extradia](open-finance.md#nova-tentativa-em-outro-dia) |
| Clientes no mesmo PSP | Sem mensagens entre PSPs | [Interno](direto.md#quando-os-dois-clientes-são-do-mesmo-psp) | [Interno](indireto.md#quando-os-dois-clientes-são-do-mesmo-psp) | [Pela API](open-finance.md#cenário-3-mesmo-psp-mesmo-liquidante) |

## Como manter atualizado

Revise primeiro o [direto](direto.md#17-como-manter-este-documento-atualizado), depois os outros dois e, por fim, as tabelas desta página. O passo a passo está em [como atualizar](../00-referencias/como-atualizar.md).
