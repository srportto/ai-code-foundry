---
documento: Catálogo de Serviços do SFN (Volumes I a VI)
versao_vigente: "5.13 (mensagens do SPI: 5.13.2)"
data_da_versao: 2026-07-24
data_do_pacote_spi: 2026-10-02
proxima_versao: "5.14, com publicação prevista para 2027-03-25"
verificado_em: 2026-12-20T09:45:28-03:00
fonte: https://www.bcb.gov.br/estabilidadefinanceira/comunicacaodados
leitura: Volume VI integral, exceto os diagramas; Volumes I a V só introdução, índices e lista de grupos
---

# Catálogo de Serviços do SFN

Define as mensagens e os arquivos trocados no SFN. Para o Pix, o que importa é o **Volume VI**, com as mensagens ISO 20022 do SPI.

- **Página de publicação:** [Comunicação eletrônica de dados no SFN](https://www.bcb.gov.br/estabilidadefinanceira/comunicacaodados)
- **Cópias locais das mensagens do SPI:** `docs/01-todos-books-spi` (`docs/01-todos-books-spi`), com as versões 5.07.1, 5.11.1, 5.12.1 e **5.13.2 (vigente)**
- **Cópia local da versão vigente:** Volume I (`docs/00-normas-gerais-vigentes/07-catalogo-de-servicos-do-sfn/Catalogo_de_Servicos_do_SFN_Volume_I_Versao_513.pdf`), Volume II (`docs/00-normas-gerais-vigentes/07-catalogo-de-servicos-do-sfn/Catalogo_de_Servicos_do_SFN_Volume_II_Versao_513.pdf`), Volume III (`docs/00-normas-gerais-vigentes/07-catalogo-de-servicos-do-sfn/Catalogo_de_Servicos_do_SFN_Volume_III_Versao_513.pdf`), Volume IV (`docs/00-normas-gerais-vigentes/07-catalogo-de-servicos-do-sfn/Catalogo_de_Servicos_do_SFN_Volume_IV_Versao_513.pdf`), Volume V (`docs/00-normas-gerais-vigentes/07-catalogo-de-servicos-do-sfn/Catalogo_de_Servicos_do_SFN_Volume_V_Versao_513.pdf`), Volume VI (`docs/00-normas-gerais-vigentes/07-catalogo-de-servicos-do-sfn/Catalogo_de_Servicos_do_SFN_Volume_VI_Versao_513.pdf`)

## Volumes

| Volume | Conteúdo | Grupos de serviços |
|---|---|---|
| [I](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Catalogos/Catalogo_de_Servicos_do_SFN_Volume_I_Versao_513.pdf) | Mensagens do STR e de serviços do BCB | CIR, CMP, LFL, LPI, RCO, RDC, SEL, SLB, SME, SML, STR |
| [II](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Catalogos/Catalogo_de_Servicos_do_SFN_Volume_II_Versao_513.pdf) | Mensagens de câmaras e prestadores | BMC, CSD, CTP, DDA, LDL, LTR, PAG, SLC, TES |
| [III](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Catalogos/Catalogo_de_Servicos_do_SFN_Volume_III_Versao_513.pdf) | Serviços genéricos e outros | CAM, CCR, CCS, COR, CQL, ECR, GEN, LEI, PTX, SRC |
| [IV](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Catalogos/Catalogo_de_Servicos_do_SFN_Volume_IV_Versao_513.pdf) | Dicionários, referências cruzadas e fluxos | Todos |
| [V](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Catalogos/Catalogo_de_Servicos_do_SFN_Volume_V_Versao_513.pdf) | Arquivos autorizados | CCS, CIR, CMP, CQL, CTP, DDA, GEN, LFL, PAG, PTX, SEL, SLC, STR, TES |
| [**VI**](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Catalogos/Catalogo_de_Servicos_do_SFN_Volume_VI_Versao_513.pdf) | **Pagamentos instantâneos (SPI)** | Mensagens ISO 20022 |

Os Volumes II e IV foram atualizados em 11/09/2026, com ajustes em mensagens BMC.

## Cronograma

| Versão | Etapa | Data |
|---|---|---|
| 5.12 | SPI em produção | 28/06/2026 |
| 5.13 | Homologação | 13/10/2026 |
| 5.13 | Produção MES e SPB, exceto DDA e CAM | 24/10/2026 |
| **5.13** | **Produção SPI** | **25/10/2026** |
| 5.13 | Produção CAM | 05/12/2026 |
| 5.13 | Produção DDA | A definir pela Núclea |
| 5.14 | Publicação | 25/03/2027 |
| 5.14 | CAM e BMC | 22/05/2027 |
| 5.14 | Homologação SPI | 14/06/2027 |
| 5.14 | Produção MES e SPB | 26/06/2027 |
| 5.14 | Produção SPI | 27/06/2027 |

Fontes: Comunicados BCB 45.630 e 46.329 (versão 5.13) e 46.472 (versão 5.14).

# Volume VI: mensagens do SPI

## Mensagens por finalidade

| Finalidade | Mensagens | Quem emite |
|---|---|---|
| Erros de comunicação | `admi.002` | PSP e SPI |
| Teste de conectividade | `pibr.001` e `pibr.002` | PSP e SPI, nesta ordem |
| Pagamento | `pacs.008` e `pacs.002` | PSP e SPI |
| Devolução | `pacs.004` e `pacs.002` | PSP e SPI |
| Informe de transação liquidada fora do SPI | `trck.002`, com resposta `camt.025` | PSP e BCB, nesta ordem |
| Autorização do Pix Automático | `pain.009`, `pain.011` e `pain.012` | PSP e SPI |
| Instrução do Pix Automático | `pain.013` e `pain.014` | PSP e SPI |
| Cancelamento de instrução | `camt.055`, com resposta `camt.029` | PSP e SPI |
| Consultas da Conta PI | `camt.060`, com resposta `camt.052`, `camt.053` ou `camt.054` | PSP e SPI, nesta ordem |
| Participantes indiretos | `reda.014`, `reda.031`, `reda.016` e `reda.017` | PSP e SPI |
| Responsáveis pela Conta PI | `reda.022`, com resposta `reda.016` | PSP e SPI, nesta ordem |
| Avisos | `reda.041`, `camt.014` e `admi.004` | SPI |

### Pix Automático

```mermaid
sequenceDiagram
    participant R as PSP do recebedor
    participant S as SPI
    participant P as PSP do pagador
    R->>S: pain.009 (pedido de autorização)
    S->>P: pain.009
    P->>S: pain.012 (dados válidos)
    S->>R: pain.012
    P->>S: pain.012 (aceite do pagador)
    S->>R: pain.012
    R->>S: pain.012 (confirmação)
    S->>P: pain.012
    R->>S: pain.013 (instrução de pagamento)
    S->>P: pain.013
    P->>S: pain.014 (resposta)
    S->>R: pain.014
    Note over P,R: Na data prevista, o PSP do pagador inicia a pacs.008
```

- O cancelamento da autorização usa `pain.011`, e o de uma instrução usa `camt.055`. Os dois podem partir de qualquer lado.
- Os fluxos completos estão no [Manual de Fluxos](../03-manual-de-fluxos-do-processo-de-efetivacao-do-pix/README.md), e os prazos, no [Manual de Tempos](../09-manual-de-tempos-do-pix/README.md).

## Canal de cada mensagem

| Mensagem | Canal |
|---|---|
| `pacs.008` | Primário para `PAGPRI` e `PAGFRD`; secundário para `PAGAGD` |
| `pacs.002` de pagamento | O mesmo da `pacs.008` de origem |
| `pacs.004` e a `pacs.002` dela | Sempre primário |
| `pain.013`, `pain.014`, `trck.002` e `camt.025` | Só secundário |
| `pibr.001` e `pibr.002` | Qualquer um. A resposta segue o canal da pergunta |
| `admi.002` | O mesmo da mensagem com erro |
| Demais, inclusive `pain.009`, `pain.011`, `pain.012`, `camt.055` e `camt.029` | Só primário |

`PAGPRI`, `PAGFRD` e `PAGAGD` são valores do campo `tipoPrioridadePagamento`.

## Idempotência

A mesma operação pode ser reenviada e recebe a mesma resposta. O controle é por **operação**, não por mensagem. Identificador repetido com conteúdo diferente gera erro. No pagamento e na devolução, a janela é de 24 horas.

| Mensagem | Chave |
|---|---|
| `pacs.008` e `pain.013` | `IdFimAFim` |
| `pacs.002` e `pain.014` | `IdFimAFimOriginal` |
| `pacs.004` | `IdOperacao` |
| `pain.009` | `idSolicitacaoRecorrencia` |
| `pain.011` | `idInformacaoCancelamento` |
| `pain.012` | `idInformacaoStatus` |
| `camt.055` | `idCancelamentoAgendamento` |

## Formato

- XML em UTF-8, com cabeçalho de negócio (`AppHdr`) e documento (`Document`) dentro de `Envelope`.
- Datas e horas em UTC. Brasília é UTC menos três horas.
- O nome do XSD segue `grupo.numero.spi.major.minor.xsd`, como `pacs.002.spi.1.3.xsd`. A versão da mensagem é diferente da versão do catálogo.
- O pacote `spi.x.yy.n.zip` traz XSD, exemplos, planilhas de preenchimento e notas de versão.

# Volumes I a V: regras comuns

Valem para as mensagens SPB e MES, não para o SPI.

- Codificação UTF-16 BE. No SPB02, UTF-8 é possível por acordo.
- Três blocos por mensagem: controle (`BCMSG`, até 2.768 bytes), sistema (`SISMSG`, até 30.000 bytes) e usuário (`USERMSG`, até 1 MB).
- Cada operação tem um número único (NUOp), que nunca se repete no mesmo domínio.
- Consultas devolvem até 200 ocorrências por mensagem. Acima disso, use arquivo.
- O Dicionário de Domínios muda **sem** nova versão do catálogo. Confira a data dele à parte.

## Grupo LPI: dinheiro para a Conta PI

Do Volume I, é o grupo mais ligado ao Pix.

| Evento | Função |
|---|---|
| LPI0001 | Transferir de Reservas Bancárias ou Conta de Liquidação para a Conta PI |
| LPI0002 | Transferir de conta de moeda eletrônica (CCME) para a Conta PI |
| LPI0003 | Sacar da Conta PI para Reservas Bancárias ou Conta de Liquidação |
| LPI0004 | Sacar da Conta PI para conta de moeda eletrônica |
| LPI0005 | Configurar a transferência automática para a Conta PI |
| LPI0006 | Aviso de transferência automática realizada |
| LPI0007 e LPI0008 | Transferências entre a Conta Única do Tesouro e a Conta PI |

# Arquivos complementares

| Arquivo | Data |
|---|---|
| [Mensagens do SPI, `spi.5.13.2.zip`](https://www.bcb.gov.br/estabilidadefinanceira/comunicacaodados) | 02/10/2026 |
| [XSD dos Volumes I a III](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Catalogos/XSDDOCV513.zip) | Versão 5.13 |
| [Dicionário de Domínios](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Catalogos/Documentos_auxiliares/Dicionario_dominios/Dom20261218.xls) | 18/12/2026 |
| [Relação de erros](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Catalogos/Documentos_auxiliares/Relacao_erros/Erros20260904.xls) | 04/09/2026 |
