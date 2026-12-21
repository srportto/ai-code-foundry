---
titulo: Códigos de erro
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Códigos de erro

**Usado em:** [01-autorizacao/direto-jornada-01.md](../01-autorizacao/direto-jornada-01.md), [01-autorizacao/direto-jornada-02.md](../01-autorizacao/direto-jornada-02.md), [01-autorizacao/direto-jornada-03.md](../01-autorizacao/direto-jornada-03.md), [01-autorizacao/direto-jornada-04.md](../01-autorizacao/direto-jornada-04.md), [01-autorizacao/open-finance.md](../01-autorizacao/open-finance.md), [02-gestao-autorizacao/direto.md](../02-gestao-autorizacao/direto.md), [02-gestao-autorizacao/open-finance.md](../02-gestao-autorizacao/open-finance.md), [03-agendamento/direto.md](../03-agendamento/direto.md), [03-agendamento/open-finance.md](../03-agendamento/open-finance.md), [04-gestao-agendamento/direto.md](../04-gestao-agendamento/direto.md), [04-gestao-agendamento/open-finance.md](../04-gestao-agendamento/open-finance.md), [05-efetivacao/devolucao-e-med.md](../05-efetivacao/devolucao-e-med.md), [05-efetivacao/direto.md](../05-efetivacao/direto.md), [05-efetivacao/indireto.md](../05-efetivacao/indireto.md) e [05-efetivacao/open-finance.md](../05-efetivacao/open-finance.md). Para rever este arquivo, veja [como atualizar](como-atualizar.md).

O mesmo código pode ter sentidos diferentes em cada mensagem. Procure sempre pela mensagem.

## `pain.014`: recusa do agendamento

Quem preenche é sempre o PSP do pagador. Todo código recusa a tentativa, e alguns recusam também a **cobrança inteira**.

| Código | Significado | Recusa a cobrança? |
|---|---|---|
| `AB10` | Erro no PSP do pagador | Não |
| `AC05` | Conta do pagador encerrada | **Sim** |
| `AC06` | Conta do pagador bloqueada | Não |
| `AM02` | Valor acima do máximo definido pelo cliente | Não |
| `AM09` | Valor diferente do fixado na autorização | **Sim** |
| `CRNC` | CNPJ da empresa diferente do da autorização | **Sim** |
| `DENC` | CPF ou CNPJ do pagador diferente do da autorização | **Sim** |
| `DTED` | Vencimento incompatível com a periodicidade ou com as regras do produto | **Sim** |
| `DTNT` | `NTAG` fora do prazo de 7 dias | Não |
| `FCD1` | `pain.013` com mais de 10 dias de antecedência | Não |
| `FCD2` | `pain.013` com menos de 2 dias de antecedência | **Sim** |
| `GRER` | Erro genérico, só se nenhum outro servir | **Sim** |
| `IRNT` | A autorização não permite `NTAG` | Não |
| `MIDI` | `idRecorrencia` inexistente ou incorreto | **Sim** |
| `MSUC` | Autorização sem o status `CFDB` | **Sim** |
| `NIEC` | A mesma cobrança já tem ordem agendada, ainda não enviada | Não |
| `NIPA` | A cobrança já foi paga | Não |
| `NITX` | `RIFL` ou `NTAG` com `txid` sem cobrança anterior | **Sim** |
| `QUNT` | Mais de 3 `NTAG` em 7 dias | Não |
| `UDEI` | CPF ou CNPJ do devedor incorreto | **Sim** |

## `camt.055`: motivo do cancelamento

| Código | Significado | Quem usa |
|---|---|---|
| `ACCT` | Conta encerrada | Os dois PSPs |
| `BLCK` | Conta bloqueada | Os dois PSPs |
| `CCLD` | A autorização foi cancelada | Só o PSP do pagador |
| `FAIL` | Falha na liquidação. Abre caminho para a `RIFL` | Só o PSP do pagador |
| `OTHR` | Outros motivos | Os dois PSPs |
| `SLBD` | Pedido do cliente pagador | PSP do pagador |
| `SLCR` | Pedido da empresa | PSP do recebedor |

Atenção: o pedido do pagador é `SLBD` na `camt.055` e `SLDB` na `pain.011`.

## `camt.029`: recusa do cancelamento

| Código | Significado | Quem preenche |
|---|---|---|
| `AB09` | Erro no PSP do recebedor | PSP do recebedor |
| `AB10` | Erro no PSP do pagador | PSP do pagador |
| `CH16` | `txid` diferente do original | Os dois |
| `CRNC` | CNPJ da empresa não confere | Os dois |
| `DENC` | CPF ou CNPJ do pagador não confere | Os dois |
| `FBRD` | Pedido da empresa chegou depois das 22h da véspera | PSP do pagador |
| `FF08` | E2E diferente do original | Os dois |
| `PRJL` | O pagamento já foi concluído | Os dois |

