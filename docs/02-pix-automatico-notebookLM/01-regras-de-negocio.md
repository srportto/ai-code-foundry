# Regras de negócio

Siglas das fontes no [README](README.md). Todos os horários são de Brasília (FAQ 1.11).

## Resumo de prazos

| Evento | Prazo | Fonte |
|---|---|---|
| Resposta à `pain.009` (recebimento da solicitação) | 1 minuto, com reenvios permitidos | MPI, estados da SolicRec |
| Pagador responder a uma SolicRec | Até 30 dias, ou menos se o recebedor definir | Guia 3.2 |
| Nova oferta idêntica após recusa | Só depois de 30 dias corridos | FAQ 3.3 |
| Resposta do PSP recebedor à `pain.012` de confirmação | 1 hora, com reenvios permitidos | Guia 3.1, FAQ 8.4 |
| Envio da `pain.013` (finalidade `AGND`) | De 10 a 2 dias corridos antes da liquidação | Guia 4 |
| Resposta `pain.014` ao agendamento | Até 2 horas | Guia 4 |
| Pagador cancelar um agendamento | Até 23h59 da véspera | Guia 4.1, FAQ 5.12 |
| Recebedor cancelar uma cobrança | PSP pagador deve receber até 22h da véspera | Guia 4.1 |
| Primeira janela de liquidação | 0h às 8h | Guia 5 |
| Última tentativa intradia obrigatória | Entre 18h e 21h | Guia 5.1 |
| Envio da `pain.013` com finalidade `NTAG` | Até 23h59 da véspera da nova data | Guia 5.1 |
| Retentativas após o vencimento | Até 3 datas diferentes em 7 dias corridos | Guia 5.1 |
| Resposta a pedido de aumento de limite | Até 8 horas | Guia 10 |
| Devolução ao pagador por erro do PSP pagador | Até 24 horas, com recursos próprios | Guia 9 |

## Participação e tarifa

- O recebedor precisa ter CNPJ ativo: empresas, órgãos públicos, EI e MEI (Guia 12, FAQ 1.4).
- Todo participante que oferta conta transacional deve oferecer o Pix Automático como PSP pagador, com as 4 jornadas. Para pagadores PJ, ele pode pedir dispensa ao BCB (Guia 12).
- Na ponta recebedora a oferta é facultativa. Quem oferta escolhe as jornadas e precisa disponibilizar a API Pix ou o arquivo padronizado (Guia 12).
- É vedado cobrar tarifa do pagador. O PSP recebedor pode cobrar do recebedor (Guia 12).

## Recorrência

- Periodicidades: semanal, mensal, trimestral, semestral ou anual.
- Cada contrato tem uma única recorrência (FAQ 2.3).
- Quem paga pode ser diferente do devedor (FAQ 2.1).
- A vigência pode ser indeterminada. Se houver data final, convém deixá-la alguns dias após o último pagamento, para comportar retentativas (Guia 3.1).
- O valor só é informado quando é fixo.
- O recebedor pode definir um piso para o valor máximo que o pagador escolhe.

### Ciclos

- O ciclo começa na data inicial e se repete conforme a periodicidade.
- Se a data não existir no mês, vale a data existente imediatamente anterior. Exemplo para início em 30/12/2024: 30/12 a 29/01, 30/01 a 27/02, 28/02 a 29/03 e assim por diante.
- Só é permitida uma cobrança por ciclo. As exceções são instruções `RIFL` e `NTAG` (MPI 4.3.1).
- O vencimento pode ser adiado dentro do ciclo, sem juros nem multa para o pagador (Guia 4).

### Alterações permitidas

| Campo | Antes da confirmação | Depois da confirmação |
|---|---|---|
| Data prevista do primeiro pagamento | Sim | Não |
| `txid` da jornada 3 | Sim | Não |
| Location do QR Code | Sim | Sim |
| Nome do devedor, mantendo CPF/CNPJ | Sim | Sim |
| Demais campos | Não: cancelar e criar outra | Não: cancelar e criar outra |

Fontes: Guia 3.8.1 e MPI 4.1.1. Na jornada 1, se a `pain.009` já foi enviada, é preciso cancelá-la e enviar outra (FAQ 2.6).

