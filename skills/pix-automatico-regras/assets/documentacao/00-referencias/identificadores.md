---
titulo: Identificadores
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Identificadores

**Usado em:** [01-autorizacao/direto-jornada-01.md](../01-autorizacao/direto-jornada-01.md), [01-autorizacao/open-finance.md](../01-autorizacao/open-finance.md), [02-gestao-autorizacao/direto.md](../02-gestao-autorizacao/direto.md), [03-agendamento/direto.md](../03-agendamento/direto.md) e [03-agendamento/indireto.md](../03-agendamento/indireto.md). Para rever este arquivo, veja [como atualizar](como-atualizar.md).

Todos diferenciam maiúsculas de minúsculas.

## Resumo

| Identificador | Nome no Catálogo | Identifica | Tamanho | Quem gera | Vale por |
|---|---|---|---|---|---|
| `idRec` | `idRecorrencia` | A autorização | 29 | PSP do recebedor ou PSI | Toda a autorização |
| `idSolicRec` | `idSolicitacaoRecorrencia` | O pedido de autorização (jornada 1) | 29 | PSP do recebedor | Uma `pain.009` |
| `txid` | `idConciliacaoRecebedor` | A **cobrança** | 26 a 35 | Recebedor ou PSP dele | A cobrança e todas as tentativas dela |
| `EndToEndId` (E2E) | `idFimAFim` | O **pagamento** | 32 | PSP do recebedor ou PSI | Uma tentativa |
| Cancelamento de agendamento | `idCancelamentoAgendamento` | O pedido de cancelamento | 29 | Quem envia a `camt.055` | Uma `camt.055` |
| Cancelamento de autorização | `idInformacaoCancelamento` | O cancelamento | 29 | Quem envia a `pain.011` | Uma `pain.011` |
| Status da autorização | `idInformacaoStatus` | A resposta | 29 | Quem envia a `pain.012` | Uma `pain.012` |
| Mensagem | `idMensagem` | A mensagem | 32 | Participante direto | Uma mensagem |

## Formatos

| Identificador | Formato | Exemplo |
|---|---|---|
| `idRecorrencia` | `R` ou `C` + `R` ou `N` + ISPB (8) + `yyyyMMdd` + 11 caracteres | `RR2222222220270110abcde123456` |
| `idSolicitacaoRecorrencia` | `SC` + ISPB (8) + `yyyyMMdd` + 11 caracteres | `SC2222222220270110abcde123456` |
| `idConciliacaoRecebedor` | 26 a 35 letras e números, sem símbolos | `CONTRATO87435ciclo202705x1` |
| `idFimAFim` | `E` + ISPB (8) + `yyyyMMddHHmm` em UTC + 11 caracteres | `E22222222202705171500abcde123456` |
| `idCancelamentoAgendamento` | `CA` + ISPB (8) + `yyyyMMdd` + 11 caracteres | `CA1111111120270517abcde123456` |
| `idInformacaoCancelamento` | `IC` + ISPB (8) + `yyyyMMdd` + 11 caracteres | `IC1111111120270517abcde123456` |
| `idInformacaoStatus` | `IS` + ISPB (8) + `yyyyMMdd` + 11 caracteres | `IS1111111120270110abcde123456` |
| `idMensagem` | `M` + ISPB (8) + 23 caracteres | `M22222222abcdefghij0123456789abc` |

Nos exemplos, `11111111` é o PSP do pagador, e `22222222`, o do recebedor.

### O que dizem as duas primeiras letras do `idRecorrencia`

| Início | Criada por | Permite nova tentativa após o vencimento? |
|---|---|---|
| `RR` | Pix | Sim |
| `RN` | Pix | Não |
| `CR` | Open Finance | Sim |
| `CN` | Open Finance | Não |

## `txid` e `EndToEndId` no agendamento

- O **`txid`** responde "qual conta está sendo cobrada?". Ele nasce com a cobrança e não muda.
- O **`EndToEndId`** responde "qual pagamento é este?". Cada `pain.013` tem o seu, repetido na `pacs.008`.

| | `AGND` | `RIFL` | `NTAG` |
|---|---|---|---|
| `txid` | Novo | O mesmo | O mesmo |
| `EndToEndId` | Novo | Novo | Novo |
| Data dentro do `EndToEndId` | Data prevista do pagamento | O mesmo dia | A nova data |

**O horário do E2E é fixo.** No Pix Automático, use a data agendada com **15:00 UTC**, que é meio-dia em Brasília. O SPI aceita 12 horas de diferença para mais ou para menos, e isso cobre o dia inteiro.

**Quando o E2E pode ser usado de novo?**

| Situação | Pode repetir? |
|---|---|
| A ordem ainda não foi ao SPI (faltou saldo ou limite) | Sim, no mesmo dia |
| A ordem foi ao SPI e falhou | **Não.** É preciso uma nova `pain.013` (`RIFL`) |
| Nova data (`NTAG`) | Não |

## Evitar duplicidade

O Catálogo define qual identificador usar para reconhecer uma mensagem repetida:

| Mensagem | Chave |
|---|---|
| `pain.013` e `pacs.008` | `idFimAFim` |
| `pain.014` e `pacs.002` | `idFimAFimOriginal` |
| `pain.009` | `idSolicitacaoRecorrencia` |
| `pain.011` | `idInformacaoCancelamento` |
| `pain.012` | `idInformacaoStatus` |
| `camt.055` | `idCancelamentoAgendamento` |

## Fontes

- Catálogo do SPI 5.13.2, regras de campo de cada mensagem.
- Catálogo de Serviços do SFN, Volume VI, seção de idempotência.
- Manual de Fluxos 2.1, seção 5.2.2.1.
- Manual de Padrões 2.11.0, Anexo IV, seções 4.3.2 e 4.3.3.