## `pain.012`: recusa da autorização

| Código | Significado | Quem preenche |
|---|---|---|
| `AC01` | Conta não localizada ou de outra pessoa | PSP do pagador |
| `AC04` | Conta encerrada | PSP do pagador |
| `AC06` | Conta bloqueada | PSP do pagador |
| `AM05` | Pedido repetido | PSP do pagador |
| `AP01` | Datas de atualização divergentes | Os dois |
| `AP02` | CPF ou CNPJ do pagador não confere | Os dois |
| `AP03` | Agência não localizada | PSP do pagador |
| `AP04` | `idRecorrencia` inválido | Os dois |
| `AP05` | Status da recorrência inconsistente | PSP do recebedor |
| `AP06` | CNPJ da empresa não confere | Os dois |
| `AP07` | Confirmação depois do prazo ou do cancelamento | PSP do recebedor |
| `AP08` | Pagamento imediato não identificado. Só na jornada 3 | PSP do recebedor |
| `AP09` | Pedido a cancelar não identificado | PSP do pagador |
| `AP10` | Quem pediu o cancelamento não confere | Os dois |
| `AP11` | PSP do pagador não confere | Os dois |
| `AP12` | PSP do recebedor não confere | Os dois |
| `AP13` | Cliente não reconhece a empresa | PSP do pagador |
| `AP14` | Cliente não quer o Pix Automático | PSP do pagador |
| `AP15` | O PSP não oferece a pessoa jurídica | PSP do pagador |
| `CH16` | Conteúdo incorreto | Os dois |
| `MD01` | A recorrência a cancelar não existe | Os dois |
| `MD20` | A recorrência a cancelar já expirou | Os dois |
| `SA01` | Conta-salário | PSP do pagador |

## `pain.011`: motivo do cancelamento

| Código | Significado |
|---|---|
| `ACCL` | Conta encerrada |
| `CPCL` | Empresa encerrada |
| `DCSD` | Falecimento do pagador |
| `ERSL` | Erro no pedido, ainda pendente |
| `FRUD` | Suspeita de fraude |
| `NRES` | Sem resposta à `pain.009` no prazo |
| `OTHS` | Outros motivos |
| `PCFD` | A mesma recorrência foi confirmada por outra jornada |
| `SJUD` | Ordem judicial |
| `SLCR` | Pedido da empresa |
| `SLDB` | Pedido do pagador |

## `pacs.002`: recusa do pagamento

Só os códigos mais ligados ao Pix Automático. A lista completa está na planilha `PACS002.xlsx`.

| Código | Significado | Quem gera |
|---|---|---|
| `AB03` | Tempo esgotado no SPI | SPI |
| `AB09` | Erro no PSP do recebedor | PSP do recebedor |
| `AB11` | Tempo esgotado no PSP do pagador | SPI |
| `AC03`, `AC06`, `AC07`, `AC14` | Conta da empresa inválida, bloqueada, encerrada ou de tipo errado | PSP do recebedor |
| `AG12` | O pagamento deveria ter sido feito fora do SPI | SPI |
| `AGNT` | O participante direto não é o liquidante do PSP do pagador | SPI |
| `AM04` | Falta saldo na **Conta PI**, e não na do cliente | SPI |
| `BE15` | `txid` ausente ou incorreto | PSP do recebedor |
| `CN01` | O agendamento já tinha sido cancelado | PSP do recebedor |
| `DS02` | Envio de Pix bloqueado pelo próprio PSP no SPI | SPI |
| `DS04` | Recusado pelo PSP do recebedor | PSP do recebedor |
| `DU03` | A cobrança já foi paga por outro meio, como boleto | PSP do recebedor |
| `DUPL` | Pagamento repetido, com o mesmo `txid` | PSP do recebedor |
| `ED05` | Erro genérico no processamento | SPI ou PSP do recebedor |
| `FRAD` | Suspeita fundada de fraude | PSP do recebedor |
| `INDT` | Dados diferentes dos da `pain.013` | PSP do recebedor |
| `UPAY` | Não há recorrência válida | PSP do recebedor |

## API do Open Finance: recusa do pagamento

Vale para a API Pagamentos Automáticos 2.2.1. "Quando" diz se o erro aparece ao agendar, no dia do pagamento ou nos dois.

