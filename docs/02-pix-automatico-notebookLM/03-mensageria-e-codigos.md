# Mensageria e códigos

Siglas das fontes no [README](README.md).

## Mensagens

| Mensagem | Uso | Direção | Resposta |
|---|---|---|---|
| `pain.009` | Solicita a confirmação da recorrência (jornada 1) | Recebedor → Pagador | `pain.012` |
| `pain.011` | Cancela recorrência ou SolicRec | Ambas | `pain.012` |
| `pain.012` | Confirma, rejeita ou responde, na autorização e no cancelamento | Ambas | `pain.012`, quando é a confirmação do pagador |
| `pain.013` | Instrução de pagamento | Recebedor → Pagador | `pain.014` |
| `pain.014` | Aceite ou rejeição do agendamento | Pagador → Recebedor | Não há |
| `camt.055` | Cancela agendamento ou cobrança | Ambas | `camt.029` |
| `camt.029` | Responde ao cancelamento | Ambas | Não há |
| `pacs.008` | Ordem de pagamento | Pagador → SPI → Recebedor | `pacs.002` |
| `pacs.002` | Resultado da liquidação | SPI → PSPs | Não há |
| `pacs.004` | Devolução comum | Recebedor → SPI → Pagador | `pacs.002` |

Nas colunas de direção, "Pagador" e "Recebedor" são os respectivos PSPs. Quando ambos os usuários estão na mesma instituição, os fluxos são internos e não há mensagens (MF 5).

## Canais do SPI

| Transação | Canal |
|---|---|
| Liquidação do Pix Automático | Secundário |
| Pagamento imediato da jornada 3 | Primário |
| Ressarcimento `REFU` | Primário |

## Preenchimento da `pain.013`

| Campo | Regra |
|---|---|
| `formaDeIniciacao` | `AUTO` |
| `tipoPrioridadePagamento` | `PAGAGD`, como regra |
| `idFimAFim` | Contém a data prevista de liquidação. A `pacs.008` usa o mesmo valor |
| `dataDeVencimento` | Em geral, igual à data prevista |
| `finalidadeDoAgendamento` | `AGND`, `NTAG` ou `RIFL` |

### Finalidades do agendamento

| | `AGND` | `NTAG` | `RIFL` |
|---|---|---|---|
| Uso | Agendamento original | Nova tentativa após o vencimento | Reenvio por erro na liquidação |
| Antecedência | 2 a 10 dias | Até 23h59 da véspera | Mesmo dia, antes das 21h |
| `txid` | Novo | Mantém | Mantém |
| E2EId | Novo | Novo | Novo |
| Verifica valor máximo | Sim | Sim | Não |
| Exige autorização ativa | Sim | Sim | Não |
| Depende da política de retentativa | Não | Sim | Não |

Fontes: Guia 4, 5 e 6.1; FAQ 4.12 e 4.15.

## Status na `pain.012`

| Código | Significado |
|---|---|
| `PDNG` | Solicitação recebida, aguardando o pagador (só na jornada 1) |
| `CFDB` | Recorrência confirmada pelo pagador |
| `CCLD` | Cancelamento aceito, em resposta à `pain.011` |

- Os status acima valem quando o campo `status` é `true`.
- Com `status = false`, há motivo de rejeição: recusa do pagador (`AP13`, não reconhece o recebedor, ou `AP14`, não tem interesse) ou erro na etapa anterior (CAT).
- `codMunIBGE` desconhecido deve ser preenchido com `0000000` (Guia 3.1).
- Conta e agência do pagador chegam ao PSP recebedor, mas não podem ser repassadas ao recebedor (MPI, Anexo V).

Fonte: MPI, Anexo V.

## Motivos de cancelamento

Fonte: CAT.

### Recorrência ou SolicRec (`pain.011`)

| Código | Significado |
|---|---|
| `ACCL` | Encerramento da conta do pagador ou do recebedor |
| `CPCL` | Encerramento da empresa recebedora |
| `DCSD` | Falecimento do pagador |
| `ERSL` | Erro na solicitação de confirmação, com a `pain.009` ainda em `PDNG` |
| `FRUD` | Suspeita de fraude |
| `NRES` | O PSP pagador não confirmou o recebimento da `pain.009` no prazo |
| `PCFD` | A mesma recorrência foi confirmada por outra jornada |
| `SJUD` | Ordem judicial |
| `SLCR` | Pedido do recebedor |
| `SLDB` | Pedido do pagador |
| `OTHS` | Outros motivos, só quando nenhum outro código se aplica |

> A documentação da API do Banco Inter descreve `NRES`, `PCFD`, `SLCR` e `SLDB` de outra forma. Ver [06-divergencias.md](06-divergencias.md), item 2.

### Agendamento (`camt.055`)

