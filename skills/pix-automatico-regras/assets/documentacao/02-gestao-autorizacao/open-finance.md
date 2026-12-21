---
fluxo: gestao-autorizacao
variante: open-finance
subfluxos: [revogacao-pelo-recebedor, revogacao-pelo-usuario, edicao-pelo-recebedor, edicao-pelo-usuario]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Gestão da autorização: Open Finance

## 1. Fluxo e variante

No Open Finance, a autorização é um **consentimento**. Ele é revogado ou editado pela API, com `PATCH /recurring-consents/{recurringConsentId}`. Só consentimentos `AUTHORISED` podem ser revogados. Revogar o consentimento derruba os pagamentos agendados, conforme o horário. **Nenhum dinheiro se move aqui.**

Veja [variantes e cenários](../00-referencias/variantes.md).

## 2. Desenho

### Visão macro

O fluxo todo, com PSI e PSP pagador. A revogação e a edição passam pela API, e não pelo SPI.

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

A gestão da autorização é a faixa **2**, com as partes `a` a `d`.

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

### Revogação pelo recebedor

```mermaid
sequenceDiagram
    autonumber
    participant U as Empresa
    participant S as PSI
    participant P as PSP pagador
    participant C as Cliente
    U->>S: Pede a revogação
    S->>P: PATCH /recurring-consents/{recurringConsentId} (REVOKED)
    P->>P: Revoga e cancela os agendamentos conforme o horário
    P->>S: Webhook, com a nova situação
    S->>C: Avisa o cliente
    P->>C: Avisa o cliente
```

### Revogação pelo cliente

```mermaid
sequenceDiagram
    autonumber
    participant C as Cliente
    participant P as PSP pagador
    participant S as PSI
    C->>P: Pede a revogação no app
    P->>P: Revoga e cancela os agendamentos conforme o horário
    P->>S: Webhook: houve mudança
    S->>P: GET /recurring-consents/{recurringConsentId}
    P->>S: Situação atual
    S->>C: Avisa o cliente
```

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Revogação pelo recebedor até 22h | Pagamentos agendados até 23h59 do dia seguinte **são cancelados** | Detentora | Não se aplica | API 2.2.1, `PATCH /recurring-consents`, descrição 1 |
| Revogação pelo recebedor entre 22h e 23h59 | Pagamentos até 23h59 do dia seguinte **são mantidos**. Os posteriores são cancelados | Detentora | Não se aplica | API 2.2.1, `PATCH /recurring-consents`, descrição 1 |
| Revogação pelo cliente até 23h59 | Pagamentos até 23h59 do dia seguinte são cancelados | Detentora | Não se aplica | API 2.2.1, `PATCH /recurring-consents`, descrição 1 |
| Cancelamento do pagamento pelo recebedor | Até **22h** da véspera | Detentora | `PAGAMENTO_NAO_PERMITE_CANCELAMENTO` | API 2.2.1, `PATCH /pix/recurring-payments` |
| Cancelamento do pagamento pelo cliente | Até **23h59** da véspera | Detentora | `PAGAMENTO_NAO_PERMITE_CANCELAMENTO` | API 2.2.1, `PATCH /pix/recurring-payments` |

Veja [prazos](../00-referencias/prazos.md).

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Consentimento revogado | PSI ou PSP pagador | Após a revogação | Que a autorização foi cancelada | Não | Guia do Pix Automático, 2.2 |
| Alteração do valor máximo | PSP pagador | Após a alteração | Que a alteração foi concluída | Não | Guia do Pix Automático, 2.2 |
| Alteração da linha de crédito | PSP pagador | Após a alteração | Que a alteração foi concluída | Não | Guia do Pix Automático, 2.2 |
| Demais alterações do consentimento | PSI | Após a alteração | Que o consentimento mudou | Não | Guia do Pix Automático, 2.2 |

As notificações sobre o consentimento são obrigatórias para a ITP. A detentora é obrigada a notificar só a alteração de valor máximo e o uso de linha de crédito. Veja [comunicações ao cliente](../00-referencias/comunicacoes-ao-cliente.md).

## 6. Comunicações com o SPI ou fluxo interno

| Ordem | Chamada | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | `PATCH /recurring-consents/{recurringConsentId}` (revogação) | PSI | PSP pagador | API | `REVOKED` |
| 2 | `PATCH /recurring-consents/{recurringConsentId}` (edição) | PSI | PSP pagador | API | Consentimento atualizado |
| 3 | Webhook | PSP pagador | PSI | API Webhook | `GET` do consentimento |
| 4 | `GET /recurring-consents/{recurringConsentId}` | PSI | PSP pagador | API | Situação atual |

Não há `pain.011` nem `pain.012`. Quando o cliente altera no PSP dele, o PSI é avisado por webhook e consulta o consentimento.

## 7. Validações

| Validação | Quem faz | Código se falhar |
|---|---|---|
| O consentimento está `AUTHORISED` | PSP pagador | `CONSENTIMENTO_INVALIDO` |
| Consentimento de Pix Automático, na edição | PSP pagador | Recusa da edição |
| Valor máximo não menor que o piso da empresa | PSP pagador | Recusa da edição |
| Valor fixo não pode mudar o valor máximo | PSP pagador | Recusa da edição |
| Quem edita tem permissão | PSP pagador | `PERMISSAO_INSUFICIENTE` |

**Regras verificáveis desta seção:** `PXA-GAU-01`, `PXA-GAU-02`, `PXA-GAU-03`, `PXA-VAR-03`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

