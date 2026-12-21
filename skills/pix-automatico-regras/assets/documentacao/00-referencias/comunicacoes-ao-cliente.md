---
titulo: Comunicações ao cliente
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Comunicações ao cliente

**Usado em:** [01-autorizacao/direto-jornada-01.md](../01-autorizacao/direto-jornada-01.md), [01-autorizacao/direto-jornada-02.md](../01-autorizacao/direto-jornada-02.md), [01-autorizacao/open-finance.md](../01-autorizacao/open-finance.md), [02-gestao-autorizacao/direto.md](../02-gestao-autorizacao/direto.md), [02-gestao-autorizacao/open-finance.md](../02-gestao-autorizacao/open-finance.md), [03-agendamento/direto.md](../03-agendamento/direto.md), [03-agendamento/open-finance.md](../03-agendamento/open-finance.md), [04-gestao-agendamento/direto.md](../04-gestao-agendamento/direto.md), [04-gestao-agendamento/open-finance.md](../04-gestao-agendamento/open-finance.md), [05-efetivacao/devolucao-e-med.md](../05-efetivacao/devolucao-e-med.md), [05-efetivacao/direto.md](../05-efetivacao/direto.md) e [05-efetivacao/open-finance.md](../05-efetivacao/open-finance.md). Para rever este arquivo, veja [como atualizar](como-atualizar.md).

O número do item se refere ao capítulo do Pix Automático nos Requisitos Mínimos para a Experiência do Usuário 7.3 (páginas 100 a 103).

## Regras gerais

- O PSP escolhe **como** avisar: push, e-mail, SMS ou outro (item 57).
- O nome da empresa é o **nome fantasia**. Sem ele, vale a razão social (item 56).
- Só o aviso de **agendamento feito** pode ser desligado pelo cliente.

## Ao cliente pagador

Quem avisa é o PSP do pagador.

| Evento | Quando | Conteúdo mínimo | Pode desligar? | Item |
|---|---|---|---|---|
| Agendamento feito | Logo após agendar | Que é Pix Automático, empresa, valor e data | **Sim** | 44 |
| Não agendado, porque o valor difere do fixo ou passa do máximo | Após a recusa | Que o débito não foi agendado. Se passou do máximo, o PSP **pode** sugerir mudar o valor e falar com a empresa | Não | 53 e 58 |
| Não pago por falta de saldo | Após a primeira janela | O motivo, a nova tentativa no mesmo dia e o **horário** a partir do qual será feita a última | Não | 45 |
| Não pago por falta de limite | Após a primeira janela | O motivo e a opção de pedir aumento | Não | 47 |
| Não pago no dia, mas com novas tentativas possíveis | Após a última tentativa do dia | O motivo e as novas tentativas nos próximos dias | Não | 46 |
| Não pago, sem novas tentativas | Após a última tentativa | Que é preciso pagar por outro meio | Não | 48 |
| Falha operacional depois do envio da ordem | Só se for na última tentativa | A falha e que é preciso pagar por outro meio | Não | 49 |
| Pagamento feito | Após pagar. Entre 0h e 6h, de preferência depois das 6h | Que é Pix Automático, data, valor e empresa | Não | 50 |
| Agendamento cancelado pela empresa | Após o cancelamento, se o cliente já sabia do agendamento | Data, valor e empresa | Não | 51 |
| Recorrência cancelada pela empresa | Após o cancelamento | Que foi a pedido da empresa, nome dela, objeto (se houver), quais débitos caem, que o do próprio dia segue e que não haverá novos agendamentos | Não | 52 |
| Autorização que ficou em processamento | Ao sair o resultado | O resultado | Não | 54 |
| Pedido de autorização excluído (jornada 1) | Após a exclusão | Empresa e motivo | Não | 55 |

### No Open Finance

- O PSP do pagador faz os mesmos avisos de **agendamento e pagamento**.
- Sobre o **consentimento** (autorização, alteração e cancelamento), quem deve avisar é o PSI, e o cliente não pode desligar. O PSP do pagador só é obrigado a avisar quando muda o valor máximo ou o uso da linha de crédito.
- Sobre agendamento e pagamento, o PSI pode avisar também, se quiser. Nesse caso, o cliente precisa poder desligar.
- O PSP do pagador informa todo resultado ao PSI, por webhook.

## À empresa

Quem avisa é o PSP do recebedor, pela API Pix ou pelo arquivo padronizado.

| Evento | Fonte |
|---|---|
| Autorização confirmada ou cancelada | Manual de Fluxos, 5.1 |
| Agendamento feito | Manual de Fluxos, 5.2.1.1, etapa 14 |
| Agendamento cancelado pelo cliente | Manual de Fluxos, 5.2.3.1, etapa 15 |

No Open Finance, quem avisa a empresa é o PSI. Ele **não pode** dizer que faltou saldo ou limite, nem mostrar o valor máximo do cliente.

## Fontes

- Requisitos Mínimos para a Experiência do Usuário 7.3, capítulo do Pix Automático.
- Manual de Fluxos 2.1, seções 5.1 e 5.2.
- [Guia do Pix Automático no Open Finance](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/628457473), seção 2.2.
