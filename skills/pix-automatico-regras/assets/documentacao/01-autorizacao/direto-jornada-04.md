---
fluxo: autorizacao
variante: direto
subfluxos: [jornada-4]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Autorização: direto, jornada 4

## 1. Fluxo e variante

O cliente **paga** por um QR Code e, depois do pagamento, recebe uma **proposta** para habilitar o Pix Automático nas cobranças recorrentes futuras. Se ele aceitar, o PSP pagador envia a confirmação da recorrência. Como na [jornada 3](direto-jornada-03.md), o pagamento e a autorização acontecem juntos, mas aqui o cliente chega ao pagamento primeiro e só depois recebe a proposta.

Nesta variante, os dois PSPs são diretos. Veja [variantes e cenários](../00-referencias/variantes.md).

## 2. Desenho

### Visão macro

O fluxo todo, com PSPs e liquidantes diferentes. O pagamento passa pelo SPI, e a proposta de autorização, pela ICOM.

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

A proposta é a faixa **1**, e o pagamento, a faixa **5**.

### Cenários de participantes

| Cenário | Existe? | Como fica a autorização |
|---|---|---|
| [1. PSPs e liquidantes diferentes](../03-agendamento/direto.md#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Por `pain.012`, pela ICOM. O pagamento, pelo SPI |
| [2. PSPs diferentes, mesmo liquidante](../03-agendamento/direto.md#cenário-2-psps-diferentes-mesmo-liquidante) | Não | Não se aplica |
| [3. Mesmo PSP, mesmo liquidante](../03-agendamento/direto.md#cenário-3-mesmo-psp-mesmo-liquidante) | **Sim** | Interna, sem mensagens |
| [4. Mesmo PSP, liquidantes diferentes](../03-agendamento/direto.md#cenário-4-mesmo-psp-liquidantes-diferentes) | Não | Não se aplica |

#### Cenário 1: PSPs e liquidantes diferentes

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

## 3. Diagrama de sequência

Ponto de partida: o diagrama "Jornada 4" de [entidades e fluxos](../01-entidades-e-fluxos.md#jornada-4-pagar-e-depois-receber-a-oferta), aqui detalhado com as mensagens e as exceções.

```mermaid
sequenceDiagram
    autonumber
    participant U as Empresa
    participant C as Cliente
    participant P as PSP pagador
    participant I as BCB (ICOM e SPI)
    participant R as PSP recebedor
    U->>C: QR Code com cobrança e recorrência
    C->>P: Lê e paga
    P->>I: pacs.008
    I->>R: pacs.008
    R->>I: pacs.002 (liquidado)
    I->>P: pacs.002 (liquidado)
    P->>C: Propõe habilitar o Pix Automático
    C->>P: Aceita
    P->>I: pain.012 (confirmação)
    I->>R: pain.012 (confirmação)
    R->>U: Recorrência confirmada
```

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Cliente aceitar a proposta | Até **30 dias**, ou menos se a empresa definir | Cliente | O pedido expira | IN BCB 513, art. 3º |
| Confirmar o recebimento da mensagem | **1 minuto** | PSP pagador | O PSP recebedor cancela (`NRES`) | Manual de Tempos 7.0, 3.1 |
| Responder à autorização | **1 hora** | PSP recebedor | O cliente é avisado | Manual de Tempos 7.0, 3.2 |

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Pagamento feito | PSP pagador | Após pagar | Comprovante comum de Pix. **Não** é identificado como Pix Automático | Não | Requisitos de Experiência 7.3, item 41 |
| Proposta de habilitação | PSP pagador | Após o pagamento | O que é o Pix Automático e as cobranças que ele cobriria | Não | Manual de Fluxos 2.1, 5.1.4 |
| Autorização concluída | PSP pagador | Após a confirmação | Que o Pix Automático foi autorizado | Não | Manual de Fluxos 2.1, 5.1.4 |

## 6. Comunicações com o SPI ou fluxo interno

| Ordem | Mensagem | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | `pacs.008` | PSP pagador | PSP recebedor, pelo SPI | Secundário | `pacs.002` |
| 2 | `pacs.002` (liquidado) | PSP recebedor | PSP pagador, pelo SPI | Secundário | Não há |
| 3 | `pain.012` (confirmação) | PSP pagador | PSP recebedor | Primário | `pain.012` (resposta) |
| 4 | `pain.012` (resposta) | PSP recebedor | PSP pagador | Primário | Não há |

## 7. Validações

As da [jornada 1](direto-jornada-01.md#7-validações) e as do pagamento, feitas na [efetivação](../05-efetivacao/direto.md). A proposta só é feita se o pagamento for liquidado.

**Regras verificáveis desta seção:** `PXA-AUT-01`, `PXA-AUT-02`, `PXA-AUT-03`, `PXA-AUT-04`, `PXA-AUT-05`, `PXA-CTA-01`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

Os campos da recorrência são os da [jornada 1](direto-jornada-01.md#8-preenchimento-dos-campos). O pagamento usa os campos da [efetivação](../05-efetivacao/direto.md).

## 9. Tipos de conta

Igual à [jornada 1](direto-jornada-01.md#9-tipos-de-conta).

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto (jornada 4) | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|
| Ordem | Pagamento, depois a proposta | Igual ao direto, com o liquidante | Não há jornada equivalente | Só o pagamento |
| Quando a proposta aparece | Depois do pagamento liquidado | Igual ao direto | Não se aplica | Não se aplica |

## 11. Limites

Iguais aos da [jornada 1](direto-jornada-01.md#11-limites).

## 12. Erros e novas tentativas

Os códigos da autorização são os da [jornada 1](direto-jornada-01.md#12-erros-e-novas-tentativas). Se o cliente recusar a proposta, o pagamento continua valendo, e a empresa cobra as próximas por outro meio.

## 13. Situação final

| Resultado | O que acontece | O que cada parte faz |
|---|---|---|
| Pagamento e aceite | Recorrência `CFDB` | A empresa agenda as próximas cobranças |
| Pagamento e recusa | Pagamento concluído, sem recorrência | A empresa cobra por outro meio |
| Pagamento falhou | Nada é proposto | A empresa gera outro QR Code |

## 14. Experiência nos canais

**Exigido pelo BCB:** a proposta de habilitação aparece depois do pagamento, com clareza de que o cliente pode recusar.

**A definir pelo PSP:** as telas de atendimento e operação internas.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Dúvida | Prazo para o cliente aceitar a proposta | Não achamos o prazo específico para a proposta. Usar o prazo geral da autorização |
| Dúvida | Sequência exata da proposta em relação às mensagens | O Manual de Fluxos traz a sequência, mas conferir o passo da proposta no diagrama |

## 16. Fontes

- **Manual de Fluxos do Pix 2.1**, seção 5.1.4: sequência da jornada 4.
- **Manual de Tempos do Pix 7.0**, seção 3.
- **Requisitos Mínimos para a Experiência do Usuário 7.3**, itens 11 a 13 e 41.
- **Catálogo do SPI 5.13.2**: `pain.012`, `pacs.008` e `pacs.002`.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. O passo a passo comum está em [como atualizar a documentação](../00-referencias/como-atualizar.md).

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| 01/07/2027 | Res. BCB 587, art. 11-S, § 3º: as alíneas c e d do art. 11-Q, § 1º, VII, não se aplicam à conta-salário. A equivalência com esta jornada é a confirmar (lacuna L18) | Seções 1, 2 e 15 |
| 01/02/2027 | Manual de Fluxos 2.2 | Seções 2, 3 e 6 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| Book do SPI: `pain.012`, `pacs.008` e `pacs.002` | 5.13.2 | 6, 7 e 12 | [mensagens e campos](../00-referencias/mensagens-e-campos.md) e [códigos](../00-referencias/codigos-de-erro.md) |
| Manual de Fluxos | 2.1 | 2, 3 e 6 | [variantes](../00-referencias/variantes.md) |
| Manual de Tempos | 7.0 | 4 | [prazos](../00-referencias/prazos.md) |