| Campo | Obrigatório? | Regra | Armadilha |
|---|---|---|---|
| `data.status` (revogação) | Sim | `REVOKED` | Enviar em consentimento que não está `AUTHORISED` |
| `revocation.revokedBy` | Sim | `INICIADORA`, `USUARIO` ou `DETENTORA` | Usar outro valor |
| `revocation.revokedFrom` | Sim | `INICIADORA` ou `DETENTORA` | Trocar com `revokedBy` |
| `revocation.reason.code` | Sim | `REVOGADO_RECEBEDOR`, `REVOGADO_USUARIO` ou `NAO_INFORMADO` | Usar `NAO_INFORMADO` quando o motivo pode ser informado |
| `maximumVariableAmount` (edição) | Só se mudar | Omitir significa "indeterminado" | Omitir sem querer |
| `expirationDateTime` (edição) | Só se mudar | Omitir significa "indeterminado" | Enviar data que já passou |
| `creditors/name` (edição) | Não | Atualiza o nome do recebedor em todos os itens | |

Os campos e as regras estão na API Pagamentos Automáticos 2.2.1.

## 9. Tipos de conta

Igual ao [direto](direto.md#9-tipos-de-conta).

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|
| Revogação | `pain.011` | Igual ao direto | `PATCH`, com `REVOKED` | Não há |
| Edição de valor máximo | No PSP pagador | Igual ao direto | No PSP pagador e no PSI | Não há |
| Agendamentos afetados | A partir do dia seguinte | Igual ao direto | Até 23h59 do dia seguinte, conforme o horário | Não há |
| Quem pode revogar | Cliente, empresa e PSPs | Igual ao direto | Cliente, empresa e detentora | Não há |

## 11. Limites

| Limite | Valor | Quem define | Vale para |
|---|---|---|---|
| Valor máximo por transação | Editado pelo cliente, respeitando o piso | Cliente, com piso da empresa | Agendamentos futuros |
| Validade do consentimento | Editada pelo recebedor (reduzir ou aumentar). Aumentar para indeterminado também é possível | Empresa | Todo o consentimento |

Se a validade for reduzida e já houver pagamento agendado depois da nova data, esses pagamentos são cancelados.

## 12. Erros e novas tentativas

| Código | Significado | Recusa a revogação ou a edição? | Tentar de novo? | Como |
|---|---|---|---|---|
| `CONSENTIMENTO_INVALIDO` | Consentimento não está `AUTHORISED` | Sim | Não | Conferir a situação |
| `PERMISSAO_INSUFICIENTE` | Quem edita não tem permissão | Sim | Não | Usar a conta que tem permissão |
| `PAGAMENTO_NAO_PERMITE_CANCELAMENTO` | Pagamento já não pode ser cancelado | Sim, o cancelamento do pagamento | Não | Fazer um `GET` e conferir a situação |

Na revogação, a especificação 2.2.1 não traz o código `CONSENTIMENTO_REVOGADO`. Veja [divergências e lacunas](../00-referencias/divergencias-e-lacunas.md), D12.

## 13. Situação final

| Resultado | Situação do consentimento | O que cada parte faz |
|---|---|---|
| Revogado | `REVOKED` | O PSI avisa o cliente. Os agendamentos seguem o horário |
| Editado | `AUTHORISED` | O novo valor vale para os agendamentos futuros |
| Edição recusada | Não muda | O PSI mostra o motivo |

## 14. Experiência nos canais

**Exigido pelo BCB:**

- O cliente pode consultar, editar e cancelar as autorizações ativas, no PSP dele (Requisitos de Experiência 7.3, item 25).
- O cliente pode editar o valor máximo e a linha de crédito, ativando ou desativando cada parâmetro (item 28).
- O cliente é avisado de que a mudança vale só para os próximos agendamentos (item 28).

**A definir pelo PSP:** as telas de atendimento e operação internas.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Interpretação | Os horários de revogação pelo recebedor (até 22h e entre 22h e 23h59) | Seguem a descrição do `PATCH`, que é a fonte mais específica |
| Dúvida | Revogação pelo PSI quando o cliente já cancelou no PSP dele | As fontes não dizem como o PSI deve se comportar. Consultar a situação antes de revogar |
| Dúvida | Edição pelo PSI de campos que não estão na tabela da especificação | Não editar. Valer só a tabela da especificação 2.2.1 |

## 16. Fontes

- **API Pagamentos Automáticos 2.2.1**, do Open Finance Brasil: `PATCH /recurring-consents/{recurringConsentId}`, `PATCH /pix/recurring-payments/{recurringPaymentId}` e webhook.
- **Edição do consentimento**, na página de campos editáveis (versões 2.0.0-beta.1 e beta.2).
- **Guia do Pix Automático no Open Finance**, seção 2.2 (notificações).
- **IN BCB 513/2024**, art. 9º.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. O passo a passo comum está em [como atualizar a documentação](../00-referencias/como-atualizar.md).

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| Quando a versão 2.2.1 for a única em produção | Consolidação | Seções 4, 8 e 12 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| API Pagamentos Automáticos | 2.2.1 | 3, 6, 8, 12 e 13 | [códigos](../00-referencias/codigos-de-erro.md) |
| Edição do consentimento | Beta 2 | 7, 8 e 11 | [limites](../00-referencias/limites.md) |
| IN BCB 513 | Redação da IN 743 | 4 e 11 | [prazos](../00-referencias/prazos.md) |
