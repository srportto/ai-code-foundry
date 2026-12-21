---
fluxo: agendamento
variante: indireto
subfluxos: [AGND, RIFL, NTAG]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Agendamento: indireto

## 1. Fluxo e variante

O agendamento é o mesmo do [direto](direto.md#1-fluxo-e-variante). Muda o **caminho**: o PSP indireto não se conecta ao BCB. Um participante direto, o **liquidante**, envia e recebe as mensagens em nome dele.

| | PSP indireto | Liquidante |
|---|---|---|
| **Tem a conta do cliente?** | Sim | Não |
| **Compara e decide** | Sim | Não. Repassa |
| **Fala com a ICOM** | Não | Sim |
| **Aparece na `pain.013`** | Sim, como PSP do pagador ou do recebedor | Só no cabeçalho e no `idMensagem` |

Cada PSP indireto tem **um só liquidante** (Regulamento do SPI, art. 14, § 4º). Bancos comerciais e bancos múltiplos com carteira comercial não podem ser indiretos (art. 14, § 1º).

Este documento descreve os dois PSPs como indiretos. Se só um for, o lado do direto segue o [direto](direto.md), sem liquidante.

### Os três tipos de agendamento

`AGND`, `RIFL` e `NTAG`: [iguais ao direto](direto.md#os-três-tipos-de-agendamento). A escolha depois de uma falha também [é igual](direto.md#qual-tipo-usar-depois-de-uma-falha).

## 2. Desenho

### Visão macro

O fluxo todo, com PSPs e liquidantes diferentes: quem participa, os vínculos entre eles e por onde o dinheiro passa. Os passos numerados são os do **pagamento**. O agendamento acontece antes, pela ICOM, com os liquidantes no meio.

```mermaid
flowchart LR
    %% Visão macro do Pix Automático entre participantes indiretos
    n0["BCB: SPI"]
    n1["Contas PI"]
    n2["Conta PI: SANTANDER"]
    n3["Conta PI: ITAU"]
    n4["Empresa"]
    n5["Claro"]
    n6["Cliente"]
    n7["PSP recebedor INDIRETO"]
    n8["Liquidante do PSP recebedor DIRETO"]
    n9["Liquidante do PSP pagador DIRETO"]
    n10["PSP pagador INDIRETO"]
    n11["Fintech B"]
    n12["Conta do Breno na Fintech B − R$ 100"]
    n13["Saldo da Fintech B, controlado pelo Itau − R$ 100"]
    n14["Conta PI do Itau, no BCB − R$ 100"]
    n15["Conta PI do Santander, no BCB + R$ 100"]
    n16["Saldo da Fintech A, controlado pelo Santander + R$ 100"]
    n17["Conta da Claro na Fintech A + R$ 100"]
    n4 --> n7
    n7 -->|"6"| n8
    n8 -->|"8"| n0
    n0 --> n9
    n9 -->|"8"| n10
    n1 --> n0
    n8 -.-> n2
    n3 -.-> n9
    n5 -.-> n6
    n6 -.-> n11
    n7 -.->|"6"| n8
    n9 -.->|"8"| n10
    n12 --> n13
    n13 --> n14
    n14 --> n15
    n15 --> n16
    n16 --> n17
```

**Legenda do desenho**

- Pix Automático com participantes indiretos Os dois PSPs são indiretos e usam liquidantes diferentes
- BCB (Banco Central do Brasil)
- Conta PI: outro participante (direto)
- Conta PI: outro participante (direto)
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- Breno, além de contratar serviços da Claro, tem na Fintech B sua conta principal para pagamento de contas.
- A Fintech A contratou o Santander como liquidante. Ele fala com o SPI por ela e usa a própria Conta PI.
- A Fintech B contratou o Itau como liquidante. Ele fala com o SPI por ela e usa a própria Conta PI.
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- **Passos do pagamento**
  1. A Fintech B bloqueia o valor na conta do Breno e pede a liquidação ao Itau.
  2. O Itau envia a ordem ao SPI (pacs.008).
  3. O SPI bloqueia o valor na Conta PI do Itau.
  4. O SPI envia a ordem ao Santander.
  5. O Santander repassa os dados à Fintech A.
  6. A Fintech A valida a conta da Claro e dá o aceite. O Santander envia o aceite ao SPI (pacs.002).
  7. O SPI transfere da Conta PI do Itau para a do Santander.
  8. O SPI confirma aos liquidantes, que avisam as fintechs. A Fintech A credita a Claro e a Fintech B debita o Breno.
- **Observações**
  - Só um lado é indireto: no lado direto não há liquidante. O próprio PSP fala com o SPI e usa a própria Conta PI.
  - Mesmo liquidante nos dois lados: o pagamento não passa pelo SPI. O liquidante ajusta os saldos internos.
  - Falta saldo na Conta PI do liquidante: o SPI rejeita a ordem, mesmo que o Breno tenha dinheiro.
  - Fintech A e Fintech B são nomes fictícios. Banco com carteira comercial, como Itau e Santander, não pode ser indireto.
- *Fontes: Manual de Fluxos do Pix 2.1, seção 3.2.1, Regulamento do SPI (Resolução BCB 195), arts. 2º, 14 e 36. Conferido em 20/12/2026.*

Os cenários estão em [Cenários de participantes](#cenários-de-participantes).

### Caminho das mensagens

```mermaid
sequenceDiagram
    %% Caminho das mensagens entre participantes indiretos
    participant P0 as Empresa recebedora (Claro)
    participant P1 as PSP recebedor INDIRETO (Fintech A)
    participant P2 as Liquidante DIRETO (Santander)
    participant P3 as BCB ICOM e SPI
    participant P4 as Liquidante DIRETO (Itau)
    participant P5 as PSP pagador INDIRETO (Fintech B)
    participant P6 as Cliente pagador (Breno)
    Note over P0: 1. Autorização
    P0->>P1: dados da recorrência
    P1-->>P2: pedido
    P2->>P3: pain.009
    P3->>P4: pain.009
    P4-->>P5: repasse
    P5-->>P4: pedido
    P4->>P3: pain.012 (recebido)
    P3->>P2: pain.012 (recebido)
    P2-->>P1: repasse
    P5->>P6: pedido pendente
    P6->>P5: autoriza
    P5-->>P4: pedido
    P4->>P3: pain.012 (autorizado)
    P3->>P2: pain.012 (autorizado)
    P2-->>P1: repasse
    P1->>P0: autorizado
    P1-->>P2: pedido
    P2->>P3: pain.012 (resposta)
    P3->>P4: pain.012 (resposta)
    P4-->>P5: repasse
    P5->>P6: concluída
    Note over P0: 2a. Empresa cancela
    P0->>P1: cancela
    P1-->>P2: pedido
    P2->>P3: pain.011
    P3->>P4: pain.011
    P4-->>P5: repasse
    P5->>P6: aviso
    P5-->>P4: pedido
    P4->>P3: pain.012 (até 12 h)
    P3->>P2: pain.012 (até 12 h)
    P2-->>P1: repasse
    P1->>P0: cancelada
    Note over P0: 2b. Cliente cancela
    P6->>P5: cancela
    P5-->>P4: pedido
    P4->>P3: pain.011
    P3->>P2: pain.011
    P2-->>P1: repasse
    P1->>P0: cancelada
    P1-->>P2: pedido
    P2->>P3: pain.012 (até 12 h)
    P3->>P4: pain.012 (até 12 h)
    P4-->>P5: repasse
    P5->>P6: confirmação
    Note over P0: 2c. Empresa atualiza
    P0->>P1: PATCH /rec/{idRec}
    P1->>P0: atualizada
    Note over P0: 2d. Cliente atualiza
    P6->>P5: altera
    P5->>P6: confirmação
    Note over P0: 3. Agendamento
    P0->>P1: cobrança (txid)
    P1-->>P2: pedido
    P2->>P3: pain.013
    P3->>P4: pain.013
    P4-->>P5: repasse
    P5-->>P4: pedido
    P4->>P3: pain.014
    P3->>P2: pain.014
    P2-->>P1: repasse
    P1->>P0: agendada ou recusada
    P5->>P6: aviso
    Note over P0: 4a. Empresa cancela
    P0->>P1: cancela
    P1-->>P2: pedido
    P2->>P3: camt.055
    P3->>P4: camt.055
    P4-->>P5: repasse
    P5->>P6: aviso
    P5-->>P4: pedido
    P4->>P3: camt.029 (até 12 h)
    P3->>P2: camt.029 (até 12 h)
    P2-->>P1: repasse
    P1->>P0: cancelada
    Note over P0: 4b. Cliente cancela
    P6->>P5: cancela
    P5-->>P4: pedido
    P4->>P3: camt.055
    P3->>P2: camt.055
    P2-->>P1: repasse
    P1->>P0: cancelada
    P1-->>P2: pedido
    P2->>P3: camt.029 (até 12 h)
    P3->>P4: camt.029 (até 12 h)
    P4-->>P5: repasse
    P5->>P6: confirmação
    Note over P0: 4c. Empresa atualiza
    P0->>P1: nova cobrança
    P1-->>P2: pedido
    P2->>P3: pain.013 (nova)
    P3->>P4: pain.013 (nova)
    P4-->>P5: repasse
    P5-->>P4: pedido
    P4->>P3: pain.014
    P3->>P2: pain.014
    P2-->>P1: repasse
    P1->>P0: agendada ou recusada
    P5->>P6: aviso
    Note over P0: 4d. Cliente atualiza
    P6->>P5: consulta
    P5->>P6: valor, data e empresa
    Note over P0: 5. Efetivação
    P5-->>P4: pedido
    P4->>P3: pacs.008
    P3->>P2: pacs.008
    P2-->>P1: repasse
    P1-->>P2: aceite
    P2->>P3: pacs.002 (aceite)
    P3->>P2: pacs.002 (liquidado)
    P3->>P4: pacs.002 (liquidado)
    P2-->>P1: repasse
    P4-->>P5: repasse
    P1->>P0: crédito
    P5->>P6: débito e aviso
```

O agendamento é a faixa **3**.

As faixas **2** e **4** mostram o que a empresa e o cliente podem cancelar e atualizar: `a` e `b` são cancelamentos, `c` e `d` são atualizações. São os mesmos do [direto](direto.md#caminho-das-mensagens), com os liquidantes no caminho.

As setas "pedido" e "repasse", entre o PSP indireto e o liquidante, não são mensagens do SPI. O contrato entre os dois define o formato.

### Cenários de participantes

O desenho anterior mostra as **mensagens**. Os quatro abaixo mostram **quem participa e por onde o dinheiro passa** depois, na efetivação:

| Cenário | Existe? | Como fica o agendamento |
|---|---|---|
| [1. PSPs e liquidantes diferentes](#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Por `pain.013` e `pain.014`, pela ICOM, entre os liquidantes |
| [2. PSPs diferentes, mesmo liquidante](#cenário-2-psps-diferentes-mesmo-liquidante) | **Sim** | Os dados são os mesmos. O caminho não está claro nas fontes |
| [3. Mesmo PSP, mesmo liquidante](#cenário-3-mesmo-psp-mesmo-liquidante) | **Sim** | Interno, sem mensagens |
| [4. Mesmo PSP, liquidantes diferentes](#cenário-4-mesmo-psp-liquidantes-diferentes) | Não | Não se aplica |

Clique em cada cenário para abrir o desenho.

#### Cenário 1: PSPs e liquidantes diferentes

É o caso descrito na maior parte deste documento. O pagamento passa pelo SPI, entre as Contas PI dos dois liquidantes.

<details>
<summary>Ver o desenho</summary>

```mermaid
flowchart LR
    %% Dois PSPs indiretos, cada um com o próprio liquidante
    n0["BCB: SPI"]
    n1["Contas PI"]
    n2["Conta PI: SANTANDER"]
    n3["Conta PI: ITAU"]
    n4["Empresa"]
    n5["Claro"]
    n6["Cliente"]
    n7["PSP recebedor INDIRETO"]
    n8["Liquidante do PSP recebedor DIRETO"]
    n9["Liquidante do PSP pagador DIRETO"]
    n10["PSP pagador INDIRETO"]
    n11["Fintech B"]
    n12["Conta do Breno na Fintech B − R$ 100"]
    n13["Saldo da Fintech B, controlado pelo Itau − R$ 100"]
    n14["Conta PI do Itau, no BCB − R$ 100"]
    n15["Conta PI do Santander, no BCB + R$ 100"]
    n16["Saldo da Fintech A, controlado pelo Santander + R$ 100"]
    n17["Conta da Claro na Fintech A + R$ 100"]
    n4 --> n7
    n7 -->|"6"| n8
    n8 -->|"8"| n0
    n0 --> n9
    n9 -->|"8"| n10
    n1 --> n0
    n8 -.-> n2
    n3 -.-> n9
    n5 -.-> n6
    n6 -.-> n11
    n7 -.->|"6"| n8
    n9 -.->|"8"| n10
    n12 --> n13
    n13 --> n14
    n14 --> n15
    n15 --> n16
    n16 --> n17
```

**Legenda do desenho**

- Pix Automático com participantes indiretos Os dois PSPs são indiretos e usam liquidantes diferentes
- BCB (Banco Central do Brasil)
- Conta PI: outro participante (direto)
- Conta PI: outro participante (direto)
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- Breno, além de contratar serviços da Claro, tem na Fintech B sua conta principal para pagamento de contas.
- A Fintech A contratou o Santander como liquidante. Ele fala com o SPI por ela e usa a própria Conta PI.
- A Fintech B contratou o Itau como liquidante. Ele fala com o SPI por ela e usa a própria Conta PI.
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- **Passos do pagamento**
  1. A Fintech B bloqueia o valor na conta do Breno e pede a liquidação ao Itau.
  2. O Itau envia a ordem ao SPI (pacs.008).
  3. O SPI bloqueia o valor na Conta PI do Itau.
  4. O SPI envia a ordem ao Santander.
  5. O Santander repassa os dados à Fintech A.
  6. A Fintech A valida a conta da Claro e dá o aceite. O Santander envia o aceite ao SPI (pacs.002).
  7. O SPI transfere da Conta PI do Itau para a do Santander.
  8. O SPI confirma aos liquidantes, que avisam as fintechs. A Fintech A credita a Claro e a Fintech B debita o Breno.
- **Observações**
  - Só um lado é indireto: no lado direto não há liquidante. O próprio PSP fala com o SPI e usa a própria Conta PI.
  - Mesmo liquidante nos dois lados: o pagamento não passa pelo SPI. O liquidante ajusta os saldos internos.
  - Falta saldo na Conta PI do liquidante: o SPI rejeita a ordem, mesmo que o Breno tenha dinheiro.
  - Fintech A e Fintech B são nomes fictícios. Banco com carteira comercial, como Itau e Santander, não pode ser indireto.
- *Fontes: Manual de Fluxos do Pix 2.1, seção 3.2.1, Regulamento do SPI (Resolução BCB 195), arts. 2º, 14 e 36. Conferido em 20/12/2026.*

</details>

#### Cenário 2: PSPs diferentes, mesmo liquidante

O pagamento fica **fora do SPI**: o liquidante ajusta os saldos nos próprios livros. No agendamento, os dois PSPs ainda precisam trocar o pedido e a resposta. Não achamos regra que diga se isso passa pela ICOM ou fica só no liquidante. Ver [seção 15](#15-interpretações-e-dúvidas-em-aberto).

<details>
<summary>Ver o desenho</summary>

```mermaid
flowchart LR
    %% Dois PSPs indiretos com o mesmo liquidante
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["PSP recebedor INDIRETO"]
    n4["PSP pagador INDIRETO"]
    n5["Fintech B"]
    n6["Conta interna: FINTECH A + R$ 100"]
    n7["Conta interna: FINTECH B − R$ 100"]
    n8["BCB: ICOM"]
    n9["A Fintech A contratou o Itau como liquidante."]
    n10["A Fintech B também contratou o Itau como liquidante."]
    n11["Conta do Breno na Fintech B − R$ 100"]
    n12["Saldo da Fintech B, controlado pelo Itau − R$ 100"]
    n13["Saldo da Fintech A, controlado pelo Itau + R$ 100"]
    n14["Conta da Claro na Fintech A + R$ 100"]
    n7 -->|"4"| n6
    n0 --> n3
    n1 -.-> n2
    n2 -.-> n5
    n11 --> n12
    n12 --> n13
    n13 --> n14
```

**Legenda do desenho**

- Pix Automático com participantes indiretos Os dois PSPs são indiretos e usam o mesmo liquidante: o pagamento não passa pelo SPI
- Liquidante dos dois PSPs DIRETO
- Controle interno de saldos
- BCB (Banco Central do Brasil)
- BCB: SPI não é usado aqui
- Conta PI: ITAU saldo não muda
- trck.002 e camt.025
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- Breno, além de contratar serviços da Claro, tem na Fintech B sua conta principal para pagamento de contas.
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- Conta PI do Itau, no BCB sem mudança
- **Passos do pagamento**
  1. A Fintech B bloqueia o valor na conta do Breno e pede a liquidação ao Itau.
  2. O Itau vê que também é o liquidante da Fintech A e envia os dados a ela, sem usar o SPI.
  3. A Fintech A valida a conta da Claro e dá o aceite ao Itau.
  4. O Itau ajusta os saldos internos: diminui o da Fintech B e aumenta o da Fintech A.
  5. O Itau confirma às duas. A Fintech A credita a Claro e a Fintech B debita o Breno.
  6. Depois, o Itau informa a transação ao BCB (trck.002). O BCB responde se gravou (camt.025).
- **Observações**
  - Por que não usa o SPI: o dinheiro sairia da Conta PI do Itau e voltaria para ela mesma.
  - Se a ordem for enviada ao SPI: ele recusa com o código AG12.
  - Prazo do passo 6: até 30 dias após a liquidação. A meta é criar 99% dos avisos em até 300 segundos.
  - Se um dos PSPs for o próprio Itau: o pagamento também fica fora do SPI.
  - Fintech A e Fintech B são nomes fictícios. O Itau como liquidante delas é só um exemplo.
- *Fontes: Manual de Fluxos do Pix 2.1, seção 3.4.1, Manual de Tempos do Pix 7.0, seções 1.4 e 4, IN BCB 32, art. 2º-A, planilha PACS002 do SPI 5.13.2. Conferido em 20/12/2026.*

</details>

#### Cenário 3: mesmo PSP, mesmo liquidante

O PSP indireto compara, agenda e paga nos próprios sistemas. O liquidante não participa. É [igual ao direto](direto.md#quando-os-dois-clientes-são-do-mesmo-psp).

<details>
<summary>Ver o desenho</summary>

```mermaid
flowchart LR
    %% Cliente e empresa com conta no mesmo PSP indireto
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["Fintech A"]
    n4["Conta da CLARO + R$ 100"]
    n5["Conta do BRENO − R$ 100"]
    n6["A Fintech A contratou o Itau como liquidante."]
    n7["BCB: ICOM"]
    n8["Conta do Breno na Fintech A − R$ 100"]
    n9["Conta da Claro na Fintech A + R$ 100"]
    n1 -.-> n2
    n5 -->|"2"| n4
    n2 -.-> n3
    n8 --> n9
```

**Legenda do desenho**

- Pix Automático com participante indireto Mesmo PSP e mesmo liquidante: o pagamento fica dentro do PSP
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- PSP do pagador e do recebedor INDIRETO
- Livros do próprio PSP
- Breno, além de contratar serviços da Claro, tem na Fintech A sua conta principal para pagamento de contas.
- Liquidante DIRETO
- Conta interna: FINTECH A saldo não muda
- BCB (Banco Central do Brasil)
- BCB: SPI não é usado aqui
- Conta PI: ITAU saldo não muda
- trck.002 e camt.025
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- Saldo da Fintech A, controlado pelo Itau sem mudança
- Conta PI do Itau, no BCB sem mudança
- **Passos do pagamento**
  1. A Fintech A confere o saldo do Breno e valida a conta da Claro.
  2. A Fintech A debita o Breno e credita a Claro, nos próprios livros.
  3. A Fintech A avisa a Claro e o Breno.
  4. Depois, a transação é informada ao BCB (trck.002), pela conexão do Itau. O BCB responde se gravou (camt.025).
- **Observações**
  - Por que não usa o SPI: entre clientes do mesmo PSP, a liquidação é feita nos sistemas dele, direto ou indireto.
  - O Itau não movimenta dinheiro: o total da Fintech A continua igual.
  - Passo 4 é interpretação nossa: a norma manda o participante avisar o BCB, mas só o PSP direto se conecta à ICOM. Prazo: até 30 dias. A meta é criar 99% dos avisos em até 300 segundos.
  - Pix Automático: autorização, agendamento e cancelamento também ficam dentro do PSP, sem mensagens pain e camt.
  - Fintech A é um nome fictício.
- *Fontes: Regulamento do Pix (Resolução BCB 1), art. 34, Manual de Fluxos do Pix 2.1, seções 3.3.1 e 5, Manual de Tempos do Pix 7.0, seções 1.4 e 4, IN BCB 32, art. 2º-A. Conferido em 20/12/2026.*

</details>

#### Cenário 4: mesmo PSP, liquidantes diferentes

**Não existe.** O PSP indireto tem um só liquidante. Para trocar, o anterior precisa encerrar a relação antes.

<details>
<summary>Ver por que não é possível</summary>

```mermaid
---
title: Cenário não existe
---
flowchart LR
    %% Cenário impossível: um PSP indireto com dois liquidantes
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["Fintech A"]
    n4["Conta da CLARO + R$ 100"]
    n5["Conta do BRENO − R$ 100"]
    n6["Liquidante atual único permitido"]
    n7["Segundo liquidante ao mesmo tempo"]
    n1 -.-> n2
    n5 --> n4
    n2 -.-> n3
```

**Legenda do desenho**

- Pix Automático com participante indireto Mesmo PSP e liquidantes diferentes
- ESTE CENÁRIO NÃO É POSSÍVEL
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- PSP do pagador e do recebedor INDIRETO
- Livros do próprio PSP
- Breno, além de contratar serviços da Claro, tem na Fintech A sua conta principal para pagamento de contas.
- **Por que não é possível**
  - Cada PSP indireto tem um único liquidante. O Regulamento do SPI não permite dois ao mesmo tempo.
  - O SPI barra a tentativa: se o Santander tentar registrar a Fintech A, o pedido fica suspenso e vence em 24 horas, se o Itau não encerrar o vínculo.
  - O pagamento nem precisa de liquidante: entre clientes do mesmo PSP, tudo ocorre nos livros dele.
- **O que é possível no lugar**
  - Mesmo PSP: o pagamento ocorre nos livros dele.
  - Trocar de liquidante: pode, mas o novo só assume depois que o anterior sai.
  - Para ter dois liquidantes, pagador e recebedor precisam estar em PSPs diferentes.
- *Fontes: Regulamento do SPI (Resolução BCB 195), arts. 14, § 4º, e 16, §§ 5º a 10, Regulamento do Pix (Resolução BCB 1), art. 34. Fintech A é um nome fictício. Conferido em 20/12/2026.*

</details>

## 3. Diagrama de sequência

### `AGND` e `NTAG`

```mermaid
sequenceDiagram
    autonumber
    participant E as Empresa
    participant R as PSP recebedor (indireto)
    participant LR as Liquidante do recebedor
    participant I as BCB (ICOM)
    participant LP as Liquidante do pagador
    participant P as PSP pagador (indireto)
    participant C as Cliente
    E->>R: Cobrança (AGND) ou pedido de nova data (NTAG)
    R->>R: Compara com a recorrência
    alt Não confere
        R-->>E: Recusa, sem enviar ao outro PSP
    else Confere
        R->>LR: Pedido, no formato do contrato
        LR->>I: pain.013
        I->>LP: pain.013
        LP->>P: Repasse
        P->>P: Compara com a autorização
        alt Aceita, em até 2 horas
            P->>P: Agenda
            P->>LP: Aceito
            LP->>I: pain.014 (ACSP)
            I->>LR: pain.014 (ACSP)
            LR->>R: Repasse
            R-->>E: Agendada
            P-->>C: Aviso de agendamento, se não estiver desligado
        else Recusa
            P->>LP: Recusado, com o código
            LP->>I: pain.014 (RJCT e código)
            I->>LR: pain.014 (RJCT e código)
            LR->>R: Repasse
            R-->>E: Recusada, com o motivo
            P-->>C: Aviso, se o motivo for o valor
        end
    end
```

### `RIFL`

```mermaid
sequenceDiagram
    autonumber
    participant R as PSP recebedor (indireto)
    participant LR as Liquidante do recebedor
    participant I as BCB (ICOM)
    participant LP as Liquidante do pagador
    participant P as PSP pagador (indireto)
    Note over LP,P: A ordem foi ao SPI e falhou
    P->>LP: Pede o cancelamento (FAIL)
    LP->>I: camt.055 (FAIL)
    I->>LR: camt.055 (FAIL)
    LR->>R: Repasse
    R->>LR: Aceita o cancelamento
    LR->>I: camt.029 (ACCR)
    I->>LP: camt.029 (ACCR)
    LP->>P: Repasse
    R->>LR: Pede o reenvio (RIFL)
    LR->>I: pain.013 (RIFL, mesmo txid e novo E2E)
    I->>LP: pain.013 (RIFL)
    LP->>P: Repasse
    P->>P: Compara e agenda para o mesmo dia
    P->>LP: Resposta
    LP->>I: pain.014
    I->>LR: pain.014
    LR->>R: Repasse
    Note over P: O cliente não é avisado do reenvio
```

## 4. Regras de tempo

Os prazos são [iguais aos do direto](direto.md#4-regras-de-tempo). **Nenhum aumenta por causa do liquidante:** o repasse consome parte do tempo.

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Enviar `AGND` | De **10 a 2 dias** corridos antes | PSP do recebedor. O liquidante precisa enviar dentro do prazo | `FCD1` ou `FCD2` | IN 513, art. 5º, § 1º |
| Agendar | **2 horas** após receber a `pain.013` | PSP do pagador | A norma não diz | IN 513, art. 6º |
| Enviar `RIFL` | Até as **21h** do dia previsto | PSP do recebedor | O PSP do pagador não aceita mais | IN 513, art. 7º, § 14 |
| Enviar `NTAG` | Até **23h59 da véspera** da nova data | PSP do recebedor | Sem código próprio | IN 513, art. 7º, § 9º |

**Recomendação nossa:** defina no contrato com o liquidante o tempo máximo de cada repasse. Para não ter `FCD2`, não deixe o envio para os últimos minutos do último dia.

### Como calcular as datas

[Igual ao direto](direto.md#como-calcular-as-datas), com os mesmos exemplos.

## 5. Comunicações ao cliente

[Iguais às do direto](direto.md#5-comunicações-ao-cliente). Quem avisa é o **PSP em que o cliente tem conta**, e não o liquidante:

- O PSP indireto do pagador avisa o cliente.
- O PSP indireto do recebedor avisa a empresa.

## 6. Comunicações com o SPI ou fluxo interno

As mensagens e os canais são os mesmos do direto. Entram as etapas entre cada PSP indireto e o liquidante.

### `AGND` e `NTAG`

| Ordem | Mensagem ou chamada | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | Criar a cobrança (`AGND`), ou `POST /cobr/{txid}/retentativa/{data}` (`NTAG`) | Empresa | PSP do recebedor | API Pix ou arquivo | Cobrança criada ou recusada |
| 2 | Pedido de envio | PSP do recebedor | Liquidante do recebedor | Definido em contrato | Confirmação do envio |
| 3 | `pain.013` | Liquidante do recebedor | Liquidante do pagador | Secundário | `pain.014`, após o agendamento |
| 4 | Repasse da cobrança | Liquidante do pagador | PSP do pagador | Definido em contrato | Aceita ou recusada, com o código |
| 5 | `pain.014` | Liquidante do pagador | Liquidante do recebedor | Secundário | Não há |
| 6 | Repasse da resposta | Liquidante do recebedor | PSP do recebedor | Definido em contrato | Não há |
| 7 | Situação da cobrança | PSP do recebedor | Empresa | API Pix ou arquivo | Não há |

### `RIFL`

A ordem das mensagens é [igual à do direto](direto.md#rifl-1): `camt.055`, `camt.029`, `pain.013` e `pain.014`. Cada uma ganha um pedido antes e um repasse depois.

### O que combinar com o liquidante

A conexão entre os dois é contratual (Regulamento do SPI, art. 7º, § 2º). **Sugestão nossa** do que o contrato precisa cobrir:

| Tema | O que definir |
|---|---|
| Conteúdo | Todos os campos da `pain.013` e da `pain.014`, sem perda nem mudança |
| Identificadores | Quem gera o `txid` e o E2E |
| Erros | O repasse do código original, sem trocar por um genérico |
| Tempo | O máximo para repassar nos dois sentidos |
| Duplicidade | Como reconhecer um pedido repetido |
| Falha | O que fazer quando a conexão cai, e como saber o que já foi enviado |

### Quando os dois clientes são do mesmo PSP

[Igual ao direto](direto.md#quando-os-dois-clientes-são-do-mesmo-psp). O liquidante não participa.

## 7. Validações

As validações, os códigos e as dispensas da `RIFL` são [iguais aos do direto](direto.md#7-validações). **Quem tem a conta e a autorização é quem compara**: o PSP indireto.

| Validação | Quem faz | Código se falhar |
|---|---|---|
| Cobrança conforme a autorização, antes de enviar | PSP indireto do recebedor | Não envia |
| Formato da mensagem, antes de enviar | Liquidante do recebedor (sugestão nossa) | Devolve ao PSP indireto |
| Cobrança conforme a autorização, ao receber | PSP indireto do pagador | Os mesmos códigos da `pain.014` |

O liquidante deve garantir que os indiretos atendidos por ele cumpram o Regulamento do SPI e tenham capacidade técnica (art. 18, VI). Isso não passa para ele a decisão de agendar.

**Regras verificáveis desta seção:** `PXA-AGD-01`, `PXA-AGD-02`, `PXA-AGD-03`, `PXA-AGD-04`, `PXA-AGD-05`, `PXA-AGD-06`, `PXA-AGD-07`, `PXA-AGD-08`, `PXA-VAR-02`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

Os campos são [iguais aos do direto](direto.md#8-preenchimento-dos-campos). O cuidado é **qual ISPB usar**. Exemplo: o PSP recebedor indireto é `22222222`, e o liquidante dele é `55555555`.

| Campo | Obrigatório? | Regra | Exemplo | Armadilha |
|---|---|---|---|---|
| Remetente, no cabeçalho | Sim | ISPB do participante **direto** que envia | `55555555` | Colocar o do indireto |
| `idMensagem` | Sim | `M`, ISPB de quem **envia a mensagem** e 23 letras ou números | `M55555555abcdefghijk000000000001` | Usar o ISPB do indireto, que não envia mensagens ao SPI |
| `participanteDoUsuarioRecebedor` | Sim | ISPB do PSP **em que a empresa tem conta** | `22222222` | Colocar o do liquidante |
| `participanteDoUsuarioPagador` | Sim | ISPB do PSP **em que o cliente tem conta** | `33333333` | Colocar o do liquidante |
| `idFimAFim` | Sim | ISPB de **quem gerou** o código | `E22222222202705171500abcde123456` | Gerar outro no liquidante. O E2E deve chegar igual ao fim do caminho |
| `idRecorrencia` | Sim | O da autorização, sem mudança | `RR2222222220270110abcde123456` | Criar outro após trocar de liquidante |

O SPI descobre sozinho quem é o liquidante, pelo ISPB do indireto. Não há campo para informá-lo na `pain.013`.

Os ISPB da `pacs.008`, na efetivação, devem ser os mesmos da `pain.013`.

## 9. Tipos de conta

[Iguais aos do direto](direto.md#9-tipos-de-conta). As contas do cliente e da empresa ficam no PSP indireto. A Conta PI usada no pagamento é a do liquidante.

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

[Iguais aos do direto](direto.md#11-limites). O PSP indireto define e verifica o limite diário e o valor máximo dos próprios clientes.

O saldo da Conta PI do liquidante **não é verificado no agendamento**. Ele só importa na efetivação.

## 12. Erros e novas tentativas

Os códigos, os efeitos e o número de tentativas são [iguais aos do direto](direto.md#12-erros-e-novas-tentativas). O que é próprio do indireto são as falhas no meio do caminho:

| Situação | Recusa a cobrança ou só a tentativa? | Tentar no mesmo dia? | Como |
|---|---|---|---|
| O pedido não chegou ao liquidante | Nenhuma. A `pain.013` não existe | Sim | Enviar de novo, com os **mesmos** `txid` e E2E |
| O liquidante não confirmou o envio | Não se sabe | Só depois de consultar | Perguntar ao liquidante antes. Se a `pain.013` já saiu, um novo E2E pode duplicar o agendamento |
| A `pain.013` chegou, mas o repasse ao PSP do pagador falhou | Nenhuma ainda | Sim, pelo liquidante | O liquidante do pagador repete o repasse. O prazo de 2 horas continua correndo |
| O liquidante recusou por formato | Nenhuma. A `pain.013` não saiu | Sim | Corrigir e enviar de novo |

Estas linhas são **recomendação nossa**. As normas não tratam de falhas entre o indireto e o liquidante.

## 13. Situação final

[Igual ao direto](direto.md#13-situação-final). A cobrança e a tentativa têm as mesmas situações na API Pix, oferecida pelo PSP indireto do recebedor.

## 14. Experiência nos canais

### Canais do cliente

[Iguais aos do direto](direto.md#canais-do-cliente). As exigências valem para o app do PSP indireto. O cliente não precisa saber quem é o liquidante.

### Canais internos

**A definir pelo PSP.** Além da [sugestão do direto](direto.md#canais-internos), mostre:

- o liquidante usado e o `idMensagem` gerado por ele;
- os horários de cada repasse, para saber onde uma cobrança parou.

## 15. Interpretações e dúvidas em aberto

Valem as [do direto](direto.md#15-interpretações-e-dúvidas-em-aberto) e mais estas:

| Tipo | Tema | Como tratamos |
|---|---|---|
| Interpretação | Quem responde pelas 2 horas | O PSP do pagador, como diz a IN 513. O tempo dos repasses conta dentro do prazo |
| Interpretação | Quem compara a cobrança com a autorização | O PSP indireto, porque é ele quem tem a conta e a autorização |
| Dúvida | Dois indiretos com o mesmo liquidante: a `pain.013` passa pela ICOM? | O Manual de Fluxos, seção 3.4, só trata do **pagamento** nesse caso. Combinar com o liquidante e confirmar com o BCB |
| Dúvida | Agendamento entre um indireto e o próprio liquidante dele | A mesma dúvida. Só o pagamento fora do SPI está claro |
| Dúvida | O que acontece com os agendamentos ao trocar de liquidante | Não achamos regra. Como a `pain.013` só traz o ISPB do indireto, parece que continuam valendo. Confirmar antes da troca |

Todas as divergências estão em [divergências e lacunas](../00-referencias/divergencias-e-lacunas.md).

## 16. Fontes

Valem as [do direto](direto.md#16-fontes) e mais estas:

- **Regulamento do SPI** (Resolução BCB 195/2022), arts. 7º, § 2º, 14, §§ 1º e 4º, 16 e 18: papel do liquidante, contrato e troca.
- **Regulamento do Pix** (Resolução BCB 1/2020), arts. 33 e 34: pagamento fora do SPI.
- **Manual de Fluxos do Pix 2.1**, seção 3.4: pagamento entre indiretos com o mesmo liquidante.
- **Catálogo do SPI 5.13.2**: cabeçalho das mensagens e campos de participante da `pain.013`.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. A data da última conferência está no topo, em `normas_conferidas_em`.

O passo a passo está em [como atualizar a documentação](../00-referencias/como-atualizar.md). Como quase tudo aqui aponta para o [direto](direto.md), **comece por ele** e depois confira se os links e as diferenças ainda valem.

### Mudanças já anunciadas

Valem as [do direto](direto.md#mudanças-já-anunciadas). Nenhuma trata só dos indiretos:

| Data | O que muda | O que rever aqui |
|---|---|---|
| 01/02/2027 | Manual de Fluxos 2.2 | Seção 15: ver se passou a tratar do mesmo liquidante |
| 27/06/2027 | Book 5.14 em produção no SPI | Seções 6 e 8 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| Regulamento do SPI | Conferido em 20/12/2026 | 1, 2, 6, 7 e 15 | [variantes](../00-referencias/variantes.md) |
| Book do SPI: cabeçalho, `pain.013` e `pain.014` | 5.13.2 | 6 e 8 | [mensagens e campos](../00-referencias/mensagens-e-campos.md) e [identificadores](../00-referencias/identificadores.md) |
| IN BCB 513 | Redação da IN 743 | 4 e 15 | [prazos](../00-referencias/prazos.md) |
| Manual de Fluxos | 2.1 | 2, 3 e 15 | [variantes](../00-referencias/variantes.md) |
| API do Open Finance | 2.2.1 | 10 | [variantes](../00-referencias/variantes.md) |
| Contrato com o liquidante | A definir pelo PSP | 4, 6 e 12 | Não há |
| Qualquer fonte do direto | Ver o [direto](direto.md#o-que-rever-conforme-a-fonte-que-mudou) | As que apontam para ele | As mesmas |