| Código | Significado | Quando | Conta como tentativa? | Tentar no mesmo dia? | Novo E2E? |
|---|---|---|---|---|---|
| `NAO_INFORMADO` | Motivo não revelado | Os dois | Sim | Sim | **Sim** |
| `PAGAMENTO_RECUSADO_SPI` | Recusa do SPI | Dia | Sim | Sim | **Sim** |
| `FALHA_INFRAESTRUTURA_SPI` | Falha na consulta ao SPI | Dia | Sim | Sim | **Sim** |
| `FALHA_INFRAESTRUTURA_ICP` | Falha na consulta à ICP | Dia | Sim | Sim | **Sim** |
| `FALHA_INFRAESTRUTURA_PSP_RECEBEDOR` | Falha na comunicação com o PSP do recebedor | Dia | Sim | Sim | **Sim** |
| `SALDO_INSUFICIENTE` | Falta de saldo | Dia | Sim | Sim | Não |
| `VALOR_ACIMA_LIMITE` | Falta de limite | Dia | Sim | Sim | Não |
| `PAGAMENTO_RECUSADO_DETENTORA` | Recusa do PSP do pagador | Os dois | Sim | Sim | Não |
| `FALHA_INFRAESTRUTURA_DETENTORA` | Falha interna do PSP do pagador | Os dois | Sim | Não | Não |
| `LIMITE_VALOR_TRANSACAO_CONSENTIMENTO_EXCEDIDO` | Acima do valor máximo do cliente | Agendar | Sim | Não | Não |
| `DETALHE_TENTATIVA_INVALIDO` | Nova tentativa diferente da original | Agendar | Não | Sim | Não |
| `VALOR_INVALIDO` | Valor não serve para o consentimento | Agendar | Não | Não | Não |
| `PAGAMENTO_DIVERGENTE_CONSENTIMENTO` | Dados diferentes dos do consentimento | Agendar | Não | Não | Não |
| `DETALHE_PAGAMENTO_INVALIDO` | `paymentReference` ou outro detalhe errado | Agendar | Não | Não | Não |
| `CONSENTIMENTO_INVALIDO` | Consentimento encerrado | Os dois | Não se aplica | Não | Não |
| `CONSENTIMENTO_REVOGADO` | Consentimento revogado depois de agendar | Antes do dia | Não se aplica | Não | Não |
| `TITULARIDADE_INCONSISTENTE` | Conta não é mais do CPF ou CNPJ do consentimento | Dia | Não se aplica | Não | Não |
| `LIMITE_TENTATIVAS_EXCEDIDO` | Acabaram as tentativas | Agendar | Não se aplica | Não | Não |
| `FORA_PRAZO_PERMITIDO` | Fora do prazo ou da validade | Agendar | Não se aplica | Não | Não |

"Tentar no mesmo dia" é repetir o **mesmo** pedido na segunda janela. Um pedido recusado ao agendar pode ser corrigido e criado de novo, dentro do prazo de 2 a 10 dias.

O `POST` também pode devolver `PARAMETRO_NAO_INFORMADO`, `PARAMETRO_INVALIDO`, `ERRO_IDEMPOTENCIA` e `CONSENTIMENTO_PENDENTE_AUTORIZACAO`. O `/retry` pode devolver `NAO_PERMITIDO`.

São só das Transferências Inteligentes: `LIMITE_PERIODO_VALOR_EXCEDIDO`, `LIMITE_PERIODO_QUANTIDADE_EXCEDIDO` e `LIMITE_VALOR_TOTAL_CONSENTIMENTO_EXCEDIDO`.

`PERMISSAO_INSUFICIENTE` está na tabela oficial de tentativas, mas, na especificação, só aparece na **edição do consentimento**.

## Códigos que mudam de sentido

| Código | Em uma mensagem | Em outra |
|---|---|---|
| `AM02` | `pain.014`: acima do máximo do cliente | `pacs.002`: acima do limite da conta que recebe |
| `AM09` | `pain.014`: diferente do valor fixo | `pacs.002`: devolução maior que o pagamento |
| `AC06` | `pain.014`: conta do **pagador** | `pacs.002`: conta do **recebedor** |
| `CH16` | `camt.029`: `txid` não confere | `pain.012`: conteúdo incorreto em geral |
| `MD01` | `pain.012`: recorrência não existe | `pacs.002`: facilitador de saque não existe |
| `CCLD` | `camt.055`: motivo do cancelamento | `pain.012`: status da recorrência |

## Fontes

- Catálogo do SPI 5.13.2, tabelas de domínios.
- Manual de Padrões 2.11.0, Anexo IV, seção 3.3.5, para o efeito na cobrança.
- API Pagamentos Automáticos 2.2.1: especificação e [página de tentativas](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/2114126015). A coluna "Quando" é leitura nossa dessas fontes.
