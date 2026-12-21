---
documento: Manual de Fluxos do Processo de Efetivação do Pix
versao_vigente: "2.1"
data_da_versao: 2025-06-05
proxima_versao: "2.2, em vigor a partir de 2027-02-01"
verificado_em: 2026-12-20T09:45:28-03:00
fonte: https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/III_ManualdeFluxosdoProcessodeEfetivacaodoPix.pdf
leitura: integral do texto e das tabelas da versão 2.1; da versão 2.2, só o histórico e o trecho novo
---

# Manual de Fluxos do Processo de Efetivação do Pix

Descreve, passo a passo, quem faz o quê em cada Pix: da leitura dos dados à liquidação, à devolução e ao Pix Automático.

- **Vigente:** [versão 2.1](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/III_ManualdeFluxosdoProcessodeEfetivacaodoPix.pdf) (103 páginas)
- **Futura:** [versão 2.2](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/versoes_futuras/III_ManualdeFluxosdoProcessodeEfetivacaodoPix-versao2-2.pdf), a partir de **01/02/2027**
- **Cópia local da versão vigente:** PDF (`docs/00-normas-gerais-vigentes/03-manual-de-fluxos-do-processo-de-efetivacao-do-pix/III_ManualdeFluxosdoProcessodeEfetivacaodoPix.pdf`)

# Como nasce a ordem de pagamento

| Origem | Consulta ao recebedor | Consulta ao DICT |
|---|---|---|
| Chave digitada | Não | Sim |
| Dados bancários digitados | Não | **Não** |
| QR Code estático | Não | Sim |
| QR Code dinâmico imediato | Sim, busca a cobrança | Sim |
| QR Code dinâmico com vencimento | Sim. Se o pagador mudar a data, busca de novo com o valor recalculado | Sim |
| Aproximação (NFC) | Igual ao QR Code recebido | Sim |
| Iniciador de pagamento (PSI) | Conforme a origem | Sim, se faltarem dados do recebedor |

- Em todos os casos, o pagador vê os dados do recebedor **antes** de confirmar.
- Com PSI, o pagador consente no PSI e depois autentica e confirma no próprio PSP. A ordem segue pelo Open Finance.
- Sem acesso direto ao DICT, o PSP consulta por meio de um participante direto.

# Liquidação

## Por qual canal

| Ordem | Canal do SPI |
|---|---|
| Pix comum | Primário |
| Pix Agendado, único ou recorrente, e cobrança com vencimento agendada | Secundário |
| Pix Automático | Secundário |
| Primeiro pagamento da Jornada 3 do Pix Automático | **Primário** |

No canal secundário, a `pacs.008` leva `NORM` em `prioridadePagamento` e `PAGAGD` em `tipoPrioridadePagamento`. Todo o ciclo dela segue no mesmo canal.

## Entre participantes diretos

```mermaid
sequenceDiagram
    participant PP as PSP do pagador
    participant S as SPI
    participant PR as PSP do recebedor
    PP->>PP: Bloqueia o valor na conta do pagador
    PP->>S: pacs.008
    S->>S: Bloqueia o valor na Conta PI
    S->>PR: pacs.008
    PR->>PR: Valida a conta do recebedor
    PR->>S: pacs.002 (aceite)
    S->>S: Transfere entre as Contas PI
    S->>PR: pacs.002 (liquidado)
    PR->>PR: Credita o recebedor e avisa
    S->>PP: pacs.002 (liquidado)
    PP->>PP: Debita o pagador e avisa
```

As mensagens do diagrama foram nomeadas com base no [Catálogo de Serviços](../07-catalogo-de-servicos-do-sfn/README.md). O manual descreve só as ações.

## Outros arranjos

| Situação | Diferença |
|---|---|
| Participantes indiretos | Cada liquidante fala com o SPI em nome do PSP |
| Mesmo PSP nas duas pontas | Liquidação nos próprios livros, sem SPI |
| Indiretos com o mesmo liquidante | O liquidante ajusta os saldos internos, sem SPI |

## Pix agendado por chave

Antes da data, o PSP consulta o DICT de novo:

