---
fluxo: agendamento
variante: open-finance
subfluxos: [primeira cobrança, nova tentativa no mesmo dia, nova tentativa em outro dia]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Agendamento: Open Finance

## 1. Fluxo e variante

A empresa manda a cobrança a um **iniciador de pagamento (PSI)**. O PSI chama a API do PSP do cliente, que compara com o consentimento e **agenda**. Não há `pain.013`, `pain.014` nem ICOM. Nenhum dinheiro se move aqui.

| Nome aqui | Nome no Open Finance | Papel |
|---|---|---|
| PSI | Iniciadora ou ITP | Recebe a cobrança da empresa e chama a API |
| PSP do pagador | Detentora de conta | Tem a conta do cliente, compara e agenda |
| PSP do recebedor | Não participa da API | Só aparece na efetivação, ao receber o dinheiro |
| Autorização | Consentimento | Precisa estar em `AUTHORISED` |

A norma trata o PSI como o "prestador de serviços do usuário recebedor" (IN 513, art. 5º, § 9º). Por isso, os prazos do PSP do recebedor valem para ele. Veja [variantes e cenários](../00-referencias/variantes.md).

Esta página usa a **API Pagamentos Automáticos 2.2.1**. Em 20/12/2026, 72 instituições tinham essa API em produção: 70 na 2.2.1 e 3 na 2.2.0. Uma delas tinha as duas versões.

### Os três tipos de agendamento

A API não usa `AGND`, `RIFL` e `NTAG`. Estes são os equivalentes:

| | Primeira cobrança | Nova tentativa no mesmo dia | Nova tentativa em outro dia |
|---|---|---|---|
| **Equivale a** | `AGND` | `RIFL` | `NTAG` |
| **Nome no Open Finance** | Pagamento original | Intradia | Extradia |
| **Chamada** | `POST /pix/recurring-payments` | `POST .../{originalRecurringPaymentId}/retry` | A mesma da intradia |
| **Quando usar** | Em todo ciclo | A falha **invalidou o E2E** | O dia acabou sem pagamento |
| **Quem decide** | Empresa | PSI | Empresa, se o consentimento permitir |
| **Quando enviar** | De 10 a 2 dias antes | No mesmo dia, até as **12h** | Até 23h59 da véspera da nova data |
| **Quantas vezes** | 1 cobrança por ciclo | 1, para a segunda janela | Até 3 datas, em 7 dias, ou **5 se for semanal** |
| **E2E** | Novo | Novo | Novo |
| **O que muda** | | E2E e `originalRecurringPaymentId` | E2E, data e `originalRecurringPaymentId` |

### Qual tipo usar depois de uma falha

