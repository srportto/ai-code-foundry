---
fluxo: gestao-agendamento
variante: open-finance
subfluxos: [cancelamento-pelo-cliente, cancelamento-pelo-recebedor, novas-tentativas]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Gestão do agendamento: Open Finance

## 1. Fluxo e variante

No Open Finance, o agendamento é um **pagamento recorrente**, cancelado pela API com `PATCH /pix/recurring-payments/{recurringPaymentId}`. O cancelamento é possível enquanto o pagamento está agendado (`SCHD`) ou retido para análise (`PDNG`). **Nenhum dinheiro se move aqui.**

Nas novas tentativas em outro dia, só o **recebedor** pode cancelar, até 22h. O cliente não cancela uma nova tentativa que o recebedor autorizou.

Veja [variantes e cenários](../00-referencias/variantes.md).

## 2. Desenho

### Visão macro

O fluxo todo, com PSI e PSP pagador. O cancelamento passa pela API, e não pelo SPI.

```mermaid
flowchart LR
    %% Visão macro do Pix Automático pelo Open Finance
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["BCB: SPI"]
    n4["Contas PI"]
    n5["Conta PI: SANTANDER"]
    n6["Conta PI: ITAU"]
    n7["PSP pagador DIRETO"]
    n8["Itau"]
    n9["PSP recebedor DIRETO"]
    n10["Iniciador PSI"]
    n11["A Claro contratou o Iniciador X para cobrar pelo Open Finance."]
    n12["Conta do Breno no Itau − R$ 100"]
    n13["Conta PI do Itau, no BCB − R$ 100"]
    n14["Conta PI do Santander, no BCB + R$ 100"]
    n15["Conta da Claro no Santander + R$ 100"]
    n1 -.-> n2
    n4 --> n3
    n0 --> n9
    n0 --> n10
    n9 -.-> n5
    n9 -->|"8"| n3
    n3 --> n7
    n6 -.-> n7
    n2 -.-> n8
    n10 --> n7
    n12 --> n13
    n13 --> n14
    n14 --> n15
```

**Legenda do desenho**

- Pix Automático pelo Open Finance PSPs diferentes e liquidantes diferentes: o pagamento passa pelo SPI
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- BCB (Banco Central do Brasil)
- Conta PI: outro participante (direto)
- Conta PI: outro participante (direto)
- não guarda dinheiro
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- API do Open Finance
- Consentimento AUTHORISED
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- **Passos da cobrança**
  1. A Claro envia a cobrança ao PSI.
  2. O PSI envia o pagamento ao Itau, de 2 a 10 dias antes (POST /pix/recurring-payments).
  3. O Itau confere o consentimento, agenda e avisa o Breno.
  4. Na data, o Itau bloqueia o valor na conta do Breno e envia a ordem ao SPI (pacs.008).
  5. O SPI bloqueia o valor na Conta PI do Itau e envia a ordem ao Santander.
  6. O Santander valida a conta da Claro e envia o aceite ao SPI (pacs.002).
  7. O SPI transfere da Conta PI do Itau para a do Santander.
  8. O SPI confirma aos dois. O Santander credita a Claro e o Itau debita o Breno.
  9. O PSI consulta o resultado no Itau e avisa a Claro.
- **Observações**
  - O PSI só dá a ordem: ele nunca recebe nem guarda o dinheiro, e não precisa de Conta PI para isso.
  - O Santander só entra no pagamento: a autorização e o agendamento ficam entre o PSI e o Itau.
  - Na pacs.008: a forma de iniciação é AUTO, e o idConciliacaoRecebedor fica vazio (regra de junho de 2026).
  - Autorização: precisa existir antes.
  - PSPs indiretos: entra um liquidante entre cada PSP e o SPI. O papel do PSI não muda.
  - Iniciador X é um nome fictício.