- **Mesma titularidade:** paga, usando na `pacs.008` o `EndToEndId` desta nova consulta.
- **Chave inexistente ou outro titular:** cancela e avisa o pagador.

Se o agendamento usou dados bancários, a nova consulta não é necessária.

# Devolução

Segue o caminho da liquidação, em sentido contrário. Antes de aceitar, o PSP que recebe a devolução confere:

1. o prazo de **90 dias**;
2. se o destinatário é seu cliente;
3. o valor;
4. se a conta está ativa.

# Pix Automático

## Mensagens e canais

| Etapa | Mensagens | Canal |
|---|---|---|
| Autorizar e cancelar autorização | `pain.009`, `pain.011`, `pain.012` | Primário |
| Cancelar agendamento | `camt.055`, `camt.029` | Primário |
| Agendar | `pain.013`, `pain.014` | Secundário |
| Liquidar | `pacs.008`, `pacs.002` | Secundário |

## Jornadas de autorização

| Jornada | Como o pagador autoriza | Mensagens |
|---|---|---|
| 1 | Recebe um pedido no app do PSP | `pain.009`, resposta `pain.012`, aceite `pain.012`, confirmação `pain.012` |
| 2 | Lê um QR Code só com a recorrência | Aceite `pain.012`, confirmação `pain.012` |
| 3 | Lê um QR Code, paga a primeira cobrança e autoriza junto | Pagamento, depois aceite e confirmação `pain.012` |
| 4 | Lê um QR Code, paga ou agenda, e depois recebe a oferta | Pagamento, depois aceite e confirmação `pain.012` |

**Atenção na Jornada 3:**

- Se o pagamento falhar, a autorização é interrompida.
- O PSP do recebedor só atualiza a recorrência depois de o pagamento ser liquidado.

## Agendamento e cobrança

```mermaid
sequenceDiagram
    participant R as PSP do recebedor
    participant P as PSP do pagador
    R->>P: pain.013 (cobrança)
    P->>P: Compara com a autorização e agenda
    P->>R: pain.014 (agendado ou recusado)
    P->>P: Avisa o pagador, se ele não desativou o aviso
    P->>R: pacs.008 na data prevista, via SPI
```

## Nova tentativa no mesmo dia

Usada quando a liquidação falha por erro, como indisponibilidade ou rejeição da `pacs.008`. O `EndToEndId` anterior não pode ser reutilizado.

1. O PSP do pagador cancela a instrução com `camt.055`.
2. O PSP do recebedor confirma com `camt.029`.
3. O PSP do recebedor envia nova `pain.013`.
4. O PSP do pagador responde com `pain.014` e paga no mesmo dia, com novo identificador.

Nas tentativas **após o vencimento**, por falta de saldo, por exemplo, não há cancelamento prévio. O PSP do recebedor envia direto uma nova `pain.013`.

## Cancelamentos

| Quem cancela | O quê | Mensagens |
|---|---|---|
| Pagador | Autorização | `pain.011`, resposta `pain.012` |
| Recebedor | Recorrência, inclusive pedido pendente da Jornada 1 | `pain.011`, resposta `pain.012` |
| Pagador | Um débito agendado | `camt.055`, resposta `camt.029` |
| Recebedor | Uma cobrança já enviada | `camt.055`, resposta `camt.029` |

Cancelada a recorrência, cabe ao **PSP do pagador** cancelar os agendamentos pendentes.

Se os dois usuários são do mesmo PSP, os fluxos são iguais, sem troca de mensagens.

# O que muda na versão 2.2, em 01/02/2027

- **Cobrança híbrida:** se a cobrança com vencimento está ligada a um boleto e foi paga por Pix, o PSP do recebedor deve dar baixa no boleto **imediatamente** após a confirmação da liquidação.
- **Pix Agendado recorrente:** as referências saem dos textos dos fluxos agendados.

# O que mudou na versão 2.1

- Entrada do Pix por aproximação.
- Indicação do canal de cada fluxo do Pix Automático.
- Espera pela liquidação na Jornada 3.
- Responsabilidade do PSP do pagador pelos agendamentos pendentes.
