---
documento: Manual de Padrões para Iniciação do Pix
versao_vigente: "2.11.0"
data_da_versao: 2026-12-18
proxima_versao: "nenhuma publicada; duas funcionalidades desta versão têm prazo em 2027-02-01"
verificado_em: 2026-12-20T09:45:28-03:00
fonte: https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/II_ManualdePadroesparaIniciacaodoPix.pdf
leitura: corpo do manual e Anexos II, IV, VI, VII e VIII quase integrais; Anexos I, III e V em parte
---

# Manual de Padrões para Iniciação do Pix

Define os QR Codes do Pix, a API Pix e as regras de cobrança, inclusive do Pix Automático.

- **Documento oficial:** [PDF da versão 2.11.0](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/II_ManualdePadroesparaIniciacaodoPix.pdf) (133 páginas)
- **Especificação técnica:** [API Pix no GitHub](https://github.com/bacen/pix-api). Use a tag com o **mesmo número** da versão do manual
- **Aproximação:** [especificação para Android](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/especificacoes_pix_aproximacao_android.pdf), de cumprimento obrigatório
- **Cópia local da versão vigente:** PDF (`docs/00-normas-gerais-vigentes/02-manual-de-padroes-para-iniciacao-do-pix/II_ManualdePadroesparaIniciacaodoPix.pdf`)

> **Versão muito recente.** Foi publicada em 18/12/2026. Código e documentos feitos antes dessa data seguem regras antigas.

## Prazos em aberto

| Funcionalidade | Prazo |
|---|---|
| Split tributário | **01/02/2027** |
| Novos status da cobrança com vencimento (cobrança híbrida) | **01/02/2027** |

# QR Codes

| Tipo | Conteúdo | Uso |
|---|---|---|
| Estático | Chave e, se quiser, valor, texto e `txid` de até 25 caracteres | Pagamento simples e Pix Saque |
| Dinâmico | Endereço (URL) da cobrança no PSP do recebedor | Cobrança imediata, com vencimento, saque e troco |
| Composto | Endereço da recorrência, com ou sem dados de pagamento | Pix Automático |

## Regras do endereço (`location`)

- Até **77 caracteres**, sem `https://`. O acesso é sempre por HTTPS.
- O domínio deve ser validado **antes** do acesso, e a assinatura, antes de usar os dados.
- O trecho indica o tipo: `/cobv/` com vencimento, `/rec/` recorrência, `/cob/` ou nada para cobrança imediata.
- No QR Code composto com dois endereços, os dois devem ter o **mesmo domínio**.
- Valor e `txid` escritos no QR Code dinâmico são ignorados. Vale o que vem do endereço.

# Cobranças

| | Imediata (`cob`) | Com vencimento (`cobv`) |
|---|---|---|
| Validade | 24 horas, se nada for informado | Dias corridos após o vencimento |
| Devedor | Opcional | Obrigatório |
| `txid` | 26 a 35 caracteres | 26 a 35 caracteres |
| O pagador pode mudar o valor | Só se a cobrança permitir | Não. O valor é calculado |
| Juros, multa, desconto e abatimento | Não há | Calculados pelo PSP do recebedor |

- Na cobrança com vencimento, o PSP do pagador envia o código do município e a data pretendida. Sem o município, feriados locais são ignorados.
- Vencimento em fim de semana ou feriado do pagador passa para o próximo dia útil.
- O `txid` é único por recebedor e PSP.

## Status

| Status | Cobranças | Final |
|---|---|---|
| `ATIVA` | Todas | Não |
| `CONCLUIDA` | Todas | Sim |
| `REMOVIDA_PELO_USUARIO_RECEBEDOR` | Todas | Ver especificação da API |
| `REMOVIDA_PELO_PSP` | Todas | Ver especificação da API |
| **`CONCLUIDA_POR_OUTRO_ARRANJO`** | Com vencimento | Sim. Paga por boleto, por exemplo |
| **`REMOVIDA_PELO_PSP_BOLETO`** | Com vencimento | Sim. Só pode ser paga por boleto |

Cobrança em estado final não pode ser alterada nem removida. Os dois status em destaque são novos.

# Outras formas de iniciação

| Forma | Regra principal |
|---|---|
| Pix Copia e Cola | É o texto do próprio QR Code, para qualquer tipo |
| Iniciador de pagamento | O `EndToEndId` é gerado pelo iniciador |
| Aproximação (NFC) | Transmite o mesmo texto do QR Code. As verificações de segurança são as mesmas |
| Pix Automático | Cobrança recorrente com autorização prévia |

# API Pix

## Segurança obrigatória

- TLS 1.2 ou superior, só com cifras de sigilo futuro.
- OAuth 2.0 com TLS mútuo.
- Token vinculado ao certificado do cliente.
- Certificado autoassinado pelo cliente não é aceito.

## Avisos automáticos (webhooks)

| Endereço | Avisa sobre | Situação |
|---|---|---|
| `/webhook/{chave}` | Pix recebidos com `txid` | Existente |
| `/webhookrec` | Recorrências | Existente |
| `/webhookcobr` | Cobranças recorrentes | Existente |
| `/webhookcob` | Cobranças imediatas | **Novo**, opcional |
| `/webhookcobv` | Cobranças com vencimento | **Novo**, opcional |

# Pix Automático (Anexo IV)

## Entidades

| Entidade | O que é |
|---|---|
| `Rec` | A recorrência: quem cobra, o objeto, a periodicidade e a data de início |
| `SolicRec` | O pedido de autorização. Só na Jornada 1 |
| `CobR` | Cada cobrança da recorrência |

## Identificadores

Todos têm 29 caracteres e diferenciam maiúsculas de minúsculas.

| Início | Significado |
|---|---|
| `RR` | Recorrência criada no Pix, com novas tentativas após o vencimento |
| `RN` | Recorrência criada no Pix, sem novas tentativas |
| `CR` e `CN` | O mesmo, criada pelo Open Finance. Não passam pela API Pix |
| `SC` | Pedido de autorização |

Depois vêm 8 caracteres do agente (ISPB ou início do CNPJ, agora alfanumérico), a data e um sequencial de 11 caracteres.

## QR Code por jornada

| Jornada | QR Code |
|---|---|
| 1 | Não usa |
| 2 | Só a recorrência |
| 3 | Cobrança imediata e recorrência |
| 4 | Cobrança com vencimento **ou** dados estáticos, e recorrência |

Se houver erro na leitura: na Jornada 3, o processo para. Na Jornada 4, se o erro for só na recorrência, o pagamento pode continuar sem a oferta do Pix Automático.

## Regras

| Tema | Regra |
|---|---|
| Chave Pix | Não é usada. A cobrança leva os dados bancários do recebedor |
| Cobranças por ciclo | Uma. Novas tentativas não contam |
| Data inexistente, como 30 de fevereiro | O ciclo começa na data existente anterior |
| Vencimento em dia não útil | Passa para o próximo dia útil, salvo se `ajusteDiaUtil` for `false` |
| Tentativas após o vencimento | Até **3**, em dias diferentes, em até **7 dias corridos** |
| Motivos para nova tentativa | Falta de saldo, limite insuficiente ou falha operacional |
| Alterar a recorrência depois de autorizada | Só `loc` e o nome do devedor. Para o resto, cancelar e pedir nova autorização |
| Alterar uma cobrança | Só cancelar, até a véspera da data prevista |
| Cancelamento pelo pagador | Antes da data original. Não vale para tentativa após o vencimento |
| Jornada 3 | A recorrência só é confirmada com o primeiro pagamento confirmado |
| Sem resposta à `pain.009` em 1 minuto | O PSP do recebedor cancela o pedido e envia `pain.011` |

## Recusa da `pain.013`: cancela a cobrança ou só a tentativa?

Todo código recusa a **tentativa**. Alguns recusam também a **cobrança** inteira.

| Efeito | Códigos da `pain.014` |
|---|---|
| **Recusa a cobrança e a tentativa** | `AC05`, `AM09`, `CRNC`, `DENC`, `DTED`, `FCD2`, `GRER`, `MIDI`, `MSUC`, `NITX`, `UDEI` |
| Recusa só a tentativa | `AB10`, `AC06`, `AM02`, `DTNT`, `FCD1`, `IRNT`, `NIEC`, `NIPA`, `QUNT` |

A tabela foi ajustada nesta versão. O significado de cada código está no [Catálogo de Serviços](../07-catalogo-de-servicos-do-sfn/README.md).

## Arquivo em lote

Alternativa à API Pix para sistemas legados, com 750 posições por linha, baseada no CNAB 750:

- [Orientações](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/automatico/Orientacoes_Arquivo_Padronizado_Pix_Automatico.pdf)
- [Leiaute de remessa](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/automatico/Leiaute_Remessa_Pix_Automatico.xlsx)
- [Leiaute de retorno](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/automatico/Leiaute_Retorno_Pix_Automatico_.xlsx)

# Split tributário (Anexo VII, novo)

Separa a CBS e o IBS no momento da liquidação, conforme a Lei Complementar 214/2025. O PSP do recebedor repassa os tributos à Receita Federal e ao Comitê Gestor do IBS.

| | `pacs.008` | `pain.013` |
|---|---|---|
| Documento fiscal | Obrigatório | Opcional |
| Registros de tributo | 2: IBS e CBS informados | 2 a 4: informados e, se houver, corrigidos |
| Quem pode | Pagador **e** recebedor com CNPJ | Pagador com CNPJ, ou pagador com CPF se o devedor tiver CNPJ |
| Formas de iniciação | Só `QRES`, `APES`, `MANU` e `DICT` | Não se aplica |

Em `QRDN`, `APDN`, `AUTO` e `INIC`, o bloco de tributos **não** deve ir na `pacs.008`.

# O que mudou na versão 2.11.0

- Split tributário e valor líquido estimado nas cobranças.
- Novos status para cobranças ligadas a boleto.
- Webhooks de cobranças imediatas e com vencimento.
- Ajuste nos efeitos dos códigos de recusa da `pain.014`.
- O quadro de prazos passou do Anexo VII para o Anexo VIII.