- *Fontes: Guia do Pix Automático do Open Finance Brasil (API 2.1 e anteriores), 3.4.1, Resolução Conjunta 1, art. 2º, VI, IN BCB 513, arts. 5º e 7º, §§ 17 e 18, Regulamento do Pix (Resolução BCB 1), art. 33, Manual de Fluxos do Pix 2.1, 3.1.1. Conferido em 20/12/2026.*

### Caminho das mensagens

```mermaid
sequenceDiagram
    %% Caminho das mensagens no Open Finance
    participant P0 as Empresa recebedora (Claro)
    participant P1 as Iniciador (PSI) não guarda dinheiro (Iniciador X)
    participant P2 as BCB só no pagamento
    participant P3 as PSP pagador detentora da conta (Itau)
    participant P4 as Cliente pagador (Breno)
    Note over P0: 1. Autorização
    P0->>P1: dados da recorrência
    P1->>P3: POST /recurring-consents
    P3->>P1: endereço para autorizar
    P4->>P3: autoriza
    P1->>P3: GET /recurring-consents/{recurringConsentId}
    P3->>P1: AUTHORISED
    P1->>P0: autorizado
    Note over P0: 2a. Empresa cancela
    P0->>P1: cancela
    P1->>P3: PATCH /recurring-consents/{recurringConsentId}
    P3->>P1: REVOKED
    P1->>P0: cancelado
    Note over P0: 2b. Cliente cancela
    P4->>P3: cancela
    P3->>P1: webhook: houve mudança
    P1->>P3: GET /recurring-consents/{recurringConsentId}
    P1->>P0: cancelado
    P3->>P4: confirmação
    Note over P0: 2c. Empresa atualiza
    P0->>P1: altera
    P1->>P3: PATCH /recurring-consents/{recurringConsentId}
    P3->>P1: consentimento atualizado
    P1->>P0: atualizado
    Note over P0: 2d. Cliente atualiza
    P4->>P3: altera
    P3->>P1: webhook: houve mudança
    P1->>P3: GET /recurring-consents/{recurringConsentId}
    P3->>P4: confirmação
    Note over P0: 3. Agendamento
    P0->>P1: cobrança
    P1->>P3: POST /pix/recurring-payments
    P3->>P1: agendado ou recusado
    P1->>P0: agendada ou recusada
    P3->>P4: aviso
    Note over P0: 4a. Empresa cancela
    P0->>P1: cancela
    P1->>P3: PATCH /pix/recurring-payments/{recurringPaymentId}
    P3->>P1: CANC
    P1->>P0: cancelado
    P3->>P4: aviso
    Note over P0: 4b. Cliente cancela
    P4->>P3: cancela
    P3->>P1: webhook: houve mudança
    P1->>P3: GET /pix/recurring-payments/{recurringPaymentId}
    P1->>P0: cancelado
    P3->>P4: confirmação
    Note over P0: 4c. Empresa atualiza
    P0->>P1: nova cobrança
    P1->>P3: POST /pix/recurring-payments
    P3->>P1: agendado ou recusado
    P1->>P0: agendada ou recusada
    P3->>P4: aviso
    Note over P0: 4d. Cliente atualiza
    P4->>P3: consulta
    P3->>P4: valor, data e empresa
    Note over P0: 5. Efetivação
    P3->>P2: pacs.008
    P2->>P1: pacs.008
    P1->>P2: pacs.002 (aceite)
    P2->>P1: pacs.002 (liquidado)
    P2->>P3: pacs.002 (liquidado)
    P1->>P0: crédito
    P3->>P4: débito e aviso
    Note over P0: Resultado para o PSI
    P1->>P3: GET /pix/recurring-payments/{recurringPaymentId}
    P3->>P1: situação do pagamento
    P1->>P0: resultado
```

A gestão do agendamento é a faixa **4**, com as partes `a` a `d`.

### Cenários de participantes