| Código | Significado | Quem usa |
|---|---|---|
| `ACCT` | Encerramento da conta do pagador ou do recebedor | Não especificado |
| `BLCK` | Bloqueio da conta do pagador ou do recebedor | Não especificado |
| `CCLD` | Autorização cancelada | Só o PSP pagador |
| `FAIL` | Falha ou erro na liquidação | Só o PSP pagador |
| `SLBD` | Pedido do pagador | Não especificado |
| `SLCR` | Pedido do recebedor | Não especificado |
| `OTHR` | Outros motivos | Qualquer um dos PSPs |

> **Atenção à grafia:** o pedido do pagador é `SLDB` na `pain.011` e `SLBD` na `camt.055`.

## Rejeições na `pain.014`

Significados conforme o CAT. A coluna "Rejeita a cobrança?" vem do MPI: "Não" indica que só a tentativa é rejeitada. Os itens marcados vêm da versão 2.11.0, de 18/12/2026, posterior à do notebook.

| Código | Significado | Rejeita a cobrança? |
|---|---|---|
| `AB10` | Erro no PSP pagador | Não |
| `AC05` | Conta do pagador encerrada | Sim |
| `AC06` | Conta do pagador bloqueada | Não |
| `AM02` | Valor acima do máximo definido pelo pagador | Não |
| `AM09` | Valor diferente do estabelecido na recorrência | Sim |
| `CRNC` | CNPJ do recebedor diferente do que consta na recorrência | Sim (MPI 2.11.0) |
| `DENC` | CPF/CNPJ do pagador diferente do que consta na recorrência | Sim |
| `DTED` | Vencimento incompatível com a periodicidade ou com as regras do produto | Sim |
| `DTNT` | Nova tentativa fora do limite de dias (a partir de D+8) | Não |
| `FCD1` | `pain.013` recebida com mais de 10 dias de antecedência | Não (MPI 2.11.0) |
| `FCD2` | `pain.013` recebida com menos de 2 dias de antecedência | Sim (MPI 2.11.0) |
| `GRER` | Erro genérico, só quando nenhum outro código se aplica | Sim (MPI 2.11.0) |
| `IRNT` | A recorrência não permite novas tentativas | Não |
| `MIDI` | `idRec` inexistente ou incorreto | Sim |
| `MSUC` | Recorrência com status diferente de `CFDB` | Sim |
| `NIEC` | A cobrança já tem ordem agendada, ainda não enviada ao SPI | Não |
| `NIPA` | Pagamento já efetivado | Não |
| `NITX` | Nova instrução não corresponde a uma cobrança anterior (só `NTAG` e `RIFL`) | Sim |
| `QUNT` | Mais de 3 novas tentativas em 7 dias | Não |
| `UDEI` | CPF/CNPJ do devedor incorreto | Sim |

Mudanças que afetam implementações baseadas em documentos antigos:

- **`CRNC`** entrou na versão 5.11.1. O Guia 1.2, anterior a ela, manda usar `AB10` de forma provisória para esse caso.
- **`FBRD`** foi excluído da `pain.014` na versão 5.11.1, que incluiu `FCD1` e `FCD2` para os prazos de antecedência. Continua na `camt.029`, para cancelamento recebido após as 22h da véspera.
- **`DS27` e `RC09`** foram excluídos da `pain.014` na versão 5.13.1. O MPI do notebook ainda os lista.

## Rejeições na `pacs.002`

Códigos mais ligados ao Pix Automático. A lista completa está na planilha `PACS002.xlsx` do CAT.

| Código | Significado |
|---|---|
| `UPAY` | Pagamento indevido por falta de recorrência válida. O PSP pagador pode dar baixa na autorização (FAQ 5.7) |
| `CN01` | Agendamento já cancelado, com cancelamento confirmado (`ACCR`) |
| `INDT` | Conteúdo incompatível com a cobrança ou com a `pain.013` que a originou |
| `DUPL` | Pagamento em duplicidade, com o mesmo identificador de conciliação |
| `DU03` | Cobrança já liquidada por outro arranjo, como boleto |
| `AM02` | Valor acima do limite para o tipo de conta creditada |
| `AB03` | Tempo esgotado no SPI |
| `AB09` | Erro no PSP recebedor |
| `AB11` | Tempo esgotado no participante que emitiu a ordem |
| `DS27` | Participante não cadastrado ou ainda não operante no SPI |
| `ED05` | Erro genérico no processamento |

- `AM02` tem sentidos diferentes: na `pain.014` é o valor máximo do pagador; na `pacs.002`, o limite da conta creditada.
- `DS24`, citado em versões antigas, foi excluído da `pacs.002` na versão 5.09.1.
- Não devem ser rejeitados com `UPAY` os pagamentos previstos para o dia do cancelamento, nem os do dia seguinte quando o cancelamento ocorreu após as 22h (FAQ 4.10).

## Como o recebedor sabe se foi pago

- **Pago:** o PSP recebedor recebe a `pacs.008` e a `pacs.002` de sucesso.
- **Não pago:** não há mensagem específica quando a ordem nem saiu para o SPI. A ponta recebedora descobre por conciliação, após as 21h (FAQ 7.5).
