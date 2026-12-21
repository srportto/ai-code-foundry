---
titulo: Prazos
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Prazos

**Usado em:** [01-autorizacao/direto-jornada-01.md](../01-autorizacao/direto-jornada-01.md), [01-autorizacao/direto-jornada-02.md](../01-autorizacao/direto-jornada-02.md), [01-autorizacao/direto-jornada-03.md](../01-autorizacao/direto-jornada-03.md), [01-autorizacao/direto-jornada-04.md](../01-autorizacao/direto-jornada-04.md), [02-gestao-autorizacao/direto.md](../02-gestao-autorizacao/direto.md), [02-gestao-autorizacao/open-finance.md](../02-gestao-autorizacao/open-finance.md), [03-agendamento/direto.md](../03-agendamento/direto.md), [03-agendamento/indireto.md](../03-agendamento/indireto.md), [03-agendamento/open-finance.md](../03-agendamento/open-finance.md), [04-gestao-agendamento/README.md](../04-gestao-agendamento/README.md), [04-gestao-agendamento/direto.md](../04-gestao-agendamento/direto.md), [04-gestao-agendamento/open-finance.md](../04-gestao-agendamento/open-finance.md), [05-efetivacao/devolucao-e-med.md](../05-efetivacao/devolucao-e-med.md), [05-efetivacao/direto.md](../05-efetivacao/direto.md) e [05-efetivacao/open-finance.md](../05-efetivacao/open-finance.md). Para rever este arquivo, veja [como atualizar](como-atualizar.md).

Horários de Brasília. Dias são corridos, salvo indicação.

## Autorização

| Evento | Prazo | Se estourar | Fonte |
|---|---|---|---|
| Cliente responder ao pedido da jornada 1 | Até 30 dias, ou menos se a empresa definir | O pedido expira | IN 513, art. 3º |
| PSP do pagador confirmar que recebeu a `pain.009` | 1 minuto | O PSP do recebedor cancela o pedido (`NRES`) | Manual de Tempos, 3.1 |
| PSP do recebedor responder à autorização | 1 hora | O cliente é avisado de que não deu certo | Manual de Tempos, 3.2 |
| Responder ao cancelamento (`pain.011`) | 12 horas | Vale como cancelado | Manual de Tempos, 3.3 |

## Agendamento

| Evento | Prazo | Se estourar | Fonte |
|---|---|---|---|
| Enviar a primeira cobrança (`AGND`) | De **10 a 2 dias** antes da data prevista | `FCD1` se cedo demais, `FCD2` se tarde demais | IN 513, art. 5º, § 1º |
| Enviar com atraso, por problema da empresa | Até 2 dias antes da **nova** data, sem alcançar o próximo ciclo e sem encargos | `FCD2` ou `DTED` | IN 513, art. 5º, § 2º |
| PSP do pagador agendar | **2 horas** após receber a `pain.013` | A norma não diz | IN 513, art. 6º |
| Reenviar uma cobrança recusada | Até 2 dias antes da data prevista | `FCD2` | IN 513, art. 6º, § 2º |
| Enviar `RIFL` | Até as **21h** do dia previsto | O PSP do pagador não aceita mais | IN 513, art. 7º, § 14 |
| Enviar `NTAG` | Até **23h59 da véspera** da nova data | A norma não traz código próprio | IN 513, art. 7º, § 9º |
| Período das `NTAG` | Até **7 dias** após a data prevista, em no máximo 3 datas, sem alcançar o próximo ciclo | `DTNT` ou `QUNT` | IN 513, art. 7º, §§ 6º e 7º |

### No Open Finance

Os 10 a 2 dias e as 2 horas são iguais. Muda o que segue:

| Evento | Prazo | Se estourar | Fonte |
|---|---|---|---|
| PSI enviar novo E2E para a segunda janela do mesmo dia | Até as **12h** | Não há segunda tentativa no dia | Tentativas, API 2.2.1 |
| PSI enviar nova tentativa para outro dia | Até **23h59 da véspera** | `FORA_PRAZO_PERMITIDO` | Tentativas, API 2.2.1 |
| Período das novas tentativas | Até **7 dias**, ou **5 se for semanal**, em no máximo 3 datas, sem alcançar o próximo ciclo | `FORA_PRAZO_PERMITIDO` ou `LIMITE_TENTATIVAS_EXCEDIDO` | Tentativas, API 2.2.1 |

## Gestão do agendamento

| Evento | Prazo | Se estourar | Fonte |
|---|---|---|---|
| Cliente cancelar um agendamento | Até **23h59** da véspera | O pagamento segue | IN 513, art. 8º, I |
| Pedido da empresa chegar ao PSP do pagador | Até **22h** da véspera | Recusa com `FBRD` | IN 513, art. 8º, II |
| Responder à `camt.055` | 12 horas | Vale como cancelado | Manual de Tempos, 3.4 |
| Cancelamento da autorização, pelo cliente | Derruba os agendamentos a partir do dia seguinte | O do próprio dia segue | IN 513, art. 9º, § 1º |
| Cancelamento da recorrência, pela empresa, até 22h | Derruba os agendamentos a partir do dia seguinte | | IN 513, art. 9º, § 2º |
| O mesmo, entre 22h e 23h59 | Mantém também o do dia seguinte | | IN 513, art. 9º, § 3º |

## Efetivação

| Evento | Prazo | Se estourar | Fonte |
|---|---|---|---|
| Primeira janela | 0h às 8h | Avisa o cliente e usa a segunda janela | IN 513, art. 7º |
| Segunda janela | 18h às 21h | Aviso final ao cliente | IN 513, art. 7º, §§ 1º e 4º |
| Análise por suspeita de fraude | 30 minutos (dias úteis, 8h às 20h) ou 60 minutos (demais horários) | Aviso ao cliente e opção de cancelamento durante a análise | Manual de Tempos, 2 |
| Liquidação da ordem no canal secundário | 45 minutos | O SPI rejeita | Manual de Tempos, 1.2 |
| Liquidação fora do SPI, se agendado | 45 minutos | A transação é rejeitada | Manual de Tempos, 1.3 |
| Enviar a `trck.002` | 30 dias após a liquidação | | Manual de Tempos, 1.4 |
| Devolver ao cliente, na cobrança indevida (MED) | 24 horas após o pedido, com recursos próprios | Descumprimento da norma | IN 513, art. 15 |
| Contestar no MED | 80 dias da transação | O PSP informa que o prazo acabou | Requisitos 7.3, capítulo MED |
| Iniciar uma devolução no MED | 90 dias da transação original | Não há mais devolução | Regulamento do Pix, art. 41-A, II |
| Concluir a solicitação no DICT (`pix_automatico`) | 48 horas, no percentil 95 | Indicador de ANS | Manual de Tempos, 4.2.1.9 |

## Limites

| Evento | Prazo | Fonte |
|---|---|---|
| Responder ao pedido de aumento do limite do Pix Automático | 8 horas | IN 512, art. 12, § 2º |
| Aceitar a redução | Imediato | IN 512, art. 11 |

## Como contar a antecedência

A norma conta **dias corridos entre datas**, e não blocos de 24 horas. Exemplo, para pagar em **17/05/2027**:

| | Data |
|---|---|
| Primeiro dia para enviar (10 dias antes) | 07/05/2027 |
| Último dia para enviar (2 dias antes) | 15/05/2027 |
| Último momento para o cliente cancelar | 16/05/2027, 23h59 |
| Último momento para a empresa cancelar | 16/05/2027, 22h |
| Último dia de `NTAG` | 24/05/2027 |

## Fontes

- IN BCB 513/2024, com as redações das IN 614, 634 e 743.
- IN BCB 512/2024.
- Manual de Tempos do Pix 7.0.
- [Página de tentativas](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/2114126015) da API Pagamentos Automáticos 2.2.1.