| Cenário | Existe? | Como fica a gestão |
|---|---|---|
| [1. PSPs e liquidantes diferentes](../03-agendamento/open-finance.md#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Pela API |
| [2. PSPs diferentes, mesmo liquidante](../03-agendamento/open-finance.md#cenário-2-psps-diferentes-mesmo-liquidante) | **Sim** | Pela API |
| [3. Mesmo PSP, mesmo liquidante](../03-agendamento/open-finance.md#cenário-3-mesmo-psp-mesmo-liquidante) | **Sim** | Pela API |
| [4. Mesmo PSP, liquidantes diferentes](../03-agendamento/open-finance.md#cenário-4-mesmo-psp-liquidantes-diferentes) | Não | Não se aplica |

#### Cenário 1: PSPs e liquidantes diferentes

<details>
<summary>Ver o desenho</summary>

```mermaid
flowchart LR
    %% Open Finance com PSPs e liquidantes diferentes
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["BCB: SPI"]
    n4["Contas PI"]
    n5["Conta PI: SANTANDER"]
    n6["Conta PI: ITAU"]
    n7["PSP pagador DIRETO"]
    n8["Itau"]
    n9["PSP recebedor DIRETO"]
    n10["Iniciador PSI"]
    n11["A Claro contratou o Iniciador X para cobrar pelo Open Finance."]
    n12["Conta do Breno no Itau − R$ 100"]
    n13["Conta PI do Itau, no BCB − R$ 100"]
    n14["Conta PI do Santander, no BCB + R$ 100"]
    n15["Conta da Claro no Santander + R$ 100"]
    n1 -.-> n2
    n4 --> n3
    n0 --> n9
    n0 --> n10
    n9 -.-> n5
    n9 -->|"8"| n3
    n3 --> n7
    n6 -.-> n7
    n2 -.-> n8
    n10 --> n7
    n12 --> n13
    n13 --> n14
    n14 --> n15
```

**Legenda do desenho**

- Pix Automático pelo Open Finance PSPs diferentes e liquidantes diferentes: o pagamento passa pelo SPI
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- BCB (Banco Central do Brasil)
- Conta PI: outro participante (direto)
- Conta PI: outro participante (direto)
- não guarda dinheiro
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- API do Open Finance
- Consentimento AUTHORISED
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- **Passos da cobrança**
  1. A Claro envia a cobrança ao PSI.
  2. O PSI envia o pagamento ao Itau, de 2 a 10 dias antes (POST /pix/recurring-payments).
  3. O Itau confere o consentimento, agenda e avisa o Breno.
  4. Na data, o Itau bloqueia o valor na conta do Breno e envia a ordem ao SPI (pacs.008).
  5. O SPI bloqueia o valor na Conta PI do Itau e envia a ordem ao Santander.
  6. O Santander valida a conta da Claro e envia o aceite ao SPI (pacs.002).
  7. O SPI transfere da Conta PI do Itau para a do Santander.
  8. O SPI confirma aos dois. O Santander credita a Claro e o Itau debita o Breno.
  9. O PSI consulta o resultado no Itau e avisa a Claro.
- **Observações**
  - O PSI só dá a ordem: ele nunca recebe nem guarda o dinheiro, e não precisa de Conta PI para isso.
  - O Santander só entra no pagamento: a autorização e o agendamento ficam entre o PSI e o Itau.
  - Na pacs.008: a forma de iniciação é AUTO, e o idConciliacaoRecebedor fica vazio (regra de junho de 2026).
  - Autorização: precisa existir antes.
  - PSPs indiretos: entra um liquidante entre cada PSP e o SPI. O papel do PSI não muda.
  - Iniciador X é um nome fictício.
- *Fontes: Guia do Pix Automático do Open Finance Brasil (API 2.1 e anteriores), 3.4.1, Resolução Conjunta 1, art. 2º, VI, IN BCB 513, arts. 5º e 7º, §§ 17 e 18, Regulamento do Pix (Resolução BCB 1), art. 33, Manual de Fluxos do Pix 2.1, 3.1.1. Conferido em 20/12/2026.*

</details>

## 3. Diagrama de sequência

### Cancelamento pelo cliente, no PSP dele

```mermaid
sequenceDiagram
    autonumber
    participant C as Cliente
    participant P as PSP pagador
    participant S as PSI
    participant U as Empresa
    C->>P: Pede o cancelamento, até 23h59 da véspera
    P->>P: Cancela o agendamento
    P->>S: Webhook: houve mudança
    S->>P: GET /pix/recurring-payments/{recurringPaymentId}
    P->>S: Situação atual (CANC)
    S->>U: Avisa
```

### Cancelamento pelo PSI

```mermaid
sequenceDiagram
    autonumber
    participant U as Empresa
    participant S as PSI
    participant P as PSP pagador
    participant C as Cliente
    U->>S: Pede o cancelamento, até 22h da véspera
    S->>P: PATCH /pix/recurring-payments/{recurringPaymentId}
    P->>P: Cancela o agendamento
    P->>S: Situação CANC
    P->>C: Avisa
```

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Cancelar pelo PSI ou pelo recebedor | Até **22h** da véspera | Recebedor, pelo PSI | `PAGAMENTO_NAO_PERMITE_CANCELAMENTO` | API 2.2.1, `PATCH /pix/recurring-payments` |
| Cancelar pelo cliente | Até **23h59** da véspera | Cliente, no PSP dele | `PAGAMENTO_NAO_PERMITE_CANCELAMENTO` | API 2.2.1, `PATCH /pix/recurring-payments` |
| Cancelar nova tentativa em outro dia | Até **22h**, só o recebedor | Recebedor | Não é possível | API 2.2.1, tentativas |

Veja [prazos](../00-referencias/prazos.md).

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Agendamento cancelado pela empresa | PSP pagador | Após o cancelamento, se o cliente já sabia | Data, valor e empresa | Não | Requisitos de Experiência 7.3, item 51 |
| Agendamento cancelado pelo cliente | PSP pagador | Logo após o cancelamento | Confirmação | Não se aplica. O cliente pediu | Guia do Pix Automático, 2.2 |

O PSI pode avisar o cliente também, se quiser. Quando o cliente cancela no PSP dele, o PSI é avisado por webhook. Veja [comunicações ao cliente](../00-referencias/comunicacoes-ao-cliente.md).

## 6. Comunicações com o SPI ou fluxo interno

| Ordem | Chamada | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | `PATCH /pix/recurring-payments/{recurringPaymentId}` | PSI | PSP pagador | API | `CANC` |
| 2 | Webhook de mudança | PSP pagador | PSI | API Webhook | `GET` do pagamento |
| 3 | `GET /pix/recurring-payments/{recurringPaymentId}` | PSI | PSP pagador | API | Situação atual |

Não há `camt.055` nem `camt.029` nesta variante. O PSI não guarda dinheiro, e o SPI só participa no pagamento.

## 7. Validações

| Validação | Quem faz | Código se falhar |
|---|---|---|
| O pagamento está `SCHD` ou `PDNG` | PSP pagador | `PAGAMENTO_NAO_PERMITE_CANCELAMENTO` |
| O cancelamento está dentro do prazo | PSP pagador | `PAGAMENTO_NAO_PERMITE_CANCELAMENTO` |
| Nova tentativa aceita pelo cliente não é cancelada pelo cliente | PSP pagador | Recusa do cancelamento |

Se o `PATCH` retornar `422`, o PSI faz um `GET` para ver a situação atual.

**Regras verificáveis desta seção:** `PXA-GAG-01`, `PXA-GAG-02`, `PXA-GAG-03`, `PXA-GAG-04`, `PXA-VAR-03`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

| Campo | Obrigatório? | Regra | Armadilha |
|---|---|---|---|
| `recurringPaymentId` (na URL) | Sim | Identificador do pagamento | Usar o `endToEndId` |
| `data.status` | Sim | `CANC` | Enviar em pagamento já `ACSC` |

Os demais campos estão na API Pagamentos Automáticos 2.2.1.

## 9. Tipos de conta

Igual ao [direto](direto.md#9-tipos-de-conta). A conta é a que o cliente autorizou no PSP dele.

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|
| Cancelamento pelo cliente | `camt.055`, até 23h59 | Igual ao direto | No PSP dele, até 23h59 | Pelo app, até o horário do pagamento |
| Cancelamento pela empresa | `camt.055`, até 22h | Igual ao direto | Pela API, até 22h | Não há |
| Novas tentativas | `RIFL` e `NTAG` | Igual ao direto | Só o recebedor cancela, até 22h | Não há |
| Resposta | `camt.029`, até 12 h | Igual ao direto | Resposta da API e webhook | Não se aplica |

## 11. Limites

| Limite | Valor | Vale para |
|---|---|---|
| Prazo de cancelamento do cliente | 23h59 da véspera | Cada pagamento |
| Prazo de cancelamento do recebedor | 22h da véspera | Cada pagamento |

Veja [limites](../00-referencias/limites.md).

## 12. Erros e novas tentativas

| Código | Significado | Recusa o cancelamento? | Tentar de novo? | Como |
|---|---|---|---|---|
| `PAGAMENTO_NAO_PERMITE_CANCELAMENTO` | Pagamento já não pode ser cancelado | Sim | Não | Fazer um `GET` e conferir a situação |
| `FORA_PRAZO_PERMITIDO` | Pedido fora do prazo | Sim | Não | Não há o que cancelar |

## 13. Situação final

| Resultado | Situação do pagamento | O que cada parte faz |
|---|---|---|
| Cancelado | `CANC` | O PSI avisa a empresa. O PSP pagador não debita |
| Cancelamento recusado | `SCHD` ou `PDNG` continuam | O PSI consulta e avisa a empresa |
| Pagamento já concluído | `ACSC` | Não há cancelamento |

## 14. Experiência nos canais

**Exigido pelo BCB:** o cliente vê os pagamentos agendados e pode cancelar cada um, no PSP dele, até 23h59 da véspera (Requisitos de Experiência 7.3, itens 32 e 34).

**A definir pelo PSP:** as telas de atendimento e operação internas.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Dúvida | Código da API para cancelamento de nova tentativa não permitida | A API 2.2.1 não indica. O PSI barra antes de enviar. Ver [divergências e lacunas](../00-referencias/divergencias-e-lacunas.md), L11 |
| Interpretação | A nova tentativa aceita pelo cliente não pode ser cancelada por ele | Vem da descrição do `PATCH` e da página de tentativas |
| Dúvida | Cancelamento pelo cliente cancela também a cobrança da empresa | Igual à dúvida do [direto](direto.md#15-interpretações-e-dúvidas-em-aberto) |

## 16. Fontes

- **API Pagamentos Automáticos 2.2.1**, do Open Finance Brasil: `PATCH /pix/recurring-payments/{recurringPaymentId}`, `GET` e webhook.
- **Página de tentativas da API 2.2.1**: cancelamento de novas tentativas.
- **Guia do Pix Automático no Open Finance**, seção 2.2.
- **IN BCB 513/2024**, art. 8º.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. O passo a passo comum está em [como atualizar a documentação](../00-referencias/como-atualizar.md).

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| Quando a versão 2.2.1 for a única em produção | Consolidação | Seções 4, 8, 12 e 15 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| API Pagamentos Automáticos | 2.2.1 | 3, 6, 8, 12 e 13 | [códigos](../00-referencias/codigos-de-erro.md) |
| IN BCB 513 | Redação da IN 743 | 4 e 11 | [prazos](../00-referencias/prazos.md) |
