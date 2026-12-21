---
documento: Manual de Tempos do Pix
versao_vigente: "7.0"
data_da_versao: 2026-02-02
proxima_versao: nenhuma publicada
verificado_em: 2026-12-20T09:45:28-03:00
fonte: https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/IX_ManualdeTemposdoPix.pdf
leitura: integral
---

# Manual de Tempos do Pix

Define os tempos máximos das transações e os acordos de nível de serviço (ANS) dos participantes e do BCB.

- **Documento oficial:** [versão 7.0 (PDF)](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/IX_ManualdeTemposdoPix.pdf)
- **Normas relacionadas:** [Resolução BCB 195](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=195), [IN BCB 243](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Instru%C3%A7%C3%A3o%20Normativa%20BCB&numero=243) e [IN BCB 32](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Instru%C3%A7%C3%A3o%20Normativa%20BCB&numero=32)
- **Cópia local da versão vigente:** PDF (`docs/00-normas-gerais-vigentes/09-manual-de-tempos-do-pix/IX_ManualdeTemposdoPix.pdf`)

## Tempo máximo por transação

| Situação | Limite | Ao estourar |
|---|---|---|
| Canal primário do SPI | 40 segundos | O SPI rejeita |
| Canal secundário do SPI | 45 minutos | O SPI rejeita |
| Fora do SPI, agendada | 45 minutos | O participante liquidante rejeita |
| Fora do SPI, demais casos | 40 segundos | O participante liquidante rejeita |
| Envio ao BCB da transação liquidada fora do SPI | 30 dias após a liquidação | Não especificado |

### Suspeita de fraude

O PSP do pagador pode reter a ordem para análise por até:

- **30 minutos**, das 8h às 20h em dias úteis;
- **60 minutos**, nos demais horários e dias.

O pagador deve ser notificado e poder cancelar durante a análise. A regra não vale para saque, troco nem Transferências Inteligentes.

## Pix Automático

| Situação | Espera máxima | Sem resposta |
|---|---|---|
| `pain.012` confirmando o recebimento da `pain.009` | 1 minuto | O PSP do recebedor cancela |
| `pain.012` do PSP do recebedor concluindo a autorização | 1 hora | O PSP do pagador avisa o usuário do insucesso |
| `pain.012` em resposta à `pain.011` (cancelamento da autorização) | 12 horas | Considerar o cancelamento **efetivado** |
| `camt.029` em resposta à `camt.055` (cancelamento de agendamento ou cobrança) | 12 horas | Considerar o cancelamento **efetivado** |

Em todos os casos, recomenda-se reenviar a mensagem dentro do prazo.

## Nível de serviço dos participantes

Os indicadores são mensais. "Nível 1" tem peso 2 no índice geral, e "nível 2" tem peso 1.

### Liquidação

| Indicador | Percentil e tempo | Nível |
|---|---|---|
| Iniciação pelo PSP do pagador | P50: 0,9 s; P95: 1,5 s | 2 |
| Autorização pelo PSP do recebedor | P50: 1,4 s; P95: 2,3 s | 2 |
| Experiência do pagador, pelo SPI | P50: 6 s; P99: 10 s | 1 |
| Experiência do pagador, fora do SPI | P50: 6 s; P99: 10 s | 1 |
| Envio ao BCB das transações fora do SPI (`trck.002`) | P99: 300 s | 1 |

### DICT

| Indicador | Percentil e tempo | Nível |
|---|---|---|
| Consulta de chave, experiência do pagador | P99: 2 s | 1 |
| Envio do código de validação | P95: 30 s | 1 |
| Registro de chave | P95: 20 s | 1 |
| Exclusão de chave | P95: 20 s | 1 |
| Abertura do MED após a reclamação do usuário | P95: 1.800 s | 1 |
| Receber portabilidade, reivindicação ou notificação de infração | P95: 180 s | 2 |
| Completar portabilidade | P95: 180 s | 2 |
| Cancelar portabilidade por decurso de tempo | P95: 60 min após 7 dias | 2 |
| Confirmar reivindicação por decurso de tempo | P95: 60 min após 7 dias | 2 |
| Cancelar reivindicação por falta de validação | P95: 60 min após 30 dias | 2 |
| Enviar o resultado da análise de infração | P95: 7 dias | 2 |
| Verificação de sincronismo | P95: 36 h | 2 |
| Concluir devolução por suspeita de fraude | P99: 6 h | 2 |
| Concluir devolução por falha operacional, inclusive motivo `pix_automatico` | P95: 48 h | 2 |
| Notificar o usuário doador | P95: 600 s | 2 |
| Cancelar ou confirmar a pedido do usuário | P95: 60 s | 2 |

### Autorização do Pix Automático

| Indicador | Percentil e tempo | Nível |
|---|---|---|
| Iniciação pelo PSP do pagador | P95: 3 s | 2 |
| Confirmação pelo PSP do recebedor | P95: 4,6 s | 2 |
| Experiência do pagador | P95: 20 s | 2 |

- Sem a `pain.012` de resposta, o SPI contabiliza 3.600 segundos para o PSP do recebedor.
- Na jornada 3, a contagem começa quando o pagamento imediato é confirmado pela `pacs.002`.

### Disponibilidade e valores de referência

| Categoria | Participação nas transações do SPI | Disponibilidade mensal mínima | Referência do índice geral |
|---|---|---|---|
| A | Acima de 2,0% | 99,5% | 90% |
| B | De 0,5% a 2,0% | 99,0% | 86% |
| C | De 0,1% a 0,5% | 98,5% | 83% |
| D | Demais | 95,0% | 80% |
| Indiretos | Qualquer | Conforme a categoria de volume | 65% |

- A disponibilidade conta o efeito de fornecedores e do liquidante. Falhas do BCB e do dispositivo do usuário não entram.
- A categoria vale de julho a junho, com base no volume do ano anterior.
- O cumprimento é avaliado pelo índice geral **trimestral** (IGAt), média dos três índices mensais.
- Indicador não atendido por dois meses seguidos gera desconto extra: 1% (nível 1) ou 0,5% (nível 2).
- O descumprimento está sujeito ao [Manual de Penalidades](../12-manual-de-penalidades/README.md).

## Nível de serviço do BCB

| Sistema | Tempo | Disponibilidade |
|---|---|---|
| SPI, canal primário | P50: 2,8 s; P99: 4,6 s | 99,9% |
| SPI, canal secundário | P99: 15 min | 99,9% |
| DICT, consulta | P99: 1 s | 99,9% |
| DICT, demais operações | P99: 5 s | 99,8% |

## O que mudou na versão 7.0

- Prazo e indicador para o envio de transações liquidadas fora do SPI.
- Indicador de abertura do MED no lugar do de abertura de notificação de infração.
- Indicador próprio para devolução por falha operacional.
- Regra dos 3.600 segundos quando falta a `pain.012` de resposta.