## Agendamento

O PSP pagador deve rejeitar a `pain.013` quando (Guia 4):

1. o valor supera o valor máximo, em autorização de valor variável (não se aplica a `RIFL`);
2. o valor difere do autorizado, em autorização de valor fixo;
3. já existe pagamento previsto para o mesmo ciclo;
4. o recebedor não é o da autorização (usar `CRNC`, que substituiu o uso provisório do `AB10`);
5. a antecedência está fora de 2 a 10 dias (`FCD1` se maior que 10, `FCD2` se menor que 2);
6. não há autorização vigente (não se aplica a `RIFL`);
7. há outra divergência impeditiva.

Outras regras:

- A antecedência é medida pelo campo `dataHoraCriacaoParaEmissao` da `pain.013`.
- Conta bloqueada judicialmente: rejeitar novos agendamentos com `AC06`, mas manter os existentes (FAQ 4.9).
- Valor acima do limite diário não impede o agendamento. O limite só é verificado na liquidação (FAQ 4.21).
- Vencimento em dia não útil: por padrão, a liquidação passa para o próximo dia útil, considerando feriados locais do pagador (`codMunIBGE`). O recebedor pode desligar isso com `ajusteDiaUtil = false`.
- Não é possível antecipar a cobrança para o dia útil anterior (FAQ 7.7), nem o pagador antecipar o pagamento (FAQ 6.3).

## Liquidação e retentativas

```mermaid
flowchart TD
    A[Dia da liquidação: tentativa entre 0h e 8h] --> B{Ordem enviada ao SPI?}
    B -- "Não: saldo, limite ou falha operacional" --> C[Às 8h: notificar o pagador, se for saldo ou limite]
    C --> D[Nova tentativa obrigatória entre 18h e 21h]
    D --> E{Liquidou?}
    E -- Sim --> Z[Pago: notificar o pagador]
    E -- Não --> F{Recorrência permite retentativa?}
    F -- Não --> G[Notificar: pagar por outro meio]
    F -- Sim --> H["Nova pain.013 NTAG: até 3 datas em 7 dias"]
    H --> A
    B -- Sim --> I{SPI e PSP recebedor aceitaram?}
    I -- Sim --> Z
    I -- Não --> J["camt.055 com motivo FAIL"]
    J --> K["Nova pain.013 RIFL, com novo E2EId, para o mesmo dia"]
    K --> L{Antes das 21h?}
    L -- Sim --> I
    L -- Não --> M[Rejeitar RIFL e notificar o pagador]
```

A distinção principal é se a ordem de pagamento chegou a sair para o SPI:

| | Falha antes do envio ao SPI | Falha depois do envio ao SPI |
|---|---|---|
| Causas | Saldo, limite, falha operacional do PSP pagador | Indisponibilidade ou rejeição no SPI ou no PSP recebedor |
| E2EId | Continua válido no mesmo dia | Não pode ser reutilizado |
| Quem age | PSP pagador tenta de novo sozinho | PSP pagador envia `camt.055` (`FAIL`) e o recebedor envia `pain.013` (`RIFL`) |
| Limite | Última tentativa entre 18h e 21h | `RIFL` é rejeitada a partir das 21h |

- O PSP pagador pode fazer tentativas extras ao longo do dia, desde que a última ocorra entre 18h e 21h.
- Se o próprio PSP recebedor rejeitou a ordem, o envio da `RIFL` fica a critério dele (Guia 5.2).

### Retentativas após o vencimento (`NTAG`)

- Só valem se a recorrência permitir: segundo caractere do `idRec` igual a `R`, ou `politicaRetentativa = PERMITE_3R_7D`. Só o recebedor define isso.
- Ocorrem em até 3 datas diferentes, em até 7 dias corridos, sem alcançar o início do ciclo seguinte.
- Mantêm o mesmo valor e o mesmo `txid`. Muda a data prevista (FAQ 4.15).
- Seguem as mesmas janelas do dia original.
- Nem o pagador nem o recebedor podem cancelar uma retentativa isolada (FAQ 4.14 e 6.4). O cancelamento da autorização ou da recorrência, porém, cancela também as retentativas agendadas (Guia 3.7).
- Juros e multa não entram na retentativa. Podem ser cobrados no ciclo seguinte (FAQ 7.8).

