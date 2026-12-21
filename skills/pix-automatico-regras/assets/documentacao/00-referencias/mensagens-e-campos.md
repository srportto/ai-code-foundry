---
titulo: Mensagens e campos
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Mensagens e campos

**Usado em:** [01-autorizacao/direto-jornada-01.md](../01-autorizacao/direto-jornada-01.md), [01-autorizacao/direto-jornada-02.md](../01-autorizacao/direto-jornada-02.md), [01-autorizacao/direto-jornada-03.md](../01-autorizacao/direto-jornada-03.md), [01-autorizacao/direto-jornada-04.md](../01-autorizacao/direto-jornada-04.md), [01-autorizacao/indireto.md](../01-autorizacao/indireto.md), [02-gestao-autorizacao/direto.md](../02-gestao-autorizacao/direto.md), [02-gestao-autorizacao/indireto.md](../02-gestao-autorizacao/indireto.md), [03-agendamento/direto.md](../03-agendamento/direto.md), [03-agendamento/indireto.md](../03-agendamento/indireto.md), [03-agendamento/open-finance.md](../03-agendamento/open-finance.md), [04-gestao-agendamento/direto.md](../04-gestao-agendamento/direto.md), [04-gestao-agendamento/indireto.md](../04-gestao-agendamento/indireto.md), [05-efetivacao/devolucao-e-med.md](../05-efetivacao/devolucao-e-med.md), [05-efetivacao/direto.md](../05-efetivacao/direto.md), [05-efetivacao/indireto.md](../05-efetivacao/indireto.md) e [05-efetivacao/open-finance.md](../05-efetivacao/open-finance.md). Para rever este arquivo, veja [como atualizar](como-atualizar.md).

Resumo das regras do Catálogo do SPI 5.13.2. A planilha completa de cada mensagem está em docs/01-todos-books-spi/v5.13.2/xlsx (`docs/01-todos-books-spi/v5.13.2/xlsx`), e os XMLs de exemplo, em exemplos (`docs/01-todos-books-spi/v5.13.2/exemplos`).

## Mapa das mensagens

| Mensagem | Para que serve | De → para | Resposta | Canal |
|---|---|---|---|---|
| `pain.009` | Pedir a autorização (jornada 1) | Recebedor → pagador | `pain.012` | Primário |
| `pain.012` | Confirmar, recusar ou responder | Os dois sentidos | Depende do caso | Primário |
| `pain.011` | Cancelar a autorização ou o pedido | Os dois sentidos | `pain.012` | Primário |
| `pain.013` | Enviar a cobrança para agendar | Recebedor → pagador | `pain.014` | Secundário |
| `pain.014` | Aceitar ou recusar o agendamento | Pagador → recebedor | Não há | Secundário |
| `camt.055` | Cancelar um agendamento | Os dois sentidos | `camt.029` | Primário |
| `camt.029` | Responder ao cancelamento | Quem recebeu a `camt.055` | Não há | Primário |
| `pacs.008` | Ordem de pagamento | Pagador → SPI → recebedor | `pacs.002` | Secundário |
| `pacs.002` | Aceite, recusa ou liquidação | Recebedor → SPI → os dois | Não há | Secundário |
| `pacs.004` | Devolver um pagamento já liquidado (MED: golpe, ou falha operacional) | Recebedor → SPI → pagador | `pacs.002` | Primário |
| `trck.002` | Informar pagamento feito fora do SPI | PSP ou liquidante → BCB | `camt.025` | Secundário |

## Regras que valem para todas

- **Datas com hora** vão em UTC. **Datas sem hora** seguem o horário de Brasília.
- **CPF** tem 11 dígitos e **CNPJ** tem 14 caracteres, que podem ser **letras ou números**. Sem pontos ou traços.
- **Valor:** em `BRL`, com 2 casas decimais e ponto.
- **Campos de participante do usuário:** levam o ISPB do PSP **onde está a conta**, seja ele direto ou indireto.
- **Devedor:** só é preenchido se for diferente do pagador. Nesse caso, nome e CPF ou CNPJ são obrigatórios.

## `pain.013`: instrução de pagamento