| O que aconteceu | Cabe nova tentativa? | O que fazer | Até quando |
|---|---|---|---|
| A chamada foi recusada na hora (422) | Depende do código. Ver [seção 12](#12-erros-e-novas-tentativas) | Corrigir e criar de novo | 2 dias antes da data prevista |
| Faltou saldo ou limite na primeira janela | Sim, **sem nova chamada**. O PSP do cliente tenta de novo | Esperar | 21h do mesmo dia |
| A falha da primeira janela invalidou o E2E | Sim | Chamar o `/retry`, com a mesma data | **12h** do mesmo dia |
| O dia acabou sem pagamento | Sim, se o consentimento permitir | Chamar o `/retry`, com nova data | 7 dias, ou 5 se for semanal, sem alcançar o próximo ciclo |
| O cliente cancelou o agendamento | Não | Cobrar por outro meio | |

## 2. Desenho

### Visão macro

O fluxo todo, com PSPs e liquidantes diferentes: quem participa, os vínculos entre eles e por onde o dinheiro passa. O agendamento são os passos **1 a 3**. Os demais são o pagamento e o resultado.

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

Os cenários estão em [Cenários de participantes](#cenários-de-participantes).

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

O agendamento é a faixa **3**.

As faixas **2** e **4** mostram o que a empresa e o cliente podem cancelar e atualizar: `a` e `b` são cancelamentos, `c` e `d` são atualizações. O cliente pode agir no PSP dele ou no PSI. Quando age no PSP, o PSI fica sabendo por webhook.

### Cenários de participantes

O desenho anterior mostra as **mensagens**. Os abaixo mostram **quem participa e por onde o dinheiro passa** depois, na efetivação. Em todos os que existem, o agendamento é o mesmo: **API entre o PSI e o PSP do pagador**.

| Cenário | Existe? | Como fica o agendamento |
|---|---|---|
| [0. Consentimento](#cenário-0-consentimento) | **Sim** | É o passo anterior. Sem ele, não há agendamento |
| [1. PSPs e liquidantes diferentes](#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Pela API |
| [2. PSPs diferentes, mesmo liquidante](#cenário-2-psps-diferentes-mesmo-liquidante) | **Sim** | Pela API. O PSI fala com o PSP do pagador, e não com o liquidante |
| [3. Mesmo PSP, mesmo liquidante](#cenário-3-mesmo-psp-mesmo-liquidante) | **Sim** | Pela API, mesmo com os dois clientes no mesmo PSP |
| [4. Mesmo PSP, liquidantes diferentes](#cenário-4-mesmo-psp-liquidantes-diferentes) | Não | Não se aplica |
| [5. O PSI é o PSP do recebedor](#cenário-5-o-psi-é-o-psp-do-recebedor) | **Sim** | Pela API. O PSP também poderia usar a `pain.013` |
| [6. O PSI é o PSP do pagador](#cenário-6-o-psi-é-o-psp-do-pagador) | Não | Não se aplica |

Clique em cada cenário para abrir o desenho.

#### Cenário 0: consentimento

O cliente autoriza uma vez, no ambiente do PSP dele. O consentimento precisa chegar a `AUTHORISED` antes do primeiro agendamento.

<details>
<summary>Ver o desenho</summary>

```mermaid
flowchart LR
    %% Consentimento entre o PSI e o PSP do pagador
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["Iniciador PSI"]
    n4["PSP pagador detentora da conta"]
    n5["Itau"]
    n6["A Claro contratou o Iniciador X para cobrar pelo Open Finance."]
    n7["Consentimento recebedor, periodicidade, valor, início e validade"]
    n8["AWAITING_AUTHORISATION criado, à espera do Breno"]
    n9["AUTHORISED autorizado, pode cobrar"]
    n10["REVOKED cancelado depois de ativo"]
    n11["CONSUMED chegou ao fim"]
    n12["REJECTED recusado ou sem resposta"]
    n1 -.->|"1"| n2
    n0 -->|"2"| n3
    n3 -->|"7"| n4
    n2 -.-> n5
    n0 -.->|"2"| n3
    n4 --> n7
    n8 --> n9
    n9 --> n10
    n9 --> n11
    n8 --> n12
```

**Legenda do desenho**

- Pix Automático pelo Open Finance Autorização: o cliente dá o consentimento uma vez. Não há dinheiro envolvido
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- API do Open Finance
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- Não participam desta etapa
- PSP recebedor Santander
- BCB: SPI, ICOM e DICT
- Situação do consentimento no Itau
- **Passos da autorização**
  1. O Breno escolhe o Pix Automático no site ou app da Claro e informa os dados.
  2. A Claro passa os dados ao PSI.
  3. O PSI pede ao Itau a criação do consentimento (POST /recurring-consents).
  4. O Itau devolve um endereço, e o PSI leva o Breno ao app do Itau.
  5. O Breno se autentica e autoriza no Itau. Os dados da cobrança não podem ser editados ali.
  6. O Itau devolve o Breno ao PSI.
  7. O PSI consulta no Itau se o consentimento foi autorizado.
  8. O PSI avisa o Breno e a Claro do resultado.
- **Observações**
  - O PSI faz o papel do PSP do recebedor: a API do Open Finance substitui as mensagens pain.
  - Com pagamento inicial (adesão): depois do passo 7, o PSI envia também esse pagamento ao Itau.
  - Jornada sem redirecionamento: o Breno vincula a conta uma vez, pelo Itau. Depois, confirma no próprio PSI.
  - Cancelar: o Breno pode revogar no PSI ou no Itau. A Claro pede a revogação ao PSI.
  - O PSI não pode contar à Claro o valor máximo que o Breno definiu.
  - Iniciador X é um nome fictício.
- *Fontes: Resolução Conjunta 1, arts. 8º, 10, 15 e 16, IN BCB 760 (Manual de Experiência 9.0), 4.1.3 e 4.1.4, Resolução BCB 406, Guia do Pix Automático do Open Finance Brasil (API 2.1 e anteriores), 3.1, API Pagamentos Automáticos 2.2. Conferido em 20/12/2026.*

</details>

#### Cenário 1: PSPs e liquidantes diferentes

É o caso descrito na maior parte deste documento. O pagamento passa pelo SPI.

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

#### Cenário 2: PSPs diferentes, mesmo liquidante

Só acontece quando há participante indireto. O pagamento fica nos livros do liquidante, fora do SPI.

<details>
<summary>Ver o desenho</summary>

```mermaid
flowchart LR
    %% Open Finance com PSPs indiretos e o mesmo liquidante
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["PSP recebedor INDIRETO"]
    n4["PSP pagador INDIRETO"]
    n5["Fintech B"]
    n6["Conta interna: FINTECH A + R$ 100"]
    n7["Conta interna: FINTECH B − R$ 100"]
    n8["Iniciador PSI"]
    n9["A Claro contratou o Iniciador X para cobrar pelo Open Finance."]
    n10["A Fintech A contratou o Itau como liquidante."]
    n11["A Fintech B também contratou o Itau como liquidante."]
    n12["BCB: ICOM"]
    n13["Conta do Breno na Fintech B − R$ 100"]
    n14["Saldo da Fintech B, controlado pelo Itau − R$ 100"]
    n15["Saldo da Fintech A, controlado pelo Itau + R$ 100"]
    n16["Conta da Claro na Fintech A + R$ 100"]
    n1 -.-> n2
    n7 -->|"7"| n6
    n0 --> n3
    n0 --> n8
    n2 -.-> n5
    n8 --> n4
    n13 --> n14
    n14 --> n15
    n15 --> n16
```

**Legenda do desenho**

- Pix Automático pelo Open Finance PSPs diferentes e mesmo liquidante: o pagamento não passa pelo SPI
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- Liquidante dos dois PSPs DIRETO
- Controle interno de saldos
- não guarda dinheiro
- Breno, além de contratar serviços da Claro, tem na Fintech B sua conta principal para pagamento de contas.
- API do Open Finance
- Consentimento AUTHORISED
- BCB (Banco Central do Brasil)
- BCB: SPI não é usado aqui
- Conta PI: ITAU saldo não muda
- trck.002 e camt.025
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- Conta PI do Itau, no BCB sem mudança
- **Passos da cobrança**
  1. A Claro envia a cobrança ao PSI.
  2. O PSI envia o pagamento à Fintech B, de 2 a 10 dias antes (POST /pix/recurring-payments).
  3. A Fintech B confere o consentimento, agenda e avisa o Breno.
  4. Na data, a Fintech B bloqueia o valor na conta do Breno e pede a liquidação ao Itau.
  5. O Itau vê que também é o liquidante da Fintech A e envia os dados a ela.
  6. A Fintech A valida a conta da Claro e dá o aceite ao Itau.
  7. O Itau ajusta os saldos internos: diminui o da Fintech B e aumenta o da Fintech A.
  8. O Itau confirma às duas. A Fintech A credita a Claro e a Fintech B debita o Breno.
  9. O PSI consulta o resultado na Fintech B e avisa a Claro.
  10. Depois, o Itau informa a transação ao BCB (trck.002). O BCB responde se gravou (camt.025).
- **Observações**
  - O PSI fala com a Fintech B, e não com o liquidante: é ela que guarda a conta do Breno.
  - A Fintech B precisa oferecer a API: para quem guarda a conta, participar do Open Finance é obrigatório.
  - Por que é indireto: dois PSPs diretos nunca têm o mesmo liquidante.
  - O PSI só dá a ordem: ele nunca recebe nem guarda o dinheiro, e não precisa de Conta PI para isso.
  - Autorização: precisa existir antes.
  - Iniciador X, Fintech A e Fintech B são nomes fictícios.
- *Fontes: Guia do Pix Automático do Open Finance Brasil (API 2.1 e anteriores), 3.4.1, Resolução Conjunta 1, arts. 2º, VI, e 6º, II, Regulamento do Pix (Resolução BCB 1), art. 33, parágrafo único, Manual de Fluxos do Pix 2.1, 3.4.1, IN BCB 32, art. 2º-A. Conferido em 20/12/2026.*

</details>

#### Cenário 3: mesmo PSP, mesmo liquidante

O pagamento é interno, mas o pedido continua vindo do PSI. Diferente do [direto](direto.md#quando-os-dois-clientes-são-do-mesmo-psp), **o agendamento não é interno**.

<details>
<summary>Ver o desenho</summary>

```mermaid
flowchart LR
    %% Open Finance com cliente e empresa no mesmo PSP
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["Itau"]
    n4["Conta da CLARO + R$ 100"]
    n5["Conta do BRENO − R$ 100"]
    n6["Iniciador PSI"]
    n7["A Claro contratou o Iniciador X para cobrar pelo Open Finance."]
    n8["BCB: ICOM"]
    n9["Conta do Breno no Itau − R$ 100"]
    n10["Conta da Claro no Itau + R$ 100"]
    n1 -.-> n2
    n5 -->|"4"| n4
    n0 --> n6
    n2 -.-> n3
    n9 --> n10
```

**Legenda do desenho**

- Pix Automático pelo Open Finance Mesmo PSP e mesmo liquidante: o pagamento fica dentro do PSP
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- PSP do pagador e do recebedor DIRETO
- Livros do próprio PSP
- não guarda dinheiro
- API do Open Finance
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- BCB (Banco Central do Brasil)
- BCB: SPI não é usado aqui
- Conta PI: ITAU saldo não muda
- trck.002 e camt.025
- Consentimento AUTHORISED
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- Conta PI do Itau, no BCB sem mudança
- **Passos da cobrança**
  1. A Claro envia a cobrança ao PSI.
  2. O PSI envia o pagamento ao Itau, de 2 a 10 dias antes (POST /pix/recurring-payments).
  3. O Itau confere o consentimento, agenda e avisa o Breno.
  4. Na data, o Itau confere o saldo do Breno e valida a conta da Claro.
  5. O Itau debita o Breno e credita a Claro, nos próprios livros.
  6. O Itau avisa a Claro e o Breno.
  7. O PSI consulta o resultado no Itau e avisa a Claro.
  8. Depois, o Itau informa a transação ao BCB (trck.002). O BCB responde se gravou (camt.025).
- **Observações**
  - O Open Finance continua em uso: quem dá a ordem é outra instituição, o PSI.
  - Por que não usa o SPI: entre clientes do mesmo PSP, a liquidação é feita nos sistemas dele.
  - O Itau confere se a conta de destino é mesmo da Claro, porque o pagamento não passa pelo SPI.
  - Vale também para PSP indireto: o dinheiro fica nos livros dele.
  - Autorização: precisa existir antes.
  - Iniciador X é um nome fictício.
- *Fontes: Guia do Pix Automático do Open Finance Brasil (API 2.1 e anteriores), 3.1.2 (passo 25) e 3.4.1, Regulamento do Pix (Resolução BCB 1), art. 34, Manual de Fluxos do Pix 2.1, 3.3.1, IN BCB 32, art. 2º-A. Conferido em 20/12/2026.*

</details>

#### Cenário 4: mesmo PSP, liquidantes diferentes

**Não existe**, pelo mesmo motivo do [direto](direto.md#cenário-4-mesmo-psp-liquidantes-diferentes) e do [indireto](indireto.md#cenário-4-mesmo-psp-liquidantes-diferentes).

<details>
<summary>Ver por que não é possível</summary>

```mermaid
---
title: Cenário não existe
---
flowchart LR
    %% Cenário impossível: um PSP com dois liquidantes
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["Itau"]
    n4["Conta da CLARO + R$ 100"]
    n5["Conta do BRENO − R$ 100"]
    n6["Iniciador PSI"]
    n7["A Claro contratou o Iniciador X para cobrar pelo Open Finance."]
    n8["Liquidante 1 para o lado do pagador"]
    n9["Liquidante 2 para o lado do recebedor"]
    n1 -.-> n2
    n5 --> n4
    n0 --> n6
    n2 -.-> n3
```

**Legenda do desenho**

- Pix Automático pelo Open Finance Mesmo PSP e liquidantes diferentes
- ESTE CENÁRIO NÃO É POSSÍVEL
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- PSP do pagador e do recebedor DIRETO
- Livros do próprio PSP
- não guarda dinheiro
- API do Open Finance
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- **Por que não é possível**
  - O PSI não muda a liquidação. Ele dá a ordem, mas quem liquida é o PSP.
  - PSP direto é o próprio liquidante, com uma só Conta PI.
  - PSP indireto só pode ter um liquidante por vez.
  - O pagamento nem precisa de liquidante: entre clientes do mesmo PSP, tudo ocorre nos livros dele.
- **O que é possível no lugar**
  - Mesmo PSP: o pagamento ocorre nos livros dele.
  - Para ter dois liquidantes, pagador e recebedor precisam estar em PSPs diferentes.
- *Fontes: Regulamento do SPI (Resolução BCB 195), arts. 2º, 14, § 4º, e 20, parágrafo único, Regulamento do Pix (Resolução BCB 1), art. 34, Resolução Conjunta 1, art. 2º, VI. Conferido em 20/12/2026.*

</details>

#### Cenário 5: o PSI é o PSP do recebedor

A mesma instituição tem a conta da empresa e atua como PSI. Ela escolhe o caminho na autorização, e os agendamentos seguem o mesmo: consentimento usa a API, e recorrência usa a `pain.013`.

<details>
<summary>Ver o desenho</summary>

```mermaid
flowchart LR
    %% PSI e PSP do recebedor na mesma instituição
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["BCB: SPI"]
    n4["Contas PI"]
    n5["Conta PI: SANTANDER"]
    n6["Conta PI: ITAU"]
    n7["PSP pagador DIRETO"]
    n8["Itau"]
    n9["Função 1: PSI dá a ordem de cobrança"]
    n10["Função 2: PSP recebedor recebe o dinheiro DIRETO"]
    n11["Conta do Breno no Itau − R$ 100"]
    n12["Conta PI do Itau, no BCB − R$ 100"]
    n13["Conta PI do Santander, no BCB + R$ 100"]
    n14["Conta da Claro no Santander + R$ 100"]
    n1 -.-> n2
    n4 --> n3
    n10 -->|"8"| n3
    n3 --> n7
    n6 -.-> n7
    n2 -.-> n8
    n9 --> n7
    n11 --> n12
    n12 --> n13
    n13 --> n14
```

**Legenda do desenho**

- Pix Automático pelo Open Finance O PSI e o PSP do recebedor são a mesma instituição: o pagamento passa pelo SPI
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- BCB (Banco Central do Brasil)
- Conta PI: outro participante (direto)
- Conta PI: outro participante (direto)
- A Claro contratou o Santander para as duas funções: cobrar pelo Open Finance e receber na conta.
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- API do Open Finance
- Consentimento AUTHORISED
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- **Passos da cobrança**
  1. A Claro envia a cobrança ao Santander, na função de PSI.
  2. O Santander envia o pagamento ao Itau, de 2 a 10 dias antes (POST /pix/recurring-payments).
  3. O Itau confere o consentimento, agenda e avisa o Breno.
  4. Na data, o Itau bloqueia o valor na conta do Breno e envia a ordem ao SPI (pacs.008).
  5. O SPI bloqueia o valor na Conta PI do Itau e envia a ordem ao Santander.
  6. O Santander valida a conta da Claro e envia o aceite ao SPI (pacs.002).
  7. O SPI transfere da Conta PI do Itau para a do Santander.
  8. O SPI confirma aos dois. O Santander credita a Claro e o Itau debita o Breno.
  9. O Santander, na função de PSI, consulta o resultado no Itau e avisa a Claro.
- **Observações**
  - As funções não se misturam: a ordem vai pelo Open Finance, e o dinheiro chega pelo SPI.
  - O Santander também poderia cobrar sem o Open Finance: como PSP do recebedor, usaria as mensagens pain. Veja 01-entidades-e-fluxos.md, Jornadas 1 a 4.
  - Na pacs.008: a forma de iniciação é AUTO, e o idConciliacaoRecebedor fica vazio (regra de junho de 2026).
  - Autorização: precisa existir antes.
  - O Santander nas duas funções é só um exemplo.
- *Fontes: Regulamento do Pix (Resolução BCB 1), arts. 11-Q, § 2º, e 15-C, IN BCB 513, arts. 5º e 7º, §§ 17 e 18, Guia do Pix Automático do Open Finance Brasil (API 2.1 e anteriores), 3.4.1, Manual de Fluxos do Pix 2.1, 3.1.1. Conferido em 20/12/2026.*

</details>

#### Cenário 6: o PSI é o PSP do pagador

**Não existe.** Iniciar pagamento é pedir uma ordem a **outra** instituição. Se o PSP já tem a conta do cliente, não há o que iniciar.

<details>
<summary>Ver por que não é possível</summary>

```mermaid
---
title: Cenário não existe
---
flowchart LR
    %% Cenário impossível: PSI e PSP do pagador na mesma instituição
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["Itau"]
    n4["Função 1: PSI dá a ordem de cobrança"]
    n5["Função 2: PSP pagador guarda a conta do Breno DIRETO"]
    n6["PSP recebedor DIRETO"]
    n1 -.-> n2
    n4 -.-> n5
    n0 --> n6
    n2 -.-> n3
```

**Legenda do desenho**

- Pix Automático pelo Open Finance O PSI e o PSP do pagador são a mesma instituição
- ESTE CENÁRIO NÃO É POSSÍVEL
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- API do Open Finance dentro do próprio Itau
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- **Por que não é possível**
  - Iniciar pagamento é, por definição, ordem de fora: quem comanda é uma instituição que não guarda a conta, para a instituição que guarda.
  - O Itau já guarda a conta do Breno. Para essa conta, ele é o PSP do pagador, e não o PSI.
  - Não há o que compartilhar: o Open Finance liga instituições diferentes.
- **O que é possível no lugar**
  - Sem Open Finance: o Santander cobra com as mensagens pain, e o Breno autoriza no Itau. Veja 01-entidades-e-fluxos.md, Jornadas 1 a 4.
  - Outra instituição como PSI: veja as abas pag-e-dev_liquidantes-diferentes e psi-e-psp-recebedor_mesma-instituicao.
  - O Itau como PSI de contas em outros PSPs: pode. Só não pode para contas que ele mesmo guarda.
- *Fontes: Regulamento do Pix (Resolução BCB 1), art. 3º, XXIV, Resolução Conjunta 1, art. 2º, V a VII. Conferido em 20/12/2026.*

</details>

## 3. Diagrama de sequência

### Primeira cobrança

```mermaid
sequenceDiagram
    autonumber
    participant E as Empresa
    participant S as PSI
    participant P as PSP pagador
    participant C as Cliente
    E->>S: Cobrança
    S->>S: Compara com o consentimento e gera o E2E
    S->>P: POST /pix/recurring-payments
    P->>P: Valida segurança, formato e consentimento
    alt Recusa na hora
        P-->>S: 422, com o código
        S-->>E: Recusada
    else Recebe
        P-->>S: 201, com recurringPaymentId (RCVD ou SCHD)
        P->>P: Termina as validações
        alt Agenda, em até 2 horas
            P->>P: SCHD
            P-->>C: Aviso de agendamento, se não estiver desligado
        else Recusa depois
            P->>P: RJCT, com o motivo
        end
        P-->>S: Webhook: houve mudança
        S->>P: GET /pix/recurring-payments/{recurringPaymentId}
        P-->>S: Situação e motivo
        S-->>E: Agendada ou recusada, sem dados do saldo do cliente
    end
```

### Nova tentativa no mesmo dia

```mermaid
sequenceDiagram
    autonumber
    participant S as PSI
    participant P as PSP pagador
    Note over P: A primeira janela, das 0h às 8h, falhou
    P-->>S: Webhook: houve mudança
    S->>P: GET /pix/recurring-payments/{recurringPaymentId}
    P-->>S: Motivo da falha
    alt O motivo exige novo E2E
        S->>P: POST .../retry, até as 12h, com a mesma data
        P-->>S: 201, com novo recurringPaymentId
        P->>P: O pagamento que falhou vai a RJCT. O novo fica em SCHD
    else O motivo não exige
        Note over S,P: O PSI não chama nada. O pagamento segue em SCHD
    end
    Note over P: Segunda janela, das 18h às 21h
```

### Nova tentativa em outro dia

```mermaid
sequenceDiagram
    autonumber
    participant E as Empresa
    participant S as PSI
    participant P as PSP pagador
    participant C as Cliente
    Note over P: O dia acabou sem pagamento
    P-->>S: Webhook, seguido de consulta
    S-->>E: Não pago
    E->>S: Pede nova data, fora da API
    S->>S: Confere prazo, quantidade e permissão
    S->>P: POST .../retry, até 23h59 da véspera, com novo E2E e nova data
    alt Aceita
        P-->>S: 201
        P->>P: SCHD
        P-->>C: Aviso de agendamento, se não estiver desligado
    else Recusa
        P-->>S: 422, com o código
    end
```

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Enviar a primeira cobrança | De **10 a 2 dias** corridos antes da data prevista | PSI | `FORA_PRAZO_PERMITIDO` | IN 513, art. 5º, § 1º, e guia, 3.4.1 |
| Agendar | **2 horas** após receber o pedido | PSP do pagador | A norma não diz | IN 513, art. 6º |
| Nova tentativa no mesmo dia, com novo E2E | Até as **12h** | PSI | Não há segunda tentativa no dia | Página de tentativas |
| Nova tentativa em outro dia | Até **23h59 da véspera** da nova data | PSI | `FORA_PRAZO_PERMITIDO` | Página de tentativas |
| Período das novas tentativas | **7 dias** corridos após a data original. Na semanal, **5 dias** | Empresa e PSI | `FORA_PRAZO_PERMITIDO` | Página de tentativas |
| Limite do ciclo | Até a véspera do próximo ciclo | Empresa e PSI | `FORA_PRAZO_PERMITIDO` | Página de tentativas |
| Data prevista | Não pode passar da validade do consentimento | PSI | `FORA_PRAZO_PERMITIDO` | API 2.2.1 |

A segunda tentativa do dia tem prazo **menor** que o da `RIFL`: 12h aqui, 21h no [direto](direto.md#4-regras-de-tempo).

O consentimento com validade termina às 23:59:59 **UTC**, que são 20:59:59 em Brasília.

### Como calcular as datas

O cálculo é [igual ao do direto](direto.md#como-calcular-as-datas), com três diferenças:

| Tema | Direto | Open Finance |
|---|---|---|
| Vencimento | Vai na `pain.013` | **Não vai na API.** O PSI envia só a data prevista e o início do ciclo |
| Data que não existe no mês | O ciclo começa no dia **anterior** | O PSI usa o dia **seguinte**. A data inexistente é recusada |
| Novas tentativas na semanal | Até 7 dias, sem alcançar o próximo ciclo | Até 5 dias, sem alcançar o próximo ciclo |

Os campos de data:

| Data | O que é | Onde vai |
|---|---|---|
| Início da recorrência | Abre o primeiro ciclo | `referenceStartDate`, no consentimento |
| Início do ciclo cobrado | Diz qual ciclo está sendo pago | `paymentReference` |
| Data prevista | Dia em que o dinheiro deve sair | `date`, e também dentro do `endToEndId` |

**Feriados locais:** o PSI recebe o município do pagador em `ibgeTownCode`, na consulta do consentimento autorizado.

**Exemplo 1: data em dia não útil.** Mensal, com início em 15/01/2027. É a cobrança de maio.

| | Valor |
|---|---|
| Ciclo | 15/05 a 14/06/2027 |
| Vencimento, no contrato | 15/05/2027, sábado |
| `date`, se a empresa optar pelo próximo dia útil | `2027-05-17` |
| `paymentReference` | `R/2027-05-15/P1M` |
| Envio | 07/05 a 15/05/2027 |
| Novas tentativas, se permitidas | Datas de 18/05 a 24/05/2027 |

**Exemplo 2: data que não existe no mês.** Mensal, no dia 30. Em fevereiro de 2027, o PSI usa **01/03/2027**. No direto, a data seria a definida no contrato.

**Exemplo 3: semanal.** Início em 04/01/2027 e data prevista em 04/01/2027. A conta de 5 dias vai até **09/01**. A de 7 dias iria até 11/01, que já é outro ciclo.

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Agendamento feito | PSP do pagador | Logo após agendar | [Igual ao direto](direto.md#5-comunicações-ao-cliente) | **Sim** | Guia, 2.2 |
| Não agendado, porque o valor difere do fixo ou passa do máximo | PSP do pagador | Após a recusa | Igual ao direto | Não | Experiência 7.3, item 53 |
| Agendamento feito ou não | PSI, **se quiser** | Após consultar a situação | O PSI define | Sim. É obrigatório permitir | Guia, 2.2 |

### O que o PSI pode contar à empresa

- O PSP do pagador avisa o PSI de **todo** resultado, por webhook. O PSI consulta o pagamento para saber o motivo.
- **É proibido** ao PSI dizer à empresa que faltou saldo ou limite. A mensagem deve ser genérica: o cliente precisa procurar o PSP dele.
- **É proibido** ao PSI mostrar à empresa o valor máximo definido pelo cliente, ou as mudanças nele.

Isso difere do direto, em que o código `AM02` chega ao PSP do recebedor.

## 6. Comunicações com o SPI ou fluxo interno

Não há mensagem do SPI no agendamento. Tudo passa pela API do PSP do pagador.

| Ordem | Mensagem ou chamada | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | Cobrança | Empresa | PSI | Definido pelo PSI | Recebida ou recusada |
| 2 | `POST /pix/recurring-payments` | PSI | PSP do pagador | API do Open Finance | 201 com `recurringPaymentId`, ou 422 com o código |
| 3 | Webhook | PSP do pagador | PSI | API Webhook do Open Finance | Recebido |
| 4 | `GET /pix/recurring-payments/{recurringPaymentId}` | PSI | PSP do pagador | API do Open Finance | Situação e motivo |
| 5 | Resultado | PSI | Empresa | Definido pelo PSI | Não há |

### Outras chamadas

| Chamada | Para que serve |
|---|---|
| `POST /pix/recurring-payments/{originalRecurringPaymentId}/retry` | Nova tentativa, no mesmo dia ou em outro |
| `GET /pix/recurring-payments` | Lista os pagamentos de um consentimento. Aceita período e pagamento original |
| `PATCH /pix/recurring-payments/{recurringPaymentId}` | Cancela. Pertence à gestão do agendamento |

### Segurança e repetição

- O endereço começa com `/open-banking/automatic-payments/v2`.
- Pedidos e respostas são **assinados** (JWT).
- Todo `POST` leva `x-idempotency-key`. Repita a **mesma** chave ao reenviar o mesmo pedido sem resposta. A mesma chave com outros dados gera `ERRO_IDEMPOTENCIA`.

### O que vai ao SPI depois

Na efetivação, o PSP do pagador monta a `pacs.008` com os dados da API:

| Campo da `pacs.008` | Valor |
|---|---|
| `formaDeIniciacao` | `AUTO` |
| `cnpjIniciadorPagamento` | Obrigatório. É o `cnpjInitiator` |
| `idConciliacaoRecebedor` | **Não preencher** |
| `idFimAFim` | O `endToEndId` enviado pelo PSI |

Errar os dois campos do meio causa recusa com `CH16`. O Open Finance alertou sobre isso em 10/06/2026.

## 7. Validações

### O PSI, antes de enviar

| Validação | Quem faz | Código se falhar |
|---|---|---|
| O consentimento está em `AUTHORISED` e dentro da validade | PSI | Não envia |
| O valor, o recebedor e o ciclo seguem o consentimento | PSI | Não envia |
| A data existe e respeita os 2 a 10 dias | PSI | Não envia |
| Em nova tentativa, o consentimento permite (`isRetryAccepted`), e há data e quantidade disponíveis | PSI | Não envia |
| A empresa pediu a nova tentativa em outro dia | PSI | Não envia. A API não mostra esse pedido |

### O PSP do pagador, ao receber

| Validação | Quem faz | Código se falhar | Primeira cobrança | Mesmo dia | Outro dia |
|---|---|---|---|---|---|
| Certificado, token e assinatura | PSP do pagador | 400, 401 ou 403 | Sim | Sim | Sim |
| Campos obrigatórios e formato | PSP do pagador | `PARAMETRO_NAO_INFORMADO` ou `PARAMETRO_INVALIDO` | Sim | Sim | Sim |
| Pedido repetido com outros dados | PSP do pagador | `ERRO_IDEMPOTENCIA` | Sim | Sim | Sim |
| O consentimento não terminou | PSP do pagador | `CONSENTIMENTO_INVALIDO` | Sim | Sim | Sim |
| O consentimento não espera outro aprovador | PSP do pagador | `CONSENTIMENTO_PENDENTE_AUTORIZACAO` | Sim | Não | Não |
| O valor é válido para o consentimento | PSP do pagador | `VALOR_INVALIDO` | Sim | Não | Não |
| O valor não passa do máximo do cliente | PSP do pagador | `LIMITE_VALOR_TRANSACAO_CONSENTIMENTO_EXCEDIDO` | Sim | Não | Não |
| O recebedor está no consentimento | PSP do pagador | `PAGAMENTO_DIVERGENTE_CONSENTIMENTO` | Sim | Não | Não |
| O `paymentReference` está correto | PSP do pagador | `DETALHE_PAGAMENTO_INVALIDO` | Sim | Não | Não |
| A data está no prazo | PSP do pagador | `FORA_PRAZO_PERMITIDO` | Sim | Sim | Sim |
| O pagamento original é de Pix Automático | PSP do pagador | `NAO_PERMITIDO` | Não | Sim | Sim |
| Os dados combinam com o pagamento original | PSP do pagador | `DETALHE_TENTATIVA_INVALIDO` | Não | Sim | Sim |
| Ainda há tentativas | PSP do pagador | `LIMITE_TENTATIVAS_EXCEDIDO` | Não | Sim | Sim |

Os "Não" das últimas colunas vêm da lista de códigos da chamada `/retry`, que é menor. Essa chamada não leva valor nem recebedor: o PSP do pagador usa os do pagamento original.

**Saldo e limite diário:** a API prevê `SALDO_INSUFICIENTE` e `VALOR_ACIMA_LIMITE` já no `POST`. Para o agendamento, **não** devem ser usados. Ver [seção 15](#15-interpretações-e-dúvidas-em-aberto).

**Regras verificáveis desta seção:** `PXA-AGD-01`, `PXA-AGD-02`, `PXA-AGD-03`, `PXA-AGD-04`, `PXA-AGD-05`, `PXA-AGD-07`, `PXA-VAR-03`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

### `POST /pix/recurring-payments`

O exemplo é a cobrança do exemplo 1 da [seção 4](#4-regras-de-tempo). O ISPB do PSI é `77777777`.

| Campo | Obrigatório? | Regra | Exemplo | Armadilha |
|---|---|---|---|---|
| `endToEndId` | Sim | `E`, ISPB do **PSI**, data prevista, **15:00 UTC** e 11 letras ou números | `E77777777202705171500abcde123456` | Usar a hora do envio, ou o ISPB do PSP |
| `date` | Sim | Data prevista, em Brasília. Igual à do E2E | `2027-05-17` | Colocar o vencimento quando houve ajuste |
| `payment` | Sim | Valor com 2 casas, com ponto, e moeda `BRL` | `100.00` | Usar vírgula |
| `creditorAccount` | Sim | `ispb`, `number`, `accountType` e `issuer` | | Omitir a agência (`issuer`) em conta corrente ou poupança |
| `cnpjInitiator` | Sim | CNPJ do PSI | `98765432000195` | Colocar o da empresa |
| `localInstrument` | Sim | `AUTO` nas cobranças da recorrência | `AUTO` | Usar `MANU`, que é só do pagamento de adesão |
| `document` | Sim | CNPJ da empresa, igual a um dos recebedores do consentimento | `12345678000195` | Filial que não está no consentimento |
| `paymentReference` | **Sim**, no Pix Automático | `R/`, início do ciclo e periodicidade | `R/2027-05-15/P1M` | Usar a data prevista. Vale o **início do ciclo** |
| `recurringConsentId` | Só no fluxo `FIDO_FLOW` | O do consentimento | `urn:bancoex:C1DD33123` | |
| `authorisationFlow` | Só em `CIBA_FLOW` ou `FIDO_FLOW` | Sem ele, vale `HYBRID_FLOW` | `HYBRID_FLOW` | |
| `remittanceInformation` | Não | Até 140 caracteres | `Fatura de maio` | Não use HTML nem links |
| `transactionIdentification` | **Não preencher** | É o `txid`, que não existe nesta variante | | Copiar a regra do `txid` das outras variantes |
| `originalRecurringPaymentId` | Não, na primeira cobrança | É usado nas novas tentativas | | |

A periodicidade do `paymentReference`:

| Semanal | Mensal | Trimestral | Semestral | Anual |
|---|---|---|---|---|
| `P1W` | `P1M` | `P3M` | `P6M` | `P1Y` |

### `POST .../{originalRecurringPaymentId}/retry`

O corpo tem só dois campos. O resto vem do pagamento original.

| Campo | Obrigatório? | Regra | No mesmo dia | Em outro dia (19/05/2027) |
|---|---|---|---|---|
| `originalRecurringPaymentId`, no endereço | Sim | O ID da **primeira** tentativa do ciclo | O da cobrança original | O da cobrança original, e não o da última tentativa |
| `endToEndId` | Sim | Sempre novo, às 15:00 UTC | `E77777777202705171500fghij123456` | `E77777777202705191500klmno123456` |
| `date` | Sim | Data da nova tentativa | `2027-05-17` | `2027-05-19` |

### Resposta

| Campo | O que é |
|---|---|
| `recurringPaymentId` | Código do pagamento, gerado pelo PSP do pagador. **Guarde-o:** serve para consultar, cancelar e tentar de novo |
| `status` | Situação. Ver [seção 13](#13-situação-final) |
| `rejectionReason` | Motivo, quando a situação é `RJCT` |

## 9. Tipos de conta

| Lado | Contas aceitas | O que vai na API |
|---|---|---|
| Pagador | Corrente, poupança e pagamento. Salário não | Nada no agendamento. Vale a conta do consentimento |
| Recebedor | Corrente (`CACC`), poupança (`SVGS`) e pagamento (`TRAN`), de empresa (CNPJ) | `creditorAccount`, com agência em `CACC` e `SVGS` |

Os códigos da API são os mesmos do SPI. Veja [tipos de conta](../00-referencias/tipos-de-conta.md).

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto | Indireto | Open Finance | Pix comum (agendado) |
|---|---|---|---|---|
| Quem pede o agendamento | PSP do recebedor | PSP do recebedor, pelo liquidante | PSI | O próprio cliente |
| Como | `pain.013` | `pain.013`, enviada pelo liquidante | `POST /pix/recurring-payments` | No app, sem mensagem entre PSPs |
| Resposta | `pain.014` | `pain.014`, repassada pelo liquidante | Resposta da API, webhook e consulta | Na tela |
| Etapas entre os PSPs | 1: a ICOM | 3: dois liquidantes e a ICOM | Nenhuma. O PSI chama a API | Nenhuma |
| Quem gera o E2E | PSP do recebedor | PSP do recebedor | PSI | PSP do pagador |
| Usa `txid`? | Sim | Sim | **Não** | Depende de como foi iniciado |
| Antecedência | 2 a 10 dias | 2 a 10 dias | 2 a 10 dias | Escolha do cliente |
| Tempo para agendar | 2 horas | 2 horas, **com** os repasses | 2 horas | Na hora |
| Vencimento | Vai na `pain.013` | Vai na `pain.013` | Não vai. Vai o início do ciclo | Não se aplica |
| Nova tentativa no mesmo dia | `RIFL`, até as 21h | `RIFL`, até as 21h | `POST .../retry`, até as **12h** | Não há |
| Nova tentativa em outro dia | `NTAG`, em até 7 dias | `NTAG`, em até 7 dias | `POST .../retry`, em até 7 dias, ou **5 se for semanal** | Não há |
| Data que não existe no mês | O contrato define a data. O ciclo começa no dia anterior existente | Igual ao direto | O PSI usa o dia **seguinte** | Paga no primeiro dia do mês seguinte |
| A empresa sabe se faltou saldo ou limite? | Sim, pelo PSP dela | Sim, pelo PSP dela | **Não.** O PSI só pode dar aviso genérico | Não se aplica |
| Clientes no mesmo PSP | Agendamento interno | Agendamento interno | Continua pela API | Interno |

## 11. Limites

| Limite | Valor | Verificado no agendamento? | Se passar |
|---|---|---|---|
| Valor máximo definido pelo cliente | O que ele escolher. Começa desligado | **Sim** | `LIMITE_VALOR_TRANSACAO_CONSENTIMENTO_EXCEDIDO` |
| Limite diário do Pix Automático | Definido pelo PSP do pagador | **Não.** Só na efetivação | Agenda normalmente |
| Cobranças por ciclo | 1 paga com sucesso | Sim | Recusa. Ver [seção 15](#15-interpretações-e-dúvidas-em-aberto) |
| Novas tentativas em outro dia | 3 datas, em 7 dias, ou 5 se for semanal | Sim | `LIMITE_TENTATIVAS_EXCEDIDO` ou `FORA_PRAZO_PERMITIDO` |
| Cobranças por chamada | 1 | Não se aplica | Não se aplica |

**Cobrança atrasada.** Depois das tentativas, a empresa pode somar o valor atrasado à próxima cobrança. Só vale se o consentimento não tiver valor fixo e se o total respeitar o valor máximo. O `paymentReference` é o do novo ciclo.

Os códigos `LIMITE_PERIODO_VALOR_EXCEDIDO`, `LIMITE_PERIODO_QUANTIDADE_EXCEDIDO` e `LIMITE_VALOR_TOTAL_CONSENTIMENTO_EXCEDIDO` são só das Transferências Inteligentes. Não os use aqui.

Veja [limites](../00-referencias/limites.md).

## 12. Erros e novas tentativas

Um erro pode chegar **na hora**, como 422, ou **depois**, como `RJCT` na consulta. A lista completa está em [códigos de erro](../00-referencias/codigos-de-erro.md#api-do-open-finance-recusa-do-pagamento).

### Recusas no agendamento

Nenhuma gera pagamento. "Nova cobrança" é um novo `POST /pix/recurring-payments`, com novo E2E, nova `x-idempotency-key` e pelo menos 2 dias de antecedência.

| Código | Significado | Recusa a cobrança ou só a tentativa? | Tentar no mesmo dia? | Como |
|---|---|---|---|---|
| `PARAMETRO_NAO_INFORMADO`, `PARAMETRO_INVALIDO` | Campo faltando ou com formato errado | Tentativa | Sim | Corrigir e criar nova cobrança |
| `ERRO_IDEMPOTENCIA` | A chave já foi usada com outros dados | Tentativa | Sim | Consultar antes se a cobrança já existe |
| `VALOR_INVALIDO` | Valor não serve para o consentimento | Tentativa | Sim | Corrigir o valor e criar nova cobrança |
| `PAGAMENTO_DIVERGENTE_CONSENTIMENTO` | Dados diferentes dos do consentimento | Tentativa | Sim | Corrigir e criar nova cobrança |
| `DETALHE_PAGAMENTO_INVALIDO` | `paymentReference` ou outro detalhe errado | Tentativa | Sim | Corrigir e criar nova cobrança |
| `LIMITE_VALOR_TRANSACAO_CONSENTIMENTO_EXCEDIDO` | Acima do valor máximo do cliente | Tentativa, que **conta** no total | Só depois que o cliente mudar o valor | Nova cobrança. Não dizer o motivo à empresa |
| `FORA_PRAZO_PERMITIDO` | Cedo demais, tarde demais ou depois da validade | Tentativa | Depende da data | Enviar dentro do prazo |
| `CONSENTIMENTO_PENDENTE_AUTORIZACAO` | Falta outro aprovador | Tentativa | Só depois de aprovado | Esperar e criar nova cobrança |
| `CONSENTIMENTO_INVALIDO` | Consentimento encerrado, revogado ou recusado | Cobrança | Não | O cliente precisa autorizar de novo |
| `LIMITE_TENTATIVAS_EXCEDIDO` | Acabaram as tentativas do ciclo | Cobrança | Não | Cobrar por outro meio |
| `DETALHE_TENTATIVA_INVALIDO` | Nova tentativa diferente da original | Tentativa, que **não conta** | Sim | Corrigir e chamar o `/retry` de novo |
| `NAO_PERMITIDO` | O pagamento original não é de Pix Automático | Tentativa | Sim | Conferir o `originalRecurringPaymentId` |
| `PAGAMENTO_RECUSADO_DETENTORA` | Recusa do PSP do pagador | Tentativa | Sim | Ler o detalhe antes de repetir |
| `NAO_INFORMADO` | Motivo não revelado, como suspeita de fraude | Tentativa | Só depois de saber a causa | Orientar o cliente a procurar o PSP dele |

### Falhas no dia do pagamento

Elas decidem se o PSI precisa agir **antes das 12h**:

| Código | Conta como tentativa? | Tentar no mesmo dia? | Novo E2E? | Quem age |
|---|---|---|---|---|
| `SALDO_INSUFICIENTE` | Sim | Sim | Não | PSP do pagador, sozinho |
| `VALOR_ACIMA_LIMITE` | Sim | Sim | Não | PSP do pagador, sozinho |
| `PAGAMENTO_RECUSADO_DETENTORA` | Sim | Sim | Não | PSP do pagador, sozinho |
| `NAO_INFORMADO` | Sim | Sim | **Sim** | **PSI, até as 12h** |
| `PAGAMENTO_RECUSADO_SPI` | Sim | Sim | **Sim** | **PSI, até as 12h** |
| `FALHA_INFRAESTRUTURA_SPI` | Sim | Sim | **Sim** | **PSI, até as 12h** |
| `FALHA_INFRAESTRUTURA_ICP` | Sim | Sim | **Sim** | **PSI, até as 12h** |
| `FALHA_INFRAESTRUTURA_PSP_RECEBEDOR` | Sim | Sim | **Sim** | **PSI, até as 12h** |
| `FALHA_INFRAESTRUTURA_DETENTORA` | Sim | Não | Não | PSI, com nova tentativa em outro dia |
| `TITULARIDADE_INCONSISTENTE` | Não se aplica | Não | Não | Cobrar por outro meio e corrigir o cadastro |

### Quantas vezes dá para tentar

| Tipo | Limite | Fonte |
|---|---|---|
| Primeira cobrança, após recusa | Sem número definido. O limite é o prazo: 2 dias antes | IN 513, art. 6º, § 2º |
| No mesmo dia | Pelo menos 1 em cada janela. O PSP do pagador pode fazer mais, até as 21h | IN 513, art. 7º, § 3º |
| Em outro dia | 3 datas, em 7 dias, ou 5 se for semanal. **Cada data tem as duas janelas** | Página de tentativas |

Exemplo oficial: data original em 16/09/2024 e novas tentativas em 18, 20 e 22/09.

## 13. Situação final

| Resultado | Situação na API | Equivale, na API Pix | O que cada parte faz |
|---|---|---|---|
| Recebida, em validação | `RCVD` | `SOLICITADA` | O PSI espera o webhook ou consulta |
| **Sucesso** | `SCHD` | `AGENDADA` | Segue para a efetivação no dia previsto |
| Retida para análise | `PDNG` | Não há | O PSI espera. Ainda pode ser cancelada |
| **Falha** | `RJCT` | `REJEITADA` | O PSI lê o `rejectionReason` e decide, conforme a [seção 12](#12-erros-e-novas-tentativas) |
| **Cancelamento** | `CANC` | Cancelada | O agendamento deixa de existir |

Depois vêm as situações da efetivação: `ACCP` (pronto), `ACPD` (enviado) e `ACSC` (pago).

Se o consentimento for revogado, os agendamentos dos dias seguintes vão a `RJCT`, com `CONSENTIMENTO_REVOGADO`. O do próprio dia segue. Esse código não está na especificação. Ver [seção 15](#15-interpretações-e-dúvidas-em-aberto).

Um agendamento não pode ser alterado. Para corrigir, o PSI cancela e cria outro.

## 14. Experiência nos canais

### Canais do cliente

| Canal | O que deve ter |
|---|---|
| PSP do pagador | [Igual ao direto](direto.md#canais-do-cliente): agendamento visível, cancelamento até 23h59 da véspera, avisos e valor máximo |
| PSI | Permitir **cancelar** o agendamento. O cliente pode cancelar no PSI ou no PSP do pagador |

### Canais internos

**A definir pelo PSP e pelo PSI.** Nossa sugestão do que mostrar:

- `recurringPaymentId`, `originalRecurringPaymentId`, E2E, ciclo e data prevista;
- situação e motivo, com o horário do webhook e da consulta;
- no PSI, um alerta para as falhas que exigem novo E2E **até as 12h**;
- no PSI, um bloqueio para o motivo de saldo ou limite não chegar à empresa.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Interpretação | Nova tentativa em outro dia com o mesmo E2E | A página de tentativas diz que pode, no exemplo de falta de saldo, mas a regra pede novo E2E. O E2E leva a data, e a chamada o exige. **Sempre novo** |
| Interpretação | Saldo e limite diário no agendamento | A API prevê os códigos porque serve também a pagamentos imediatos. A IN 513 só manda verificar saldo e limite no dia do pagamento |
| Interpretação | O guia oficial ainda descreve a API 2.1 | Ele cita `MANU` e nova tentativa pela mesma chamada. Vale a 2.2.1: `AUTO` e `/retry` |
| Interpretação | As 2 horas valem também aqui | A IN 513 não separa as variantes. O `201` não prova que agendou: espere `SCHD` |
| Interpretação | Dia do envio da nova tentativa | O guia fala em enviar na véspera. A página da 2.2.1 diz "até" 23h59 da véspera. Enviar na véspera atende às duas |
| Dúvida | `CONSENTIMENTO_REVOGADO` | Está nas páginas de situações e de tentativas, mas não na lista da especificação 2.2.1. O PSI deve tratar como `CONSENTIMENTO_INVALIDO` |
| Dúvida | Código para segunda cobrança no mesmo ciclo | A API não indica. `LIMITE_PERIODO_QUANTIDADE_EXCEDIDO` parece servir, mas é só das Transferências Inteligentes. O PSI deve barrar antes |
| Dúvida | Código quando o consentimento não permite nova tentativa | A API não indica. O PSI deve barrar antes |
| Dúvida | `SCHD` que não chega em 2 horas | Não há regra. Sugestão: consultar, alertar e **não** criar outra cobrança sem saber a situação da primeira |

Todas as divergências estão em [divergências e lacunas](../00-referencias/divergencias-e-lacunas.md).

## 16. Fontes

- **IN BCB 513/2024**, arts. 5º a 8º, com destaque para o art. 5º, § 9º (PSI) e o art. 7º, §§ 17 e 18 (`pacs.008`, redação da IN 743).
- **API Pagamentos Automáticos 2.2.1**: [informações gerais](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/2114125847), [situações](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/2114125903), [tentativas](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/2114126015) e [mudanças da versão](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/2130018305).
- **[Guia de implementação do Pix Automático](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/628457473)**, do Open Finance: seções 2.1, 2.2 e 3.4. Escrito para a API 2.1.
- **[Diretório de Participantes](https://data.directory.openbankingbrasil.org.br/participants)**, consultado em 20/12/2026: versões em produção.
- **[Informe 905](https://us5.campaign-archive.com/?u=49f5ff8910ce85bdb1d9a7864&id=3191e0c4af)**, de 10/06/2026: preenchimento da `pacs.008` e recusa `CH16`.
- **Requisitos Mínimos para a Experiência do Usuário 7.3**, capítulo do Pix Automático.
- **Catálogo do SPI 5.13.2**: `pacs.008`.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. A data da última conferência está no topo, em `normas_conferidas_em`.

O passo a passo está em [como atualizar a documentação](../00-referencias/como-atualizar.md). Aqui, a fonte que mais muda é a **API do Open Finance**, e ela tem calendário próprio, separado dos books do SPI.

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| 01/07/2027 | Res. BCB 587, art. 3º, f, do Regulamento: a conta-salário passa a poder **pagar** só Pix Automático. Hoje é recusada com `SA01` | Seções 8 e 10 (linha do pagador) |
| Sem data | Fim do uso da 2.2.0, que 3 instituições ainda têm | Seção 1: conferir no Diretório de Participantes |
| 01/03/2027 | Requisitos de Experiência 7.4 | Seções 5 e 14 |
| 27/06/2027 | Book 5.14 em produção no SPI | Seção 6: campos da `pacs.008` |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| API: especificação | 2.2.1 | 1, 6, 7, 8, 12 e 13 | [códigos](../00-referencias/codigos-de-erro.md) e [divergências](../00-referencias/divergencias-e-lacunas.md) |
| API: página de tentativas | 2.2.1 | 1, 4, 11 e 12 | [códigos](../00-referencias/codigos-de-erro.md), [prazos](../00-referencias/prazos.md) e [limites](../00-referencias/limites.md) |
| Guia de implementação do Open Finance | Escrito para a 2.1 | 4, 5 e 15 | [comunicações](../00-referencias/comunicacoes-ao-cliente.md) |
| IN BCB 513 | Redação da IN 743 | 1, 4, 6 e 15 | [prazos](../00-referencias/prazos.md) e [limites](../00-referencias/limites.md) |
| Requisitos de Experiência | 7.3 | 5 e 14 | [comunicações](../00-referencias/comunicacoes-ao-cliente.md) |
| Book do SPI: `pacs.008` | 5.13.2 | 6 | [mensagens e campos](../00-referencias/mensagens-e-campos.md) |

Para saber a versão em produção, consulte o Diretório de Participantes e procure a família `payments-pix-recurring-payments-automatic`.
