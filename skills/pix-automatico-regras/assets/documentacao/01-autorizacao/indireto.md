---
fluxo: autorizacao
variante: indireto
subfluxos: [jornada-1, jornada-2, jornada-3, jornada-4]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Autorização: indireto

## 1. Fluxo e variante

As quatro jornadas são as mesmas do direto. Nesta variante, pelo menos um dos PSPs é **indireto**, e as mensagens passam pelo **liquidante** dele. Nada muda para o cliente nem para a empresa: a autorização é confirmada do mesmo jeito.

As jornadas estão em [direto, jornada 1](direto-jornada-01.md), [direto, jornada 2](direto-jornada-02.md), [direto, jornada 3](direto-jornada-03.md) e [direto, jornada 4](direto-jornada-04.md). Veja [variantes e cenários](../00-referencias/variantes.md).

## 2. Desenho

### Visão macro

O fluxo todo, com PSPs indiretos e liquidantes diferentes. As mensagens passam pelos liquidantes antes de chegar à ICOM.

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

A autorização é a faixa **1**. As setas "pedido" e "repasse", entre o PSP indireto e o liquidante, não são mensagens do SPI. O contrato entre os dois define o formato.

### Cenários de participantes

| Cenário | Existe? | Como fica a autorização |
|---|---|---|
| [1. PSPs e liquidantes diferentes](../03-agendamento/indireto.md#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Pelos liquidantes, pela ICOM |
| [2. PSPs diferentes, mesmo liquidante](../03-agendamento/indireto.md#cenário-2-psps-diferentes-mesmo-liquidante) | **Sim** | Pelo liquidante. O caminho não está claro nas fontes |
| [3. Mesmo PSP, mesmo liquidante](../03-agendamento/indireto.md#cenário-3-mesmo-psp-mesmo-liquidante) | **Sim** | Interna, sem mensagens |
| [4. Mesmo PSP, liquidantes diferentes](../03-agendamento/indireto.md#cenário-4-mesmo-psp-liquidantes-diferentes) | Não | Não se aplica |

#### Cenário 1: PSPs e liquidantes diferentes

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

## 3. Diagrama de sequência

```mermaid
sequenceDiagram
    autonumber
    participant U as Empresa
    participant R as PSP recebedor (indireto)
    participant LR as Liquidante do recebedor
    participant I as BCB (ICOM)
    participant LP as Liquidante do pagador
    participant P as PSP pagador (indireto)
    participant C as Cliente
    U->>R: Dados da recorrência
    R->>LR: Pedido, pelo contrato
    LR->>I: pain.009
    I->>LP: pain.009
    LP->>P: Repasse, pelo contrato
    P->>C: Pede a autorização
    C->>P: Confirma
    P->>LP: Resposta, pelo contrato
    LP->>I: pain.012 (confirmação)
    I->>LR: pain.012 (confirmação)
    LR->>R: Repasse, pelo contrato
    R->>U: Recorrência confirmada
```

## 4. Regras de tempo

Iguais às do [direto](direto-jornada-01.md#4-regras-de-tempo). Os repasses entre o PSP indireto e o liquidante entram no mesmo prazo de 1 hora. O contrato entre os dois deve prever o tempo de cada repasse.

## 5. Comunicações ao cliente

Iguais às do [direto](direto-jornada-01.md#5-comunicações-ao-cliente). Quem avisa o cliente é o PSP indireto, e não o liquidante.

## 6. Comunicações com o SPI ou fluxo interno

As mensagens do SPI são as mesmas do direto, passando pelos dois liquidantes. O formato entre o PSP indireto e o liquidante é definido em contrato, e o BCB não publica um padrão. Veja [seção 15](#15-interpretações-e-dúvidas-em-aberto).

Quando os dois PSPs têm o mesmo liquidante, a autorização não passa pela ICOM. Veja o [cenário 2](../03-agendamento/indireto.md#cenário-2-psps-diferentes-mesmo-liquidante).

## 7. Validações

Iguais às do [direto](direto-jornada-01.md#7-validações). O liquidante também confere os campos da mensagem antes de repassar.

**Regras verificáveis desta seção:** `PXA-AUT-01`, `PXA-AUT-02`, `PXA-AUT-03`, `PXA-AUT-04`, `PXA-AUT-05`, `PXA-VAR-02`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

Os campos de participante levam o ISPB do PSP **indireto**. O `participanteEmissor` da `pain.012` leva o ISPB do **direto** que envia. Veja [mensagens e campos](../00-referencias/mensagens-e-campos.md).

## 9. Tipos de conta

Igual ao [direto](direto-jornada-01.md#9-tipos-de-conta).

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|
| Quem envia a mensagem | PSP direto | Liquidante, em nome do indireto | O PSI, pela API | Não há |
| Participantes no caminho | 2 PSPs | 2 PSPs e 2 liquidantes | PSI e PSP pagador | Não há |
| Formato entre o indireto e o liquidante | Não se aplica | Definido em contrato | Não se aplica | Não se aplica |

## 11. Limites

Iguais aos do [direto](direto-jornada-01.md#11-limites).

## 12. Erros e novas tentativas

Iguais aos do [direto](direto-jornada-01.md#12-erros-e-novas-tentativas). Uma falha no repasse entre o indireto e o liquidante não tem regra nas normas. Veja [seção 15](#15-interpretações-e-dúvidas-em-aberto).

## 13. Situação final

Igual ao [direto](direto-jornada-01.md#13-situação-final).

## 14. Experiência nos canais

Iguais aos do [direto](direto-jornada-01.md#14-experiência-nos-canais).

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Dúvida | Autorização entre dois indiretos com o mesmo liquidante: passa pela ICOM ou fica só no liquidante | As fontes não dizem. Confirmar com o BCB |
| Dúvida | Falha no repasse entre o indireto e o liquidante | As normas não tratam. Recomendação: o liquidante avisa o indireto, que cancela e reenvia |
| Interpretação | Prazo de 1 hora com os repasses | O prazo é do BCB, e vale para o caminho todo. O contrato precisa caber nele |

## 16. Fontes

- **Manual de Fluxos do Pix 2.1**, seção 3.2 e 5.1.
- **Regulamento do SPI** (Resolução BCB 195/2022), art. 7º, § 2º.
- **Manual de Tempos do Pix 7.0**, seção 3.
- **Catálogo do SPI 5.13.2**: `pain.009`, `pain.012`.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. O passo a passo comum está em [como atualizar a documentação](../00-referencias/como-atualizar.md).

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| 01/02/2027 | Manual de Fluxos 2.2 | Seções 2, 3, 6 e 10 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| Book do SPI: `pain.009` e `pain.012` | 5.13.2 | 6, 7 e 8 | [mensagens e campos](../00-referencias/mensagens-e-campos.md) |
| Manual de Fluxos | 2.1 | 2, 3, 6 e 10 | [variantes](../00-referencias/variantes.md) |
| Regulamento do SPI | Resolução 195 | 6 e 15 | [variantes](../00-referencias/variantes.md) |