| Campo | Tag | Obrigatório? | Regra |
|---|---|---|---|
| `idMensagem` | `MsgId` | Sim | Único. Ver [identificadores](identificadores.md) |
| `dataHoraCriacaoParaEmissao` | `CreDtTm` | Sim | UTC |
| `quantidadeTransacoes` | `NbOfTxs` | Sim | De 1 a **500** |
| `iniciadorDoAgendamento` | `InitgPty` | Sim | 14 zeros |
| `idConciliacaoRecebedor` | `PmtInfId` | Sim | `txid`, de 26 a 35 caracteres |
| `metodoDePagamento` | `PmtMtd` | Sim | `TRF` |
| `dataHoraRecebimentoPeloParticipanteDoUsuarioRecebedor` | `ReqdExctnDt` | **Só em `AGND`** | Quando o PSP recebeu a cobrança da empresa. Em `RIFL` e `NTAG`, não preencher |
| `dataDeVencimento` | `XpryDt` | Sim | Vencimento **da cobrança**, em Brasília |
| `cpfCnpjUsuarioPagador` | `Dbtr` | Sim | Igual ao da autorização |
| `participanteDoUsuarioPagador` | `DbtrAgt` | Sim | ISPB do PSP do pagador |
| `nomeDevedor`, `cpfCnpjDevedor` | `UltmtDbtr` | Só se diferente do pagador | Igual ao da autorização |
| `idFimAFim` | `EndToEndId` | Sim | Leva a **data agendada** e 15:00 UTC |
| `prioridadePagamento` | `InstrPrty` | Sim | `NORM` |
| `tipoPrioridadePagamento` | `SvcLvl` | Sim | `PAGAGD` |
| `formaDeIniciacao` | `LclInstrm` | Sim | `AUTO` |
| `valor` | `InstdAmt` | Sim | Igual ao da `pacs.008` |
| `participanteTarifado` | `ChrgBr` | Sim | `SLEV` |
| `idRecorrencia` | `MndtId` | Sim | O da `pain.012` original |
| `participanteDoUsuarioRecebedor` | `CdtrAgt` | Sim | ISPB do PSP do recebedor |
| `cpfCnpjUsuarioRecebedor` | `Cdtr` | Sim | Só CNPJ |
| `contaUsuarioRecebedor`, `agenciaUsuarioRecebedor`, `tipoContaUsuarioRecebedor` | `CdtrAcct` | Conta e tipo, sim. Agência, se houver | Ver [tipos de conta](tipos-de-conta.md) |
| `finalidadeDoAgendamento` | `Purp` | Sim | `AGND`, `RIFL` ou `NTAG` |
| `tributo` | `Tax` | Não | Split tributário |
| `informacoesEntreUsuarios` | `Ustrd` | Se a empresa informar | Até 140 caracteres. O cliente vê como "Descrição" |

## `pain.014`: resposta ao agendamento