## Cancelamentos

| O que é cancelado | Quem pede | Efeito nos agendamentos |
|---|---|---|
| Autorização | Pagador ou PSP pagador | Cancela todos, exceto os do próprio dia |
| Recorrência | Recebedor ou PSP recebedor | Cancela a partir de D+1. Se a `pain.011` chegar após as 22h, a partir de D+2 |
| Um agendamento | Pagador | Cancela só aquele. A autorização segue ativa |
| Uma cobrança | Recebedor | Cancela só aquela. O pagador deve ser notificado se já havia agendamento |

- Cancelar a autorização cancela a recorrência, e vice-versa.
- Após o cancelamento, cabe sempre ao PSP pagador enviar a `camt.055` com motivo `CCLD` para cada agendamento pendente (FAQ 5.10).
- Uma cobrança não paga não cancela a autorização (FAQ 5.3).
- Qualquer um dos PSPs pode cancelar por suspeita de fraude, com motivo `FRUD` (FAQ 5.6).
- Não existe suspensão temporária do Pix Automático (FAQ 6.12).

## Limites

**Valor máximo** (por autorização, definido pelo pagador):

- é verificado no agendamento, não na liquidação;
- uma alteração só vale para agendamentos futuros;
- fica apenas no PSP pagador e não pode ser informado ao recebedor (Guia 6.1).

**Limite diário** (por conta, próprio do Pix Automático):

- é verificado no dia da liquidação;
- é obrigatório para pagador PF e facultativo para PJ (FAQ 4.20);
- é independente dos demais limites do Pix.

## Notificações ao pagador

| Evento | Pode ser desativada? |
|---|---|
| Agendamento realizado com sucesso | Sim. É a única |
| Agendamento recusado por valor | Não |
| Falha na primeira janela, por saldo ou limite (às 8h) | Não |
| Falha definitiva do dia, após a última tentativa | Não |
| Pagamento efetivado | Não |
| Cancelamento feito pelo recebedor | Não |
| Autorização pendente (jornada 1) | Não |

Fonte: Guia 4, 5.1 e 6.2. Para agendamentos feitos de madrugada, o Guia recomenda notificar durante o dia.

## Linha de crédito

O uso de crédito pré-aprovado, como cheque especial, vem habilitado por padrão. O pagador pode desligá-lo em cada autorização (Guia 6.3).

## Devoluções e ressarcimento

Além da suspeita de fraude, que segue o MED comum, há três casos específicos, atribuídos a erro do PSP pagador (Guia 9):

1. inconsistência entre a instrução e a autorização;
2. inexistência de autorização vigente;
3. falha operacional do PSP pagador, como pagar um agendamento já cancelado.

Nesses casos:

1. o PSP pagador devolve o valor total ao pagador em até 24 horas, com recursos próprios;
2. ele pode abrir uma solicitação no DICT com o motivo `pix_automatico`;
3. havendo saldo na conta do recebedor, o PSP recebedor envia uma `pacs.008` com finalidade `REFU`, pelo canal primário, com prioridade `PAGPRI`, forma de iniciação `MANU` e o CNPJ do PSP pagador como recebedor.

## Calendário regulatório

| Data | Evento | Origem no notebook |
|---|---|---|
| 16/06/2025 | Entrada em operação | Agência Gov e relatórios |
| 13/10/2025 | Uso obrigatório no débito interbancário com recebedor PJ (Res. CMN 5.251 e Res. BCB 505) | CNN Brasil, relatório de pesquisa |
| 01/01/2026 | Prazo final para adequar contratos antigos | CNN Brasil, relatório de pesquisa |
| 10/08/2026 | Rastreamento ampliado de valores suspeitos (IN 766) | THMais, relatório de pesquisa |
| 01/09/2026 | Prazo de contestação no MED passa de 30 para 80 dias | THMais, relatório de pesquisa |
| 07/2027 | Vigência prevista da lei do Pix Pensão | VEJA, relatório de pesquisa |

> O calendário vem de notícias e de relatórios gerados por IA. As normas originais não estão no notebook.
