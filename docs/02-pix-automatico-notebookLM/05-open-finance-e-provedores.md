# Open Finance e provedores

Regras específicas de cada ambiente. Não as trate como regra geral do Pix Automático.

## Open Finance Brasil

Fonte: OFB, versão 2.2.0, publicada em 21/10/2025. Neste modelo, o iniciador (ITP) substitui o PSP recebedor na relação com o PSP pagador, chamado de detentora.

- Tudo depende de um consentimento com status `AUTHORISED`.
- O ITP gera o E2EId. Se a falha o invalidar, ele deve enviar um novo pagamento, com novo E2EId, **até as 12h do mesmo dia**. Sem isso, a detentora não pode fazer a segunda tentativa.
- O pagamento permanece como `SCHD` até a falha na segunda janela.
- Retentativas extradia: até 3, em datas diferentes, em até **7 dias corridos, ou 5 dias se a periodicidade for semanal**, sem alcançar o ciclo seguinte.
- Cada retentativa deve chegar ao PSP pagador até 23h59 da véspera. Mudam apenas o E2EId, a data e o campo `originalRecurringPaymentId`.
- Na `pacs.008`, a forma de iniciação é `AUTO`, mesmo que a API informe `MANU`. O `idConciliacaoRecebedor` **não deve ser preenchido** quando a ordem vem de um iniciador (IN BCB 513, art. 7º, § 18, redação da IN BCB 743, de 11/06/2026). O Guia 5, anterior a essa regra, mandava preencher com 26 zeros.

### Tratamento por código de erro

| Código | Conta como tentativa | Permite nova intradia | Exige novo E2EId |
|---|---|---|---|
| `NAO_INFORMADO` | Sim | Sim | Sim |
| `PAGAMENTO_RECUSADO_SPI` | Sim | Sim | Sim |
| `FALHA_INFRAESTRUTURA_SPI` | Sim | Sim | Sim |
| `FALHA_INFRAESTRUTURA_ICP` | Sim | Sim | Sim |
| `FALHA_INFRAESTRUTURA_PSP_RECEBEDOR` | Sim | Sim | Sim |
| `SALDO_INSUFICIENTE` | Sim | Sim | Não |
| `VALOR_ACIMA_LIMITE` | Sim | Sim | Não |
| `PAGAMENTO_RECUSADO_DETENTORA` | Sim | Sim | Não |
| `FALHA_INFRAESTRUTURA_DETENTORA` | Sim | Não | Não |
| `LIMITE_VALOR_TRANSACAO_CONSENTIMENTO_EXCEDIDO` (só no agendamento) | Sim | Não | Não |
| `DETALHE_TENTATIVA_INVALIDO` | Não | Sim | Não |
| `VALOR_INVALIDO` | Não | Não | Não |
| `PAGAMENTO_DIVERGENTE_CONSENTIMENTO` | Não | Não | Não |

Estes códigos não contam tentativa nem permitem outra (a fonte os marca como N/A, Não, Não): `CONSENTIMENTO_INVALIDO`, `TITULARIDADE_INCONSISTENTE`, `LIMITE_TENTATIVAS_EXCEDIDO`, `CONSENTIMENTO_REVOGADO`, `FORA_PRAZO_PERMITIDO` e `PERMISSAO_INSUFICIENTE`. Os códigos `LIMITE_PERIODO_VALOR_EXCEDIDO`, `LIMITE_PERIODO_QUANTIDADE_EXCEDIDO` e `LIMITE_VALOR_TOTAL_CONSENTIMENTO_EXCEDIDO` são exclusivos de Transferências Inteligentes.

## Celcoin

Fontes: páginas "Autorização - Jornada 3" e "Liquidação" da documentação da Celcoin.

**Jornada 3, visão do pagador:**

1. Decodificar o QR Code (`/emv` ou `/emv/full`). O tipo `IMMEDIATE_COMPOSED` indica cobrança imediata com recorrência.
2. Exibir recebedor, valor, periodicidade, início, validade e ID da recorrência.
3. Coletar a decisão com autenticação do usuário.
4. Enviar `POST /pix/payment` com `recurrencyAccept` e os dados da recorrência. Se for `false`, o pagamento não prossegue.
5. Aguardar os webhooks do pagamento e da recorrência.

**Webhook de liquidação:** evento `pix-automatic-payment`.

| Campo | Observação |
|---|---|
| `status` | `PAYMENT_SETTLED` ou `PAYMENT_FAILURE` |
| `type` | Exemplo: `FIRST_ATTEMPT` |
| `recurrencyId`, `endToEndId` | Identificadores da recorrência e da transação |
| `error.code`, `error.description` | Preenchidos em caso de falha |

A Celcoin executa as retentativas do dia automaticamente quando falta saldo e notifica cada evento por webhook.

## Banco Inter

Fonte: documentação da API Pix Automático do Inter.

- Segue os endpoints da API Pix. Ver [04-api-pix.md](04-api-pix.md).
- O token vale 60 minutos e deve ser reutilizado.
- Endpoints exclusivos do sandbox, úteis para simular eventos:

| Endpoint | Uso |
|---|---|
| `PATCH /sandbox/rec/{idRec}/status` | Mudar o status de uma recorrência |
| `PATCH /sandbox/solicrec/{idRec}/status` | Mudar o status de uma solicitação |
| `PATCH /sandbox/cobr/{txid}/status` | Mudar o status de uma cobrança (10 chamadas por minuto) |
| `POST /sandbox/cob/pagamento` | Pagar e autorizar um QR Code com cobrança vinculada |
| `POST /sandbox/cobr/pagamento` | Simular o pagamento de uma cobrança recorrente |