| Campo | Tag | Obrigatório? | Regra |
|---|---|---|---|
| `idMensagemOriginal` | `OrgnlMsgId` | Sim | **32 zeros**, e não o ID da `pain.013` |
| `tipoMensagemOriginal` | `OrgnlMsgNmId` | Sim | 8 zeros |
| `idConciliacaoRecebedorOriginal` | `OrgnlPmtInfId` | Sim | `txid` da `pain.013` |
| `idFimAFimOriginal` | `OrgnlEndToEndId` | Sim | E2E da `pain.013`. É o que liga a resposta ao pedido |
| `situacaoDoAgendamento` | `TxSts` | Sim | `ACSP` (aceito) ou `RJCT` (recusado) |
| `codigoDeErro` | `Rsn` | Só na recusa | Ver [códigos](codigos-de-erro.md#pain014-recusa-do-agendamento) |
| `dataHoraAceitacaoOuRejeicaoDoAgendamento` | `DbtrDcsnDtTm` | Sim | UTC |
| `participanteDoUsuarioRecebedor`, `cpfCnpjUsuarioRecebedor` | `CdtrAgt`, `Cdtr` | Sim | Os da `pain.013` |

## `camt.055`: cancelamento de agendamento

| Campo | Regra |
|---|---|
| `participanteSolicitanteDoCancelamento` | PSP do lado que teve a iniciativa |
| `participanteDestinatarioDoCancelamento` | PSP do outro lado |
| `idCancelamentoAgendamento` | Começa com `CA` |
| `idConciliacaoRecebedorOriginal`, `idFimAFimOriginal` | Os da `pain.013` |
| `cpfCnpjUsuarioSolicitanteDoCancelamento` | De quem iniciou: cliente, empresa ou PSP |
| `motivoDoCancelamento` | Ver [códigos](codigos-de-erro.md#camt055-motivo-do-cancelamento) |
| `tipoSolicitacaoOuInformacao` | `DHIP`: o PSP do pagador **informa**. `DHSR`: o PSP do recebedor **solicita** |
| `dataHoraDaSolicitacaoOuInformacao` | UTC |

## `camt.029`: resposta ao cancelamento

| Campo | Regra |
|---|---|
| `participanteAtualizaSolicitacaoDoCancelamento`, `participanteRecebeAtualizacaoDoCancelamento` | Os da `camt.055`, **invertidos** |
| `statusDaSolicitacao` | `INFO` |
| `idCancelamentoAgendamentoOriginal`, `idConciliacaoRecebedorOriginal`, `idFimAFimOriginal` | Os da `camt.055` |
| `statusDoCancelamento` | `ACCR` (aceito) ou `RJCR` (recusado) |
| `codigoDeRejeicaoDoCancelamento` | Só com `RJCR` |
| `tipoAceitacaoOuRejeicao` | `DHAC` (aceite) ou `DHRC` (recusa) |

## `pain.009`: pedido de autorização

| Campo | Obrigatório? | Regra |
|---|---|---|
| `idRecorrencia`, `idSolicitacaoRecorrencia` | Sim | Ver [identificadores](identificadores.md) |
| `tipoRecorrencia` | Sim | `RCUR` |
| `tipoFrequencia` | Sim | `WEEK`, `MNTH`, `QURT`, `MIAN` ou `YEAR` |
| `dataInicialRecorrencia` | Sim | Abre o primeiro ciclo |
| `dataFinalRecorrencia` | Só se houver prazo | Sem prazo, não preencher |
| `indicadorObrigatorio` | Sim | `false` |
| `valor` | Só se for fixo | Maior que zero |
| `pisoValorMaximo` | Não | Menor valor máximo que o cliente pode definir. Proibido com valor fixo |
| `IndicadorPisoValorMaximo` | Só com o piso | `true` |
| `nomeUsuarioRecebedor`, `cpfCnpjUsuarioRecebedor` | Sim | Dados do CNPJ na Receita Federal |
| `contaUsuarioPagador`, `cpfCnpjUsuarioPagador` | Sim | Conta que será debitada |
| `numeroContrato` | Sim | Até 35 caracteres |
| `descricao` | Não | Até 35 caracteres. É o objeto do pagamento |
| `tipoSituacaoDaRecorrencia` e `dataHoraTipoSituacaoDaRecorrencia` | Sim | 3 vezes, nesta ordem: `CRTN`, `CRAT` e `EXPR` |

## `pain.012`: resposta da autorização

Repete os dados da recorrência e acrescenta:

| Campo | Obrigatório? | Regra |
|---|---|---|
| `participanteEmissor` | Sim | ISPB do participante **direto** que envia |
| `status` | Sim | `true` ou `false` |
| `motivoRejeicao` | Só com `false` | Ver [códigos](codigos-de-erro.md#pain012-recusa-da-autorização) |
| `idInformacaoStatus` | Sim | Começa com `IS` |
| `idSolicitacaoOriginal` | Quando responde a outra mensagem | ID da `pain.009`, da `pain.011` ou da `pain.012` com `CFDB` |
| `statusRecorrencia` | Só com `true` | `PDNG`, `CFDB` ou `CCLD` |
| `codMunIBGE` | Sim | Município do pagador. `0000000` se não souber. Serve para achar os **feriados locais** |
| `tipoSituacaoDaRecorrencia` | Sim | `CRTN`, `UPDT` e `AUT1` a `AUT4`, conforme a jornada |

## `pain.011`: cancelamento da autorização

| Campo | Regra |
|---|---|
| `participanteEmissor` | ISPB do participante **direto** que envia |
| `cpfCnpjSolicitanteCancelamento` | De quem pediu |
| `motivoCancelamento` | Ver [códigos](codigos-de-erro.md#pain011-motivo-do-cancelamento) |
| `idRecorrencia` | O original |
| `idInformacaoCancelamento` | Começa com `IC` |
| `tipoSituacaoDaRecorrencia` | 2 vezes, nesta ordem: `CRTN` e `CLTN` |

## `pacs.008`: o que é próprio do Pix Automático

| Campo | Regra |
|---|---|
| `formaDeIniciacao` | `AUTO` |
| `finalidadeDaTransacao` | `IPAY`. **Não** repita `AGND`, `RIFL` ou `NTAG` |
| `prioridadePagamento` e `tipoPrioridadePagamento` | `NORM` e `PAGAGD` |
| `idFimAFim`, `valor` e dados do recebedor | Iguais aos da `pain.013` |
| `idConciliacaoRecebedor` | `txid` da `pain.013`. Com PSI, **não preencher** |
| `cnpjIniciadorPagamento` | Obrigatório só com PSI |
| `dataHoraRecebimentoPeloParticipanteDoUsuarioPagador` | Quando chegou a `pain.013` ou o pedido do PSI |
| `idContaTransacional` | Chave Pix. Com `AUTO`, **não preencher** |

A mesma `pacs.008` é usada com a finalidade `REFU` quando o PSP do recebedor reembolsa o do pagador, no MED do Pix Automático.

## `pacs.004`: devolução de pagamento liquidado

A `pacs.004` devolve um pagamento que já foi liquidado. No Pix Automático, ela aparece no **golpe** (motivo `FR01`).
Na **cobrança indevida** por erro do PSP do pagador, o reembolso é feito por `pacs.008` com `REFU`, e não por `pacs.004`
(ver a seção 17.3 do manual do DICT e a D13). Pela regra do catálogo, a `pacs.004` é sempre primária.

| Campo | Regra |
|---|---|
| `idOperacao` (`RtrId`) | 32 caracteres: `D`, ISPB do agente que gerou (8), `yyyyMMddHHmm` em UTC (12, com tolerância de 12 horas) e sequencial (11). Único, nunca repetido. É a chave de idempotência |
| `idFimAFim` (`OrgnlEndToEndId`) | Obrigatório. É o E2E da `pacs.008` original |
| `valor` (`RtrdIntrBkSttlmAmt`) | Moeda `BRL` obrigatória. Até 18 dígitos, com 2 casas decimais |
| `codigoDevolucao` (`Code`) | Obrigatório. Domínio da tabela abaixo |
| `motivoDevolucao` (`AdditionalInformation`) | Opcional, texto livre de até 105 caracteres |
| `informacoesEntreUsuarios` (`Unstructured`) | Até 140 caracteres. Obrigatório quando o debitado acrescenta texto descritivo |
| `participanteDoUsuarioPagador` (`DbtrAgt`) | ISPB de 8 caracteres do PSP onde fica a conta debitada |
| `participanteDoUsuarioRecebedor` (`CdtrAgt`) | ISPB de 8 caracteres do PSP onde fica a conta creditada |
| `quantidadeTransacoes` (`NbOfTxs`) | Mínimo 1 |
| `metodoLiquidacao` (`SttlmMtd`) | `CLRG` |
| `prioridadePagamento` (`SttlmPrty`) | `HIGH`, quando o recebedor pede devolução imediata. `NORM`, quando a devolução é postergada, ou atrasada por prevenção a fraude |
| `participanteTarifado` (`ChrgBr`) | `SLEV` |
| `dataHoraCriacaoParaEmissao` (`CreDtTm`) | Em UTC |

**Códigos de devolução** (domínio do catálogo; só estes dois aparecem no Pix Automático):

| Código | Nome no catálogo | Quando usar |
|---|---|---|
| `BE08` | BankError | Falha operacional. O catálogo manda usar quando o PSP do pagador pede por falha operacional dele, ou quando o recebedor devolve por falha nos próprios sistemas. Ver a D13 |
| `FR01` | Fraud | Fundada suspeita de fraude. Iniciada pelo PSP do recebedor no MED, ou pelo PSP do pagador com esse motivo. No Pix Automático, é o caso do golpe |

Os códigos `MD06` (devolução pedida pelo recebedor) e `SL02` (Pix Saque e Pix Troco) estão no catálogo, mas não se aplicam ao Pix Automático.

**Idempotência:** a chave é `IdOperacao`. A mesma operação reenviada recebe a mesma resposta. Identificador repetido
com conteúdo diferente gera erro. Na devolução, a janela é de 24 horas.

## Fontes

- Catálogo do SPI 5.13.2, uma planilha por mensagem. Para a `pacs.004`, a planilha `PACS004.xlsx` (aba de campos e aba de domínios), com o XSD `pacs.004.spi.1.5`.
- Manual Operacional do DICT 8.5, seções 17.1 (falha operacional) e 17.3 (Pix Automático).
- Catálogo de Serviços do SFN: canal de cada mensagem e idempotência.
- Catálogo de Serviços do SFN 5.13, Volume VI.
- Manual de Fluxos 2.1, seções 3.1 e 5.
- Manual de Padrões 2.11.0, Anexo IV, seção 2.3.9, e Anexo V.
- IN BCB 513/2024, art. 5º, § 10, e art. 7º, §§ 17 e 18.
