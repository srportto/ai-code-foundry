---
fluxo: agendamento
variante: direto
subfluxos: [AGND, RIFL, NTAG]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Agendamento: direto

## 1. Fluxo e variante

A empresa cria a cobrança e o PSP dela envia o pedido ao PSP do cliente, que compara com a autorização e **agenda**. O cliente não confirma nada. O fluxo começa na cobrança e termina na resposta, aceita ou recusada. Nenhum dinheiro se move aqui.

Nesta variante, os dois PSPs são participantes diretos e falam com o BCB sem intermediário. Veja [variantes e cenários](../00-referencias/variantes.md).

### Os três tipos de agendamento

| | `AGND` | `RIFL` | `NTAG` |
|---|---|---|---|
| **O que é** | Primeira cobrança do ciclo | Reenvio no mesmo dia | Nova tentativa em outro dia |
| **Quando usar** | Em todo ciclo | A ordem **foi ao SPI** e falhou | A ordem **não foi enviada**: faltou saldo, limite ou houve falha operacional |
| **Quem decide** | Empresa | PSP do recebedor. É obrigatório, salvo se foi ele quem recusou a ordem | Empresa, se a autorização permitir |
| **Quando enviar** | De 10 a 2 dias antes | No mesmo dia, até as 21h | Até 23h59 da véspera da nova data |
| **Quantas vezes** | 1 cobrança por ciclo | Sem número definido | Até 3 datas, em 7 dias |
| **`txid`** | Novo | O mesmo | O mesmo |
| **E2E** | Novo | Novo | Novo |
| **Valor** | O da cobrança | O mesmo | O mesmo |

### Qual tipo usar depois de uma falha

