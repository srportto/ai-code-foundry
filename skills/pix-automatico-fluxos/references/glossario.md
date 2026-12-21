# Glossário

Quando ler: ao encontrar um termo, uma sigla, um código de mensagem ou um subfluxo que não está claro na resposta.

Os termos vêm de [01-entidades-e-fluxos](../../pix-automatico-regras/assets/documentacao/01-entidades-e-fluxos.md),
[mensagens-e-campos](../../pix-automatico-regras/assets/documentacao/00-referencias/mensagens-e-campos.md) e
[codigos-de-erro](../../pix-automatico-regras/assets/documentacao/00-referencias/codigos-de-erro.md).

## Sumário

- Entidades e siglas do BCB
- Papéis nos fluxos
- Mensagens
- Subfluxos
- Campos e códigos
- Marcadores de dúvida (D e L)

## Entidades e siglas do BCB

| Termo | O que é |
|---|---|
| **SPI** | Sistema de Pagamentos Instantâneos. Transfere o dinheiro entre as Contas PI |
| **ICOM** | Interface de Comunicação do SPI. Transporta as mensagens entre os PSPs |
| **DICT** | Diretório de Identificadores de Contas Transacionais. Guarda as chaves Pix e apoia a contestação de fraudes |
| **Conta PI** | Conta de um participante direto no SPI, usada para liquidar |
| **PSP** | Prestador de serviços de pagamento: o banco ou a instituição de pagamento onde fica a conta |

## Papéis nos fluxos

| Termo | Papel |
|---|---|
| **Cliente pagador** | Paga o Pix e autoriza o Pix Automático. Nas normas: usuário pagador |
| **Empresa** | Cobra e recebe. No Pix Automático, precisa ser pessoa jurídica. Nas normas: usuário recebedor |
| **Devedor** | Responde pela dívida. Pode não ser quem paga (ex.: o pai paga a faculdade da filha, que é a devedora) |
| **PSP do pagador** | Guarda a autorização, agenda e envia a ordem de pagamento |
| **PSP do recebedor** | Cria a recorrência e as cobranças a pedido da empresa |
| **Liquidante** | Participante direto que liquida em nome de um PSP indireto. O indireto tem um só liquidante por vez |
| **PSI** | Iniciador de pagamento no Open Finance. Pede a autorização e envia as cobranças pela API. Não guarda o dinheiro |

## Mensagens

| Mensagem | O que é |
|---|---|
| `pain.009` | Pedido de autorização |
| `pain.012` | Resposta da autorização (aceite ou recusa) |
| `pain.011` | Cancelamento da autorização |
| `pain.013` | Instrução de pagamento, ou agendamento de cada cobrança |
| `pain.014` | Resposta ao agendamento (aceite ou recusa) |
| `camt.055` | Cancelamento de agendamento |
| `camt.029` | Resposta ao cancelamento |
| `pacs.008` | Ordem de pagamento na efetivação, com as regras próprias do Pix Automático |
| `pacs.002` | Resposta do pagamento (aceite ou recusa) |
| `pacs.004` | Devolução de pagamento já liquidado. No Pix Automático, é o caso do golpe (`FR01`). Na cobrança indevida, o reembolso é por `pacs.008` com `REFU` |

No Open Finance, a API substitui as mensagens `pain` e `camt`. Ver a seção 10 de `03-agendamento/direto.md`.

## Subfluxos

| Código | O que é | Regra principal |
|---|---|---|
| **AGND** | Cobrança enviada na data agendada | Vencimento e data vêm da `pain.013` (exceto no Open Finance) |
| **NTAG** | Nova tentativa em outra data, quando a primeira falhou | Até 7 dias corridos após a data prevista original, em no máximo 3 datas (`PXA-AGD-05`) |
| **RIFL** | Reenvio no mesmo dia da cobrança recusada | O PSP do recebedor envia até as 21h do dia previsto (`PXA-AGD-07`). No Open Finance, o limite é 12h (`POST .../retry`) |

## Campos e códigos

| Termo | Significado |
|---|---|
| **E2E** (`EndToEndId`) | Identificador da transação de ponta a ponta. No Open Finance, quem gera é o PSI |
| **txid** | Identificador da cobrança. Não é usado no Open Finance |
| `formaDeIniciacao` | Como o pagamento foi iniciado. No Pix Automático é `AUTO`. No Pix na hora, outros valores (`QRDN`, `QRES`, `DICT`, `MANU`) |
| `tipoPrioridadePagamento` | Prioridade do pagamento. `PAGAGD` no Pix Automático e no Pix Agendado. `PAGPRI` no Pix na hora |
| **SA01** | Código de recusa usado para conta-salário até 30/06/2027 (`PXA-CTA-02`) |
| **BE08** | Código de devolução por falha operacional, na `pacs.004`. Caminho do Pix Automático em aberto (D13) |
| **FR01** | Código de devolução por fundada suspeita de fraude, na `pacs.004` (MED de golpe) |
| **MED** | Mecanismo Especial de Devolução. Pode ser usado em até 80 dias |

## Marcadores de dúvida (D e L)

| Marcador | Significado | O que fazer |
|---|---|---|
| **D** (divergência) | Duas fontes dizem coisas diferentes | Diga as duas fontes e marque INDETERMINADO se a regra for ajustável |
| **L** (lacuna) | A norma não diz o que acontece | Diga que a norma é silente e cite a lacuna. Não invente |

As divergências e lacunas estão em [divergencias-e-lacunas](../../pix-automatico-regras/assets/documentacao/00-referencias/divergencias-e-lacunas.md).
