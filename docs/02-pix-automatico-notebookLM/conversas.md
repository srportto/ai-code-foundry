# Conversas do notebook

Perguntas feitas no chat do notebook em 2026, com as respostas condensadas. As respostas foram geradas por IA. As notas em destaque apontam o que diverge dos documentos oficiais.

## 13/05: aviso antes do fechamento da segunda janela

**Pergunta:** Antes do fechamento da segunda grade, essa comunicação também precisa ser realizada?

**Resposta:** Não. O aviso das 8h já cumpre o papel de alerta prévio. O que é obrigatório é notificar o insucesso logo após a última tentativa do dia, feita entre 18h e 21h, sem precisar esperar até as 21h. Se a recorrência permitir, ainda pode haver cobrança em até 3 datas, em até 7 dias.

## 03/06: PSP recebedor não respondeu à `pain.012`

**Pergunta:** Se na jornada de autorização, na ótica do PSP pagador, o PSP recebedor não respondeu à `pain.012` após o aceite do cliente pagador, o que deveria acontecer nas próximas 2 horas?

**Resposta:** O prazo é de 1 hora, não de 2. Nesse período, o PSP pagador pode reenviar a `pain.012` e deve informar ao cliente que a autorização aguarda finalização. Esgotado o prazo, considera que o fluxo não foi concluído e avisa o cliente.

## 27/07: agendamento não efetuado por erro antes do SPI

**Pergunta:** Um agendamento não efetuado, erro antes de postar na infra SPI: no final do dia, quais ações o PSP pagador precisa fazer?

**Resposta:**

1. Encerrar as tentativas após as 21h.
2. Notificar o pagador de que o pagamento não foi efetivado.
3. Orientar o próximo passo: pagar por outro meio, se a recorrência não permitir retentativa, ou aguardar novas tentativas, se permitir.

## 05/08: revisão das fontes e atualização pela web

**Pergunta:** Revise as fontes atuais, elimine informação repetida e depois procure dados atualizados na web.

**Resposta, sobre as regras:** consolidou as 4 jornadas, o agendamento com 2 a 10 dias de antecedência, a resposta em até 2 horas, as janelas de 0h às 8h e de 18h às 21h e as retentativas `NTAG`.

> **Divergência:** a resposta afirma que pagador e recebedor podem cancelar até as 22h da véspera. Para o pagador, o prazo oficial é 23h59. Ver [06-divergencias.md](06-divergencias.md), item 1.

**Resposta, sobre as novidades:**

- operação desde 16/06/2025;
- uso obrigatório no débito interbancário com recebedor PJ desde 13/10/2025, com adequação até 01/01/2026;
- rastreamento ampliado de fraudes a partir de 10/08/2026 e contestação no MED em até 80 dias a partir de 01/09/2026;
- lei do Pix Pensão sancionada em 31/07/2026, com vigência prevista para julho de 2027.

## 05/08: remoção de fontes duplicadas

**Pergunta:** Você realmente removeu as fontes duplicadas ao lado?

**Resposta:** Não. O assistente não pode excluir fontes: apenas desconsiderou as repetições no texto. As duplicatas foram removidas em 20/12/2026: ver [fontes.md](fontes.md).

## 15/09: aviso de falta de saldo na primeira janela

**Pergunta:** Temos que comunicar o cliente no caso de sem saldo na primeira grade do Pix Automático?

**Resposta:** Sim, obrigatoriamente, às 8h. O aviso informa o motivo e que haverá nova tentativa entre 18h e 21h, para o cliente recompor o saldo ou pedir aumento de limite. Essa notificação não pode ser desativada.

## 24/09: tempos de resposta da `pain.012`

**Pergunta:** Tempos de resposta da pain 12.

**Resposta:**

| Contexto | Quem espera | Prazo | Ao estourar |
|---|---|---|---|
| Confirmação da autorização, em todas as jornadas | PSP pagador | 1 hora | Considera não concluído e avisa o pagador |
| Recebimento da `pain.009`, na jornada 1 | PSP recebedor | 1 minuto | Cancela a solicitação e envia `pain.011` |

Nos dois casos, é permitido reenviar a mensagem dentro do prazo.

## 22/10: prazo do PSP recebedor para responder ao aceite

**Pergunta:** Após aprovação da autorização do cliente no PSP pagador, quanto tempo o PSP recebedor tem para responder à `pain.012` de aceite?

**Resposta:** Até 1 hora, com as mesmas regras de reenvio, aviso de espera e insucesso descritas acima.

## 26/10: sucesso e insucesso na `pacs.008`

**Pergunta:** Qual a resposta da `pacs.008` que indica sucesso na efetivação de um Pix Automático e como identificar a não efetivação?

**Resposta:**

- **Sucesso:** `pacs.002` de sucesso no fluxo de liquidação.
- **Rejeição:** `pacs.002` com código de erro, como `UPAY`.
- **Ordem que nem saiu para o SPI:** identificada por conciliação, após as 21h.

> **Divergência:** a resposta atribui `PAYMENT_SETTLED` e `PAYMENT_FAILURE` à API Pix. Esses status são do webhook da Celcoin. Ver [06-divergencias.md](06-divergencias.md), item 6.

## 26/10: códigos de erro e devoluções

**Pergunta:** (continuação) Sim, detalhar os códigos da `pacs.002` e os cenários de devolução.

**Resposta, códigos citados:**

| Código | Descrição dada |
|---|---|
| `UPAY` | Pagamento sem autorização ou recorrência válida. Dar baixa na autorização |
| `AM02` | Valor acima do limite da conta creditada |
| `AB11` | Tempo esgotado no participante emissor |
| `BE17` | Rejeição ligada aos dados do recebedor |
| `BE05` | CNPJ do iniciador de pagamento não cadastrado no arranjo |

> Conferido no Catálogo do SPI 5.13.2: os códigos existem e as descrições batem, exceto a do `BE17`, que é QR Code rejeitado pelo PSP recebedor.

**Resposta, devoluções:** nos três casos de erro do PSP pagador, devolver em 24 horas com recursos próprios, abrir solicitação no DICT com motivo `pix_automatico` e receber o ressarcimento por `pacs.008` com finalidade `REFU`. Devoluções comuns seguem por `pacs.004`. Detalhes em [01-regras-de-negocio.md](01-regras-de-negocio.md#devoluções-e-ressarcimento).