| O que aconteceu | Cabe nova tentativa? | Tipo | Até quando |
|---|---|---|---|
| O agendamento foi recusado | Depende do código. Ver [seção 12](#12-erros-e-novas-tentativas) | `AGND` | 2 dias antes da data prevista |
| Faltou saldo ou limite na primeira janela | Sim, sem nova mensagem. O PSP do cliente tenta de novo | Nenhum | 21h do mesmo dia |
| O dia acabou sem a ordem ser enviada | Sim, se a autorização permitir | `NTAG` | 7 dias, sem alcançar o próximo ciclo |
| A ordem foi ao SPI e falhou | Sim | `RIFL` | 21h do mesmo dia |
| A ordem foi ao SPI, e o PSP do recebedor a recusou | Só se esse PSP quiser | `RIFL` | 21h do mesmo dia |
| O cliente cancelou o agendamento | Não. O agendamento é cancelado. O efeito na cobrança está em aberto, ver [gestão do agendamento](../04-gestao-agendamento/direto.md#15-interpretações-e-dúvidas-em-aberto) | Nenhum | |

## 2. Desenho

### Visão macro

O fluxo todo, com PSPs e liquidantes diferentes: quem participa, os vínculos entre eles e por onde o dinheiro passa. Os passos numerados são os do **pagamento**. O agendamento acontece antes, entre os mesmos PSPs, pela ICOM.

```mermaid
flowchart LR
    %% Visão macro do Pix Automático entre participantes diretos
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["BCB: SPI"]
    n4["Contas PI"]
    n5["Conta PI: SANTANDER"]
    n6["Conta PI: ITAU"]
    n7["PSP recebedor DIRETO"]
    n8["PSP pagador DIRETO"]
    n9["Itau"]
    n10["Conta do Breno no Itau − R$ 100"]
    n11["Conta PI do Itau, no BCB − R$ 100"]
    n12["Conta PI do Santander, no BCB + R$ 100"]
    n13["Conta da Claro no Santander + R$ 100"]
    n1 -.-> n2
    n0 --> n7
    n7 -->|"6"| n3
    n3 --> n8
    n4 --> n3
    n7 -.-> n5
    n6 -.-> n8
    n2 -.-> n9
    n10 --> n11
    n11 --> n12
    n12 --> n13
```

**Legenda do desenho**

- Pix Automático com participantes diretos PSPs diferentes e liquidantes diferentes: o pagamento passa pelo SPI
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- BCB (Banco Central do Brasil)
- Conta PI: outro participante (direto)
- Conta PI: outro participante (direto)
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- **Passos do pagamento**
  1. O Itau bloqueia o valor na conta do Breno e envia a ordem ao SPI (pacs.008).
  2. O SPI bloqueia o valor na Conta PI do Itau.
  3. O SPI envia a ordem ao Santander.
  4. O Santander valida a conta da Claro e envia o aceite ao SPI (pacs.002).
  5. O SPI transfere da Conta PI do Itau para a do Santander.
  6. O SPI confirma aos dois. O Santander credita a Claro e o Itau debita o Breno.
- **Observações**
  - Quem é o liquidante: cada PSP direto é o próprio liquidante, na própria Conta PI.
  - Falta saldo na Conta PI do Itau: o SPI rejeita a ordem (AM04), mesmo que o Breno tenha dinheiro.
  - Aviso ao BCB (trck.002): não precisa, porque o pagamento já passa pelo SPI.
- *Fontes: Manual de Fluxos do Pix 2.1, seção 3.1.1, Regulamento do Pix (Resolução BCB 1), art. 33, Regulamento do SPI (Resolução BCB 195), arts. 14 e 36. Conferido em 20/12/2026.*

Os cenários estão em [Cenários de participantes](#cenários-de-participantes).

### Caminho das mensagens

```mermaid
sequenceDiagram
    %% Caminho das mensagens entre participantes diretos
    participant P0 as Empresa recebedora (Claro)
    participant P1 as PSP recebedor DIRETO (Santander)
    participant P2 as BCB ICOM e SPI
    participant P3 as PSP pagador DIRETO (Itau)
    participant P4 as Cliente pagador (Breno)
    Note over P0: 1. Autorização
    P0->>P1: dados da recorrência
    P1->>P2: pain.009
    P2->>P3: pain.009
    P3->>P2: pain.012 (recebido)
    P2->>P1: pain.012 (recebido)
    P3->>P4: pedido pendente
    P4->>P3: autoriza
    P3->>P2: pain.012 (autorizado)
    P2->>P1: pain.012 (autorizado)
    P1->>P0: autorizado
    P1->>P2: pain.012 (resposta)
    P2->>P3: pain.012 (resposta)
    P3->>P4: concluída
    Note over P0: 2a. Empresa cancela
    P0->>P1: cancela
    P1->>P2: pain.011
    P2->>P3: pain.011
    P3->>P4: aviso
    P3->>P2: pain.012 (até 12 h)
    P2->>P1: pain.012 (até 12 h)
    P1->>P0: cancelada
    Note over P0: 2b. Cliente cancela
    P4->>P3: cancela
    P3->>P2: pain.011
    P2->>P1: pain.011
    P1->>P0: cancelada
    P1->>P2: pain.012 (até 12 h)
    P2->>P3: pain.012 (até 12 h)
    P3->>P4: confirmação
    Note over P0: 2c. Empresa atualiza
    P0->>P1: PATCH /rec/{idRec}
    P1->>P0: atualizada
    Note over P0: 2d. Cliente atualiza
    P4->>P3: altera
    P3->>P4: confirmação
    Note over P0: 3. Agendamento
    P0->>P1: cobrança (txid)
    P1->>P2: pain.013
    P2->>P3: pain.013
    P3->>P2: pain.014
    P2->>P1: pain.014
    P1->>P0: agendada ou recusada
    P3->>P4: aviso
    Note over P0: 4a. Empresa cancela
    P0->>P1: cancela
    P1->>P2: camt.055
    P2->>P3: camt.055
    P3->>P4: aviso
    P3->>P2: camt.029 (até 12 h)
    P2->>P1: camt.029 (até 12 h)
    P1->>P0: cancelada
    Note over P0: 4b. Cliente cancela
    P4->>P3: cancela
    P3->>P2: camt.055
    P2->>P1: camt.055
    P1->>P0: cancelada
    P1->>P2: camt.029 (até 12 h)
    P2->>P3: camt.029 (até 12 h)
    P3->>P4: confirmação
    Note over P0: 4c. Empresa atualiza
    P0->>P1: nova cobrança
    P1->>P2: pain.013 (nova)
    P2->>P3: pain.013 (nova)
    P3->>P2: pain.014
    P2->>P1: pain.014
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
```

O agendamento é a faixa **3**.

As faixas **2** e **4** mostram o que a empresa e o cliente podem cancelar e atualizar: `a` e `b` são cancelamentos, `c` e `d` são atualizações. Um agendamento nunca é alterado: a empresa cancela e cria outro.

### Cenários de participantes

O desenho anterior mostra as **mensagens**. Os quatro abaixo mostram **quem participa e por onde o dinheiro passa** depois, na efetivação. O cenário também decide se o agendamento usa mensagens ou é interno:

| Cenário | Existe? | Como fica o agendamento |
|---|---|---|
| [1. PSPs e liquidantes diferentes](#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Por `pain.013` e `pain.014`, pela ICOM |
| [2. PSPs diferentes, mesmo liquidante](#cenário-2-psps-diferentes-mesmo-liquidante) | Não | Não se aplica |
| [3. Mesmo PSP, mesmo liquidante](#cenário-3-mesmo-psp-mesmo-liquidante) | **Sim** | Interno, sem mensagens |
| [4. Mesmo PSP, liquidantes diferentes](#cenário-4-mesmo-psp-liquidantes-diferentes) | Não | Não se aplica |

Clique em cada cenário para abrir o desenho.

#### Cenário 1: PSPs e liquidantes diferentes

Cada PSP direto é o próprio liquidante. É o caso descrito na maior parte deste documento.

<details>
<summary>Ver o desenho</summary>

```mermaid
flowchart LR
    %% Dois PSPs diretos, cada um com a própria Conta PI
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["BCB: SPI"]
    n4["Contas PI"]
    n5["Conta PI: SANTANDER"]
    n6["Conta PI: ITAU"]
    n7["PSP recebedor DIRETO"]
    n8["PSP pagador DIRETO"]
    n9["Itau"]
    n10["Conta do Breno no Itau − R$ 100"]
    n11["Conta PI do Itau, no BCB − R$ 100"]
    n12["Conta PI do Santander, no BCB + R$ 100"]
    n13["Conta da Claro no Santander + R$ 100"]
    n1 -.-> n2
    n0 --> n7
    n7 -->|"6"| n3
    n3 --> n8
    n4 --> n3
    n7 -.-> n5
    n6 -.-> n8
    n2 -.-> n9
    n10 --> n11
    n11 --> n12
    n12 --> n13
```

**Legenda do desenho**

- Pix Automático com participantes diretos PSPs diferentes e liquidantes diferentes: o pagamento passa pelo SPI
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- BCB (Banco Central do Brasil)
- Conta PI: outro participante (direto)
- Conta PI: outro participante (direto)
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- **Passos do pagamento**
  1. O Itau bloqueia o valor na conta do Breno e envia a ordem ao SPI (pacs.008).
  2. O SPI bloqueia o valor na Conta PI do Itau.
  3. O SPI envia a ordem ao Santander.
  4. O Santander valida a conta da Claro e envia o aceite ao SPI (pacs.002).
  5. O SPI transfere da Conta PI do Itau para a do Santander.
  6. O SPI confirma aos dois. O Santander credita a Claro e o Itau debita o Breno.
- **Observações**
  - Quem é o liquidante: cada PSP direto é o próprio liquidante, na própria Conta PI.
  - Falta saldo na Conta PI do Itau: o SPI rejeita a ordem (AM04), mesmo que o Breno tenha dinheiro.
  - Aviso ao BCB (trck.002): não precisa, porque o pagamento já passa pelo SPI.
- *Fontes: Manual de Fluxos do Pix 2.1, seção 3.1.1, Regulamento do Pix (Resolução BCB 1), art. 33, Regulamento do SPI (Resolução BCB 195), arts. 14 e 36. Conferido em 20/12/2026.*

</details>

#### Cenário 2: PSPs diferentes, mesmo liquidante

**Não existe entre diretos.** Todo PSP direto liquida na própria Conta PI. Um liquidante em comum só é possível quando há participante indireto.

<details>
<summary>Ver por que não é possível</summary>

```mermaid
---
title: Cenário não existe
---
flowchart LR
    %% Cenário impossível: dois PSPs diretos com um só liquidante
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["PSP recebedor DIRETO"]
    n4["PSP pagador DIRETO"]
    n5["Itau"]
    n6["Um só liquidante para os dois PSPs"]
    n7["Conta PI: SANTANDER"]
    n8["Conta PI: ITAU"]
    n1 -.-> n2
    n0 --> n3
    n3 -.-> n6
    n6 -.-> n4
    n2 -.-> n5
    n3 -.-> n7
    n8 -.-> n4
```

**Legenda do desenho**

- Pix Automático com participantes diretos PSPs diferentes e mesmo liquidante
- ESTE CENÁRIO NÃO É POSSÍVEL
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- BCB (Banco Central do Brasil)
- cada PSP direto liquida na própria Conta PI
- **Por que não é possível**
  - O PSP direto é o próprio liquidante. Ele tem Conta PI e conexão direta com o SPI.
  - O serviço de liquidante só existe para o PSP indireto. É a definição do Regulamento do SPI.
  - Conclusão: dois PSPs diretos diferentes sempre têm liquidantes diferentes, cada um o seu.
- **O que é possível no lugar**
  - Os dois são diretos: o pagamento passa pelo SPI.
  - Os dois são indiretos, com o mesmo liquidante.
  - Um é direto e é o liquidante do outro, que é indireto: o liquidante ajusta os próprios livros, fora do SPI.
- *Fontes: Regulamento do SPI (Resolução BCB 195), arts. 2º, VII a IX, e 14, Regulamento do Pix (Resolução BCB 1), art. 33, Manual de Tempos do Pix 7.0, nota 10. Conferido em 20/12/2026.*

</details>

#### Cenário 3: mesmo PSP, mesmo liquidante

O PSP compara e agenda nos próprios sistemas. Veja [o que muda](#quando-os-dois-clientes-são-do-mesmo-psp).

<details>
<summary>Ver o desenho</summary>

```mermaid
flowchart LR
    %% Cliente e empresa com conta no mesmo PSP direto
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["Itau"]
    n4["Conta da CLARO + R$ 100"]
    n5["Conta do BRENO − R$ 100"]
    n6["BCB: ICOM"]
    n7["Conta do Breno no Itau − R$ 100"]
    n8["Conta da Claro no Itau + R$ 100"]
    n1 -.-> n2
    n5 -->|"2"| n4
    n2 -.-> n3
    n7 --> n8
```

**Legenda do desenho**

- Pix Automático com participante direto Mesmo PSP e mesmo liquidante: o pagamento não passa pelo SPI
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- PSP do pagador e do recebedor DIRETO
- Livros do próprio PSP
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- BCB (Banco Central do Brasil)
- BCB: SPI não é usado aqui
- Conta PI: ITAU saldo não muda
- trck.002 e camt.025
- O que muda em cada saldo, em um pagamento de R$ 100 (da direita para a esquerda)
- Conta PI do Itau, no BCB sem mudança
- **Passos do pagamento**
  1. O Itau confere o saldo do Breno e valida a conta da Claro.
  2. O Itau debita o Breno e credita a Claro, nos próprios livros.
  3. O Itau avisa a Claro e o Breno.
  4. Depois, o Itau informa a transação ao BCB (trck.002). O BCB responde se gravou (camt.025).
- **Observações**
  - Por que não usa o SPI: entre clientes do mesmo PSP, a liquidação é feita nos sistemas dele.
  - Quem é o liquidante: o próprio Itau. Não há outra instituição no caminho.
  - Se a ordem for enviada ao SPI: ele recusa com o código AG12.
  - Prazo do passo 4: até 30 dias. A meta é criar 99% dos avisos em até 300 segundos.
  - Pix Automático: autorização, agendamento e cancelamento também ficam dentro do PSP, sem mensagens pain e camt.
- *Fontes: Regulamento do Pix (Resolução BCB 1), art. 34, Manual de Fluxos do Pix 2.1, seções 3.3.1 e 5, Manual de Tempos do Pix 7.0, seções 1.4 e 4, IN BCB 32, art. 2º-A, planilha PACS002 5.13.2. Conferido em 20/12/2026.*

</details>

#### Cenário 4: mesmo PSP, liquidantes diferentes

**Não existe.** O PSP tem uma só Conta PI, e o pagamento entre clientes dele nem precisa de liquidante.

<details>
<summary>Ver por que não é possível</summary>

```mermaid
---
title: Cenário não existe
---
flowchart LR
    %% Cenário impossível: um PSP direto com dois liquidantes
    n0["Empresa"]
    n1["Claro"]
    n2["Cliente"]
    n3["Itau"]
    n4["Conta da CLARO + R$ 100"]
    n5["Conta do BRENO − R$ 100"]
    n6["Liquidante 1 para o lado do pagador"]
    n7["Liquidante 2 para o lado do recebedor"]
    n8["Conta PI: ITAU uma só por participante"]
    n1 -.-> n2
    n5 --> n4
    n2 -.-> n3
```

**Legenda do desenho**

- Pix Automático com participante direto Mesmo PSP e liquidantes diferentes
- ESTE CENÁRIO NÃO É POSSÍVEL
- Breno é uma pessoa física (CPF) que contratou um SERVIÇO da empresa (CNPJ) Claro. Breno precisa pagar mensalmente a Claro pelos serviços prestados e a Claro gostaria de cobrar essa dívida do Breno via Pix Automático
- PSP do pagador e do recebedor DIRETO
- Livros do próprio PSP
- Breno, além de contratar serviços da Claro, tem no Itau sua conta principal para pagamento de contas.
- BCB (Banco Central do Brasil)
- **Por que não é possível**
  - O Itau é direto, então é o próprio liquidante. Ele não contrata outro.
  - Só existe uma Conta PI por participante. Não há como liquidar cada lado em uma conta diferente.
  - O pagamento nem precisa de liquidante: entre clientes do mesmo PSP, tudo ocorre nos livros dele.
- **O que é possível no lugar**
  - Mesmo PSP: o pagamento ocorre nos livros dele.
  - Para ter dois liquidantes, pagador e recebedor precisam estar em PSPs diferentes.
- *Fontes: Regulamento do SPI (Resolução BCB 195), arts. 2º, 14 e 20, parágrafo único, Regulamento do Pix (Resolução BCB 1), art. 34. Conferido em 20/12/2026.*

</details>

## 3. Diagrama de sequência

Ponto de partida: o diagrama "2. Agendar cada cobrança" de [entidades e fluxos](../01-entidades-e-fluxos.md#2-agendar-cada-cobrança), aqui detalhado com as mensagens e as exceções.

### `AGND` e `NTAG`

```mermaid
sequenceDiagram
    autonumber
    participant E as Empresa
    participant R as PSP recebedor
    participant I as BCB (ICOM)
    participant P as PSP pagador
    participant C as Cliente
    E->>R: Cobrança (AGND) ou pedido de nova data (NTAG)
    R->>R: Compara com a recorrência
    alt Não confere
        R-->>E: Recusa, sem enviar ao outro PSP
    else Confere
        R->>I: pain.013
        I->>P: pain.013
        P->>P: Compara com a autorização
        alt Aceita, em até 2 horas
            P->>P: Agenda
            P->>I: pain.014 (ACSP)
            I->>R: pain.014 (ACSP)
            R-->>E: Agendada
            P-->>C: Aviso de agendamento, se não estiver desligado
        else Recusa
            P->>I: pain.014 (RJCT e código)
            I->>R: pain.014 (RJCT e código)
            R-->>E: Recusada, com o motivo
            P-->>C: Aviso, se o motivo for o valor
        end
    end
```

### `RIFL`

```mermaid
sequenceDiagram
    autonumber
    participant R as PSP recebedor
    participant I as BCB (ICOM)
    participant P as PSP pagador
    Note over P: A ordem foi ao SPI e falhou
    P->>I: camt.055 (FAIL)
    I->>R: camt.055 (FAIL)
    R->>I: camt.029 (ACCR)
    I->>P: camt.029 (ACCR)
    R->>R: Confere a cobrança de novo
    R->>I: pain.013 (RIFL, mesmo txid e novo E2E)
    I->>P: pain.013 (RIFL)
    P->>P: Compara e agenda para o mesmo dia
    P->>I: pain.014
    I->>R: pain.014
    Note over P: O cliente não é avisado do reenvio
```

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Enviar `AGND` | De **10 a 2 dias** corridos antes da data prevista | PSP do recebedor | `FCD1` se cedo demais. `FCD2` se tarde demais | IN 513, art. 5º, § 1º |
| Enviar `AGND` com atraso, por problema da empresa | Até 2 dias antes da nova data, sem alcançar o próximo ciclo e **sem encargos** | PSP do recebedor | `FCD2` ou `DTED` | IN 513, art. 5º, § 2º |
| Agendar | **2 horas** após receber a `pain.013` | PSP do pagador | A norma não diz. Ver [seção 15](#15-interpretações-e-dúvidas-em-aberto) | IN 513, art. 6º |
| Reenviar após recusa | Até 2 dias antes da data prevista | PSP do recebedor, a pedido da empresa | `FCD2` | IN 513, art. 6º, § 2º |
| Avisar falha após o envio da ordem | Imediatamente | PSP do pagador | | IN 513, art. 7º, § 11 |
| Enviar `RIFL` | Até as **21h** do dia previsto | PSP do recebedor | O PSP do pagador não aceita mais | IN 513, art. 7º, § 14 |
| Enviar `NTAG` | Até **23h59 da véspera** da nova data | PSP do recebedor | Sem código próprio. Ver [seção 15](#15-interpretações-e-dúvidas-em-aberto) | IN 513, art. 7º, § 9º |
| Período das `NTAG` | **7 dias** corridos após a data prevista original | Empresa e PSP do recebedor | `DTNT` | IN 513, art. 7º, § 6º |

Cancelar um agendamento tem prazos próprios: 23h59 da véspera para o cliente e 22h para a empresa. Veja [prazos](../00-referencias/prazos.md).

**`FCD1` e `FCD2` têm efeitos diferentes.** `FCD1` recusa só a tentativa: basta esperar e enviar de novo. `FCD2` recusa a **cobrança inteira**: é preciso criar outra.

### Como calcular as datas

São três datas diferentes:

| Data | O que é | Onde vai |
|---|---|---|
| Início da recorrência | Data estimada do primeiro pagamento. Abre o primeiro ciclo | `dataInicialRecorrencia`, na autorização |
| Vencimento | Data de vencimento da cobrança. Pode ser qualquer dia do ciclo | `dataDeVencimento`, na `pain.013` |
| Data prevista | Dia em que o dinheiro deve sair | Dentro do `idFimAFim` |

O passo a passo:

1. **Ciclo:** conte a partir do início da recorrência, pela periodicidade. Cada ciclo aceita uma cobrança.
2. **Vencimento:** escolha a data dentro do ciclo, como diz o contrato.
3. **Data prevista:** é o vencimento. Se não for dia útil, a empresa escolhe entre manter ou passar para o próximo dia útil (`ajusteDiaUtil`, que vem ligado). Antecipar não é possível.
4. **Feriados:** valem também os **locais do pagador**, pelo `codMunIBGE` recebido na `pain.012`.
5. **Envio:** conte de 10 a 2 dias corridos antes da data prevista.

**Exemplo 1: primeiro pagamento.** Mensal, com início em 15/01/2027, uma sexta-feira.

| | Data |
|---|---|
| Primeiro ciclo | 15/01 a 14/02/2027 |
| Vencimento e data prevista | 15/01/2027 |
| Envio da `pain.013` | 05/01 a 13/01/2027 |

A autorização precisa estar confirmada **antes** do envio.

**Exemplo 2: vencimento em dia não útil.** A mesma recorrência, em maio.

| | Data |
|---|---|
| Ciclo | 15/05 a 14/06/2027 |
| Vencimento | 15/05/2027, sábado |
| Data prevista, com ajuste | **17/05/2027**, segunda-feira |
| Envio da `pain.013` | 07/05 a 15/05/2027 |
| `NTAG`, se permitida | Datas de 18/05 a 24/05/2027 |

Sem o ajuste, a data prevista seria o próprio sábado. Nesse caso, a empresa responde por ter base legal para cobrar em dia não útil.

**Exemplo 3: data que não existe no mês.** Mensal, com início em 30/12/2026. O ciclo começa no dia existente **anterior**.

| Ciclo | Período |
|---|---|
| 1 | 30/12/2026 a 29/01/2027 |
| 2 | 30/01 a 27/02/2027 |
| 3 | **28/02** a 29/03/2027 |
| 4 | 30/03 a 29/04/2027 |

O vencimento "dia 30 de fevereiro" não existe, e o **contrato** deve dizer qual data vale. Se for 28/02/2027, que é domingo, a data prevista com ajuste é 01/03/2027, e o envio vai de 19/02 a 27/02. Em ano bissexto, o ciclo 3 começa em 29/02.

**Exemplo 4: `NTAG` limitada pelo ciclo.** Semanal, com início em 04/01/2027 e vencimento em 08/01/2027. O ciclo termina em 10/01, então a última `NTAG` é para **10/01**, e não 15/01.

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Agendamento feito | PSP do pagador | Logo após agendar | Que é Pix Automático, empresa, valor e data | **Sim** | Experiência 7.3, item 44 |
| Não agendado, porque o valor difere do fixo ou passa do máximo | PSP do pagador | Após a recusa | Que o débito não foi agendado | Não | Experiência 7.3, item 53 |
| Não agendado, por outro motivo | Ninguém é obrigado | | | | Sem regra nos Requisitos |
| `RIFL` agendada | Ninguém | | | | Manual de Fluxos, 5.2.2 |

A empresa é avisada do resultado pelo PSP dela, pela API Pix ou por arquivo. Os avisos de falta de saldo, limite e pagamento são da efetivação. A lista completa está em [comunicações ao cliente](../00-referencias/comunicacoes-ao-cliente.md).

## 6. Comunicações com o SPI ou fluxo interno

As mensagens passam pela ICOM, que só retransmite. O SPI não participa, porque não há pagamento.

### `AGND` e `NTAG`

| Ordem | Mensagem ou chamada | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | Criar a cobrança (`AGND`), ou `POST /cobr/{txid}/retentativa/{data}` (`NTAG`) | Empresa | PSP do recebedor | API Pix ou arquivo | Cobrança criada ou recusada |
| 2 | `pain.013` | PSP do recebedor | PSP do pagador | Secundário | `pain.014`, após o agendamento |
| 3 | `pain.014` | PSP do pagador | PSP do recebedor | Secundário | Não há |
| 4 | Situação da cobrança | PSP do recebedor | Empresa | API Pix ou arquivo | Não há |

### `RIFL`

| Ordem | Mensagem ou chamada | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | `camt.055`, com `FAIL` | PSP do pagador | PSP do recebedor | Primário | `camt.029` |
| 2 | `camt.029` | PSP do recebedor | PSP do pagador | Primário | Não há |
| 3 | `pain.013`, com `RIFL` | PSP do recebedor | PSP do pagador | Secundário | `pain.014` |
| 4 | `pain.014` | PSP do pagador | PSP do recebedor | Secundário | Não há |

### Quando os dois clientes são do mesmo PSP

- Não há `pain.013`, `pain.014`, `camt.055` nem `camt.029`. O PSP compara e agenda nos próprios sistemas.
- Os prazos e os avisos ao cliente e à empresa continuam os mesmos.
- Na falha depois da tentativa de pagamento, o PSP só reagenda, sem trocar mensagens.

## 7. Validações

### O PSP do recebedor, antes de enviar

| Validação | Quem faz | Código se falhar |
|---|---|---|
| A autorização está confirmada (`CFDB`) | PSP do recebedor | Não envia |
| A cobrança segue a autorização: valor, ciclo e recebedor | PSP do recebedor | Não envia |
| A empresa não está na situação do art. 89, § 2º, do Regulamento do Pix | PSP do recebedor | Não envia |
| Os dados da empresa são os do CNPJ na Receita Federal | PSP do recebedor | Não envia |
| Em `NTAG`, a autorização permite, e há data e quantidade disponíveis | PSP do recebedor | Não envia |

### O PSP do pagador, ao receber

| Validação | Quem faz | Código se falhar | `AGND` | `RIFL` | `NTAG` |
|---|---|---|---|---|---|
| A recorrência existe | PSP do pagador | `MIDI` | Sim | Sim | Sim |
| A autorização está vigente | PSP do pagador | `MSUC` | Sim | **Não** | Sim |
| O valor é igual ao fixo | PSP do pagador | `AM09` | Sim | Sim | Sim |
| O valor não passa do máximo do cliente | PSP do pagador | `AM02` | Sim | **Não** | Sim |
| A empresa é a da autorização | PSP do pagador | `CRNC` | Sim | Sim | Sim |
| O pagador é o da autorização | PSP do pagador | `DENC` | Sim | Sim | Sim |
| O devedor é o da autorização | PSP do pagador | `UDEI` | Sim | Sim | Sim |
| O vencimento cabe na periodicidade | PSP do pagador | `DTED` | Sim | Sim | Sim |
| A antecedência é de 2 a 10 dias | PSP do pagador | `FCD1` ou `FCD2` | Sim | Não | Não |
| A conta não está encerrada nem bloqueada | PSP do pagador | `AC05` ou `AC06` | Sim | Sim | Sim |
| Existe cobrança anterior com o mesmo `txid` | PSP do pagador | `NITX` | Não | Sim | Sim |
| A autorização permite nova tentativa | PSP do pagador | `IRNT` | Não | Não | Sim |
| Está dentro dos 7 dias | PSP do pagador | `DTNT` | Não | Não | Sim |
| Não passou de 3 tentativas | PSP do pagador | `QUNT` | Não | Não | Sim |
| A cobrança ainda não foi paga | PSP do pagador | `NIPA` | Não | Sim | Sim |
| Não há outra ordem agendada para ela | PSP do pagador | `NIEC` | Não | Sim | Sim |

**Saldo e limite diário não são verificados no agendamento.** Só na efetivação. A falta deles não impede agendar.

As dispensas da `RIFL` vêm da IN 513, art. 7º, § 13. A divisão das outras colunas é leitura nossa. Ver [seção 15](#15-interpretações-e-dúvidas-em-aberto).

**Regras verificáveis desta seção:** `PXA-AGD-01`, `PXA-AGD-02`, `PXA-AGD-03`, `PXA-AGD-04`, `PXA-AGD-05`, `PXA-AGD-06`, `PXA-AGD-07`, `PXA-AGD-08`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

### `pain.013`

Campos que mais geram dúvida. O exemplo é a cobrança do exemplo 2: vencimento em 15/05/2027 e data prevista em 17/05/2027.

| Campo | Obrigatório? | Regra | Exemplo | Armadilha |
|---|---|---|---|---|
| `finalidadeDoAgendamento` | Sim | `AGND`, `RIFL` ou `NTAG` | `AGND` | Não repetir na `pacs.008`, que usa `IPAY` |
| `idConciliacaoRecebedor` | Sim | `txid`, com 26 a 35 letras e números | `CONTRATO87435ciclo202705x1` | Criar um novo em `RIFL` ou `NTAG`. Deve ser o mesmo |
| `idFimAFim` | Sim | Data prevista e **15:00 UTC** | `E22222222202705171500abcde123456` | Usar a hora do envio, ou a data do vencimento quando houve ajuste |
| `dataDeVencimento` | Sim | Vencimento da cobrança, em Brasília | `2027-05-15` | Trocar pela data ajustada ou pela data da `NTAG`. Ela não muda |
| `dataHoraRecebimentoPeloParticipanteDoUsuarioRecebedor` | Só em `AGND` | Quando o PSP recebeu a cobrança da empresa, em UTC | `2027-05-07T13:00:00.000Z` | Preencher em `RIFL` ou `NTAG` |
| `idRecorrencia` | Sim | O da autorização | `RR2222222220270110abcde123456` | Enviar com a autorização ainda pendente |
| `valor` | Sim | Em `BRL`, com 2 casas decimais | `100.00` | Mudar em `RIFL` ou `NTAG`, por exemplo, com juros |
| `cpfCnpjUsuarioRecebedor` | Sim | CNPJ, com 14 letras ou números | `12345678000195` | Aceitar só números |
| `cpfCnpjUsuarioPagador` | Sim | O da autorização | `12345678909` | Usar o do devedor, se forem pessoas diferentes |
| `nomeDevedor`, `cpfCnpjDevedor` | Só se diferente do pagador | Iguais aos da autorização | | Repetir os dados do pagador |
| `formaDeIniciacao` | Sim | `AUTO` | `AUTO` | |
| `tipoPrioridadePagamento` | Sim | `PAGAGD` | `PAGAGD` | Usar o valor do Pix na hora, `PAGPRI` |
| `informacoesEntreUsuarios` | Se a empresa informar | Até 140 caracteres | `Fatura de maio` | O cliente lê esse texto. Não use HTML nem links |

### O que muda em cada tipo

| Campo | `AGND` | `RIFL` | `NTAG` para 19/05/2027 |
|---|---|---|---|
| `idConciliacaoRecebedor` | Novo | O mesmo | O mesmo |
| `idFimAFim` | `E22222222202705171500abcde123456` | `E22222222202705171500fghij123456` | `E22222222202705191500klmno123456` |
| `dataDeVencimento` | `2027-05-15` | `2027-05-15` | `2027-05-15` |
| `dataHoraRecebimentoPeloParticipanteDoUsuarioRecebedor` | Preencher | Não preencher | Não preencher |

### `pain.014`

| Campo | Obrigatório? | Regra | Exemplo | Armadilha |
|---|---|---|---|---|
| `idMensagemOriginal` | Sim | 32 zeros | `00000000000000000000000000000000` | Colocar o ID da `pain.013` |
| `idFimAFimOriginal` | Sim | E2E da `pain.013` | `E22222222202705171500abcde123456` | Ligar a resposta ao pedido pelo `txid`, que se repete |
| `situacaoDoAgendamento` | Sim | `ACSP` ou `RJCT` | `ACSP` | |
| `codigoDeErro` | Só com `RJCT` | Um dos 20 códigos da [seção 12](#12-erros-e-novas-tentativas) | `AM02` | Usar `GRER` quando há código próprio. Ele recusa a cobrança inteira |

Todos os campos estão em [mensagens e campos](../00-referencias/mensagens-e-campos.md), e os formatos, em [identificadores](../00-referencias/identificadores.md).

## 9. Tipos de conta

| Lado | Contas aceitas | O que vai na `pain.013` |
|---|---|---|
| Pagador | Corrente, poupança e pagamento. Salário não | **Só CPF ou CNPJ e PSP.** O PSP do pagador usa a conta guardada na autorização |
| Recebedor | Corrente, poupança e pagamento, de empresa (CNPJ) | Número, tipo e agência, se houver |

Veja [tipos de conta](../00-referencias/tipos-de-conta.md).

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
| Valor máximo definido pelo cliente | O que ele escolher. Começa desligado | **Sim** | `AM02` |
| Limite diário do Pix Automático | Definido pelo PSP do pagador | **Não.** Só na efetivação | Agenda normalmente |
| Cobranças por ciclo | 1, sem contar `RIFL` e `NTAG` | Sim | Recusa. Ver [seção 15](#15-interpretações-e-dúvidas-em-aberto) |
| `NTAG` | 3 datas, em 7 dias | Sim | `QUNT` ou `DTNT` |
| Cobranças em uma `pain.013` | 500 | Sim | Mensagem inválida |

Mudar o valor máximo vale só para os próximos agendamentos. Veja [limites](../00-referencias/limites.md).

## 12. Erros e novas tentativas

"Mesma cobrança" mantém o `txid` e usa novo E2E. "Nova cobrança" tem novo `txid` e novo E2E. Nos dois casos, ainda precisam faltar pelo menos **2 dias** para a data prevista, salvo em `RIFL` e `NTAG`.

### Recusam só a tentativa

| Código | Significado | Recusa a cobrança ou só a tentativa? | Tentar no mesmo dia? | Como |
|---|---|---|---|---|
| `AB10` | Erro no PSP do pagador | Tentativa | Sim | Mesma cobrança, com espera entre as tentativas |
| `AC06` | Conta do pagador bloqueada | Tentativa | Só se for desbloqueada | Mesma cobrança. A empresa fala com o cliente |
| `AM02` | Acima do valor máximo do cliente | Tentativa | Sim, depois que o cliente aumentar o valor | Mesma cobrança |
| `DTNT` | `NTAG` fora dos 7 dias | Tentativa | Não | Cobrar por outro meio |
| `FCD1` | Mais de 10 dias antes | Tentativa | Não | Mesma cobrança, quando faltarem 10 dias |
| `IRNT` | A autorização não permite `NTAG` | Tentativa | Não | Cobrar por outro meio |
| `NIEC` | Já há ordem agendada para a cobrança | Tentativa | Não | Esperar o resultado da ordem agendada |
| `NIPA` | A cobrança já foi paga | Tentativa | Não | Conferir a situação. Não cobrar de novo |
| `QUNT` | Mais de 3 `NTAG` | Tentativa | Não | Cobrar por outro meio |

### Recusam a cobrança inteira

| Código | Significado | Recusa a cobrança ou só a tentativa? | Tentar no mesmo dia? | Como |
|---|---|---|---|---|
| `AC05` | Conta do pagador encerrada | Cobrança | Não | O cliente precisa autorizar em outra conta |
| `AM09` | Valor diferente do fixo | Cobrança | Sim | Corrigir o valor e criar nova cobrança |
| `CRNC` | CNPJ da empresa não confere | Cobrança | Sim | Corrigir e criar nova cobrança |
| `DENC` | CPF ou CNPJ do pagador não confere | Cobrança | Sim | Corrigir e criar nova cobrança |
| `DTED` | Vencimento fora da periodicidade | Cobrança | Sim | Corrigir a data e criar nova cobrança |
| `FCD2` | Menos de 2 dias antes | Cobrança | Sim, com outra data | Nova cobrança, com vencimento posterior no mesmo ciclo e sem encargos |
| `GRER` | Erro genérico | Cobrança | Só depois de saber a causa | Falar com o PSP do pagador e criar nova cobrança |
| `MIDI` | `idRecorrencia` errado ou inexistente | Cobrança | Sim | Corrigir e criar nova cobrança |
| `MSUC` | Autorização não confirmada | Cobrança | Só depois de confirmada | Nova cobrança, após o `CFDB` |
| `NITX` | `txid` sem cobrança anterior | Cobrança | Depende | Conferir o `txid` enviado na `RIFL` ou na `NTAG` |
| `UDEI` | CPF ou CNPJ do devedor incorreto | Cobrança | Sim | Corrigir e criar nova cobrança |

### Quantas vezes dá para tentar

| Tipo | Limite | Fonte |
|---|---|---|
| `AGND`, após recusa | A norma **não define um número**. O limite é o prazo: 2 dias antes | IN 513, art. 6º, § 2º |
| `RIFL` | A norma **não define um número**. O limite é o horário: 21h | IN 513, art. 7º, § 14 |
| `NTAG` | 3 datas, em 7 dias | IN 513, art. 7º, §§ 6º e 7º |

**Recomendação nossa:** defina um máximo interno para `AGND` e `RIFL`, com espera crescente. Reenviar sem corrigir a causa só repete a recusa.

## 13. Situação final

Situação da cobrança e da tentativa na API Pix:

| Resultado | Cobrança (`cobr`) | Tentativa | O que cada parte faz |
|---|---|---|---|
| Enviada, sem resposta | `ATIVA` | `SOLICITADA` | O PSP do recebedor espera a `pain.014` |
| **Sucesso** | `ATIVA` | `AGENDADA` | Segue para a efetivação no dia previsto |
| **Falha só da tentativa** | `ATIVA` | `REJEITADA` | A empresa pode pedir nova tentativa |
| **Falha da cobrança** | `REJEITADA` | `REJEITADA` | A empresa corrige e cria nova cobrança, com novo `txid` |
| **Cancelamento** | `CANCELADA` | Cancelada | O agendamento deixa de existir |
| Tentativas esgotadas | `EXPIRADA` | `EXPIRADA` | A empresa cobra por outro meio |

A cobrança só passa a `CONCLUIDA` depois do pagamento.

Uma cobrança enviada não pode ser alterada. Para corrigir, a empresa cancela e cria outra, até a véspera da primeira data prevista.

## 14. Experiência nos canais

### Canais do cliente

Exigências do BCB para o app de pessoas físicas:

- O agendamento aparece em **Pagamentos agendados**, no menu do Pix Automático, e nos lançamentos futuros.
- O cliente vê o nome e o CNPJ da empresa, os dados do devedor, o objeto, o número do contrato, a data prevista, o valor e a descrição.
- O cliente pode **cancelar** o agendamento até 23h59 da véspera.
- O aviso de agendamento vem ligado e pode ser desligado.
- O cliente pode definir, mudar ou desligar o **valor máximo** quando quiser.

Na recusa por valor, o PSP **pode** sugerir aumentar o valor máximo ou falar com a empresa.

### Canais internos

**A definir pelo PSP.** Não achamos regra do BCB para as telas de atendimento e operação. Nossa sugestão do que mostrar:

- `txid`, E2E, tipo (`AGND`, `RIFL` ou `NTAG`), vencimento e data prevista;
- situação da cobrança e de cada tentativa, com o código de recusa e a explicação;
- horários de envio e de resposta, para achar respostas com mais de 2 horas;
- quantas `NTAG` já foram usadas e até que dia ainda cabem.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Interpretação | 7 dias da `NTAG`: a IN 513 conta da data prevista, e o Catálogo, do vencimento | Vale a IN 513. Para evitar `DTNT`, prefira datas que cumpram as duas contagens. No exemplo 2, até 22/05/2027 |
| Interpretação | Código para uma segunda cobrança no mesmo ciclo | `DTED`, por ser regra do produto ligada ao vencimento |
| Interpretação | Quais validações valem para `NTAG` | Todas as do agendamento, menos a antecedência. A dispensa de valor máximo e vigência é só da `RIFL` |
| Interpretação | Novo E2E ao reenviar `AGND` na mesma cobrança | Sempre novo, porque o E2E é a chave que evita duplicidade |
| Dúvida | `pain.014` que não chega em 2 horas | O Manual de Tempos não trata disso. Sugestão: alertar, falar com o outro PSP e **não** reenviar com outro E2E sem saber se a primeira foi agendada |
| Dúvida | Código para `RIFL` após as 21h, ou `NTAG` enviada depois de 23h59 da véspera | Não há código próprio. Sugestão: o PSP do recebedor barra antes de enviar |
| Dúvida | `NTAG` recusada conta entre as 3? | As fontes não dizem. Contar, por segurança |
| Dúvida | `NTAG` depois de a ordem ir ao SPI e falhar | A IN 513 e o Manual de Padrões só citam ordem **não enviada**. Usar `RIFL` e não contar com a `NTAG` |
| Dúvida | O cliente pode cancelar uma `NTAG`? | O Manual de Padrões diz que não. A IN 513 não traz essa exceção. Confirmar com o BCB |
| A confirmar | `AC06` não derruba os agendamentos que já existem | Vem do material do BCB de 2025, e não de norma |
| A confirmar | A antecedência é medida por `dataHoraCriacaoParaEmissao` | Vem do material do BCB de 2025, e não de norma |

Todas as divergências estão em [divergências e lacunas](../00-referencias/divergencias-e-lacunas.md).

## 16. Fontes

- **IN BCB 513/2024**, arts. 5º a 8º, com as redações das IN 614, 634 e 743: prazos, validações, `RIFL` e `NTAG`.
- **IN BCB 512/2024**, arts. 9º a 12: limite diário.
- **Regulamento do Pix** (Resolução BCB 1/2020), arts. 11-Q a 11-T e 89, § 2º.
- **Manual de Fluxos do Pix 2.1**, seções 5.2.1 e 5.2.2: passos e mensagens.
- **Manual de Padrões para Iniciação do Pix 2.11.0**, Anexo IV, seções 2.3.9, 3.3, 4.1 e 4.3: datas, situações e efeito dos códigos.
- **Manual de Tempos do Pix 7.0**, seção 3.
- **Requisitos Mínimos para a Experiência do Usuário 7.3**, capítulo do Pix Automático, itens 29, 32 a 34, 44, 53 e 58.
- **Catálogo do SPI 5.13.2**: `pain.013`, `pain.014`, `camt.055` e `camt.029`.
- **API Pagamentos Automáticos 2.2.1**, do Open Finance Brasil, para a comparação da seção 10. Os detalhes estão em [open-finance.md](open-finance.md#16-fontes).

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. A data da última conferência está no topo, em `normas_conferidas_em`.

O passo a passo para um novo book, uma nova norma ou manual e mudanças nos desenhos está em [como atualizar a documentação](../00-referencias/como-atualizar.md). Abaixo fica só o que é próprio deste documento.

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| 01/07/2027 | Res. BCB 587, art. 3º, f, do Regulamento: a conta-salário passa a poder **pagar** só Pix Automático. Hoje é recusada com `SA01` | Seções 8 e 10 (linha do pagador) |
| 01/02/2027 | Manual de Fluxos 2.2 | Seções 3 e 6. Pelo histórico, nada muda no agendamento do Pix Automático |
| 01/02/2027 | Split tributário | Seção 8: campo `tributo` da `pain.013` |
| 01/03/2027 | Requisitos de Experiência 7.4 | Seções 5 e 14: "Objeto do pagamento" em destaque |
| 25/03/2027 | Publicação prevista do book 5.14 | Comparar com o atual, **sem mudar as regras ainda** |
| 27/06/2027 | Book 5.14 em produção no SPI | Seções 6, 7, 8 e 12 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| Book do SPI: `pain.013`, `pain.014`, `camt.055` e `camt.029` | 5.13.2 | 6, 7, 8 e 12 | [mensagens e campos](../00-referencias/mensagens-e-campos.md), [códigos](../00-referencias/codigos-de-erro.md), [identificadores](../00-referencias/identificadores.md) e [contas](../00-referencias/tipos-de-conta.md) |
| IN BCB 513 | Redação da IN 743 | 1, 4, 7, 11, 12 e 15 | [prazos](../00-referencias/prazos.md) e [limites](../00-referencias/limites.md) |
| IN BCB 512 | Conferida em 20/12/2026 | 11 | [limites](../00-referencias/limites.md) |
| Regulamento do Pix | Conferido em 20/12/2026 | 7 e 9 | [variantes](../00-referencias/variantes.md) e [contas](../00-referencias/tipos-de-conta.md) |
| Manual de Fluxos | 2.1 | 2, 3, 5 e 6 | [variantes](../00-referencias/variantes.md) |
| Manual de Padrões, Anexo IV | 2.11.0 | 4, 12, 13 e 15 | [identificadores](../00-referencias/identificadores.md) |
| Manual de Tempos | 7.0 | 4 e 15 | [prazos](../00-referencias/prazos.md) |
| Requisitos de Experiência | 7.3 | 5 e 14 | [comunicações](../00-referencias/comunicacoes-ao-cliente.md) |
| API do Open Finance | 2.2.1 | 10 | [variantes](../00-referencias/variantes.md) |
