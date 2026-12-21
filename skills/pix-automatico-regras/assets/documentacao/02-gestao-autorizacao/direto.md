---
fluxo: gestao-autorizacao
variante: direto
subfluxos: [cancelamento-pelo-cliente, cancelamento-pela-empresa, cancelamento-pelo-psp, alteracao]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Gestão da autorização: direto

## 1. Fluxo e variante

Depois de confirmada, a autorização pode ser **alterada** ou **cancelada**. Quem muda é o cliente, a empresa ou o próprio PSP. Cancelar a autorização derruba os agendamentos que ainda não foram liquidados, a partir do dia seguinte. **Nenhum dinheiro se move aqui.**

Nesta variante, os dois PSPs são diretos. Veja [variantes e cenários](../00-referencias/variantes.md).

## 2. Desenho

### Visão macro

O fluxo todo, com PSPs e liquidantes diferentes. A gestão da autorização passa pela ICOM, como a autorização.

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

A gestão da autorização é a faixa **2**. Ela tem quatro partes: `a` a empresa cancela, `b` o cliente cancela, `c` a empresa atualiza e `d` o cliente atualiza.

### Cenários de participantes

| Cenário | Existe? | Como fica a gestão |
|---|---|---|
| [1. PSPs e liquidantes diferentes](../03-agendamento/direto.md#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Por `pain.011` e `pain.012`, pela ICOM |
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

Ponto de partida: o diagrama "Cancelar" de [entidades e fluxos](../01-entidades-e-fluxos.md#cancelar), aqui detalhado com as mensagens e as exceções.

### Cancelamento pelo cliente

```mermaid
sequenceDiagram
    autonumber
    participant C as Cliente
    participant P as PSP pagador
    participant I as BCB (ICOM)
    participant R as PSP recebedor
    participant U as Empresa
    C->>P: Pede o cancelamento
    P->>P: Cancela a autorização e os agendamentos seguintes
    P->>I: pain.011 (SLDB)
    I->>R: pain.011
    R->>R: Cancela a recorrência
    R->>I: pain.012 (até 12 h)
    I->>P: pain.012
    P->>C: Confirma o cancelamento
    R->>U: Avisa
```

### Cancelamento pela empresa

```mermaid
sequenceDiagram
    autonumber
    participant U as Empresa
    participant R as PSP recebedor
    participant I as BCB (ICOM)
    participant P as PSP pagador
    participant C as Cliente
    U->>R: Cancela a recorrência
    R->>R: Cancela e atualiza o status
    R->>I: pain.011 (SLCR)
    I->>P: pain.011
    P->>P: Cancela a autorização e os agendamentos seguintes
    P->>I: pain.012 (até 12 h)
    I->>R: pain.012
    P->>C: Avisa que a autorização foi cancelada
```

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Responder ao cancelamento (`pain.011`) | **12 horas** | PSP que recebe | Vale como cancelado | Manual de Tempos 7.0, 3.3 |
| Cancelamento pelo cliente derruba os agendamentos | A partir do **dia seguinte** à data do cancelamento. O do próprio dia segue | PSP pagador | Não se aplica | IN BCB 513, art. 9º, § 1º |
| Cancelamento pela empresa, até 22h | Derruba os agendamentos a partir do **dia seguinte** | PSP pagador | Não se aplica | IN BCB 513, art. 9º, § 2º |
| Cancelamento pela empresa, entre 22h e 23h59 | Mantém também o agendamento do dia seguinte | PSP pagador | Não se aplica | IN BCB 513, art. 9º, § 3º |
| Pedido de autorização sem resposta | **1 minuto** para confirmar o recebimento | PSP pagador | O PSP recebedor cancela (`NRES`) | Manual de Tempos 7.0, 3.1 |

O cancelamento de autorização pode ser pedido a qualquer momento. Só os agendamentos ainda não liquidados são afetados.

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Autorização cancelada pelo cliente | PSP pagador | Após o cancelamento | Confirmação do cancelamento | Não | Manual de Fluxos 2.1, 5.1.5 |
| Autorização cancelada pela empresa | PSP pagador | Após o cancelamento | Que foi a pedido da empresa, o nome dela, quais débitos caem, que o do próprio dia segue e que não haverá novos agendamentos | Não | Requisitos de Experiência 7.3, item 52 |
| Agendamento cancelado pela empresa | PSP pagador | Após o cancelamento, se o cliente já sabia do agendamento | Data, valor e empresa | Não | Requisitos de Experiência 7.3, item 51 |
| Alteração do valor máximo ou da linha de crédito | PSP pagador | Imediatamente | Que a alteração foi concluída | Não | Requisitos de Experiência 7.3, item 30 |

A empresa é avisada pelo PSP dela, pela API Pix ou por arquivo. Veja [comunicações ao cliente](../00-referencias/comunicacoes-ao-cliente.md).

## 6. Comunicações com o SPI ou fluxo interno

A gestão usa mensagens pela ICOM, sem passar pelo SPI, porque não há pagamento.

### Cancelamento

| Ordem | Mensagem | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | `pain.011` | Quem cancela | Outro PSP | Primário | `pain.012` (até 12 h) |
| 2 | `pain.012` | Quem recebe | Quem cancelou | Primário | Não há |

### Alteração

A alteração não usa mensagem entre PSPs. O cliente altera o valor máximo, a linha de crédito e os avisos no próprio PSP, e a empresa altera pela API Pix ou pelo arquivo, nos casos previstos. Veja [seção 15](#15-interpretações-e-dúvidas-em-aberto).

Quando os dois clientes são do mesmo PSP, não há mensagens. O PSP faz tudo nos próprios sistemas.

## 7. Validações

| Validação | Quem faz | Código se falhar |
|---|---|---|
| A autorização existe e está confirmada | PSP pagador | `MD01` |
| A autorização não expirou | PSP pagador | `MD20` |
| Quem pediu o cancelamento confere | Os dois PSPs | `AP10` |
| O `idRecorrencia` existe | Os dois PSPs | `MD01` ou `AP04` |
| O PSP do pagador confere | Os dois PSPs | `AP11` |
| Pedido de cancelamento não identificado | PSP pagador | `AP09` |

**Regras verificáveis desta seção:** `PXA-GAU-01`, `PXA-GAU-02`, `PXA-GAU-03`, `PXA-GAU-04`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

| Campo | Obrigatório? | Regra | Exemplo | Armadilha |
|---|---|---|---|---|
| `motivoCancelamento` (`pain.011`) | Sim | `SLDB` (cliente), `SLCR` (empresa), `FRUD`, `ACCL`, `CPCL`, `DCSD`, `NRES`, `PCFD`, `SJUD`, `OTHS` ou `ERSL` | `SLCR` | Usar `SLDB` quando quem pediu foi a empresa |
| `cpfCnpjSolicitanteCancelamento` | Sim | De quem pediu | | Pôr o CNPJ da empresa quando foi o cliente |
| `idRecorrencia` | Sim | O da autorização original | `RR2222222220270110abcde123456` | Usar outro ID |
| `idInformacaoCancelamento` | Sim | Começa com `IC` | `IC1111111120270517abcde123456` | Repetir o de outra mensagem |
| `tipoSituacaoDaRecorrencia` | Sim | Duas vezes, nesta ordem: `CRTN` e `CLTN` | | Enviar só uma |

Na alteração, a empresa só pode mudar o que a própria mensagem `pain.012` permite. Os demais campos exigem cancelar e criar outra autorização. Veja [mensagens e campos](../00-referencias/mensagens-e-campos.md).

## 9. Tipos de conta

Igual ao [direto da autorização](../01-autorizacao/direto-jornada-01.md#9-tipos-de-conta).

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|
| Cancelamento | `pain.011` e `pain.012` | Igual ao direto, pelo liquidante | `PATCH /recurring-consents`, com `REVOKED` | Não há |
| Quem pode cancelar | Cliente, empresa e PSPs | Igual ao direto | Cliente e empresa, pelo PSI | Não há |
| Alteração do valor máximo | No PSP pagador | Igual ao direto | No PSP pagador e no PSI, pelo `PATCH` | Não há |
| Agendamentos afetados | Os a partir do dia seguinte | Igual ao direto | Os até 23h59 do dia seguinte | Não há |

## 11. Limites

| Limite | Valor | Quem define | Vale para |
|---|---|---|---|
| Valor máximo por cobrança | Cliente pode mudar a qualquer momento | Cliente, com piso da empresa, se houver | Agendamentos futuros |
| Linha de crédito | Ligada ou desligada pelo cliente | Cliente | Agendamentos futuros |

A mudança de valor máximo vale só para os próximos agendamentos. Veja [limites](../00-referencias/limites.md).

## 12. Erros e novas tentativas

| Código | Significado | Recusa a alteração ou o cancelamento? | Tentar de novo? | Como |
|---|---|---|---|---|
| `AP07` | Confirmação depois do prazo ou do cancelamento | Sim | Não | Ver a situação atual da autorização |
| `AP09` | Pedido a cancelar não identificado | Sim | Sim | Conferir o `idRecorrencia` |
| `AP10` | Quem pediu o cancelamento não confere | Sim | Sim | Corrigir e enviar de novo |
| `MD20` | A autorização já expirou | Sim | Não | Não há o que cancelar |

Se a alteração não for permitida, a empresa cancela a autorização e pede uma nova, com os dados corretos.

## 13. Situação final

| Resultado | Status da recorrência | O que cada parte faz |
|---|---|---|
| Cancelada pelo cliente | `CCLD` | O PSP pagador cancela os agendamentos a partir do dia seguinte |
| Cancelada pela empresa | `CCLD` | Igual, com os prazos de 22h e 23h59 |
| Cancelada pelo PSP | `CCLD` | O PSP avisa o cliente e a empresa |
| Alterada | `UPDT` | O novo valor vale para os agendamentos futuros |

## 14. Experiência nos canais

**Exigido pelo BCB:**

- O cliente vê as autorizações ativas com nome e CNPJ do recebedor, nome e CPF ou CNPJ do devedor, e pode cancelar cada uma (Requisitos de Experiência 7.3, item 25).
- O cliente pode editar o valor máximo, a linha de crédito e os avisos de agendamento, um a um (item 28).
- Ao mudar o valor máximo, o cliente é avisado de que a mudança vale só para os próximos agendamentos (item 28).
- Padrão antes de qualquer edição: valor máximo desligado, avisos ligados, linha de crédito ligada, quando o PSP oferece a linha (item 29).

**A definir pelo PSP:** as telas de atendimento e operação internas.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Interpretação | As quatro origens de cancelamento | Cliente, empresa, PSP recebedor (pedido pendente, `NRES`, `PCFD`, `ERSL`) e PSP pagador (fraude, ordem judicial, conta encerrada, falecimento). É a nossa leitura dos códigos de `pain.011` |
| Dúvida | Alteração da recorrência pela empresa, além de `loc` e nome do devedor | O Manual de Padrões 4.1.1 diz que só os campos do `PATCH` podem mudar. O manual não lista outros. Tratar como cancelar e criar outra |
| Dúvida | Alteração pelo cliente de dados que não sejam valor máximo, linha de crédito ou avisos | Não achamos regra. Tratar como cancelar e criar outra |

## 16. Fontes

- **IN BCB 513/2024**, art. 9º: cancelamento da autorização e dos agendamentos.
- **Manual de Fluxos do Pix 2.1**, seções 5.1.5 e 5.1.6: sequência do cancelamento.
- **Manual de Padrões para Iniciação do Pix 2.11.0**, seções 4.1.1, 4.1.3 e 4.2.1: alteração, cancelamento e solicitação pendente.
- **Manual de Tempos do Pix 7.0**, seção 3.
- **Requisitos Mínimos para a Experiência do Usuário 7.3**, itens 25, 28 a 30, 51 e 52.
- **Catálogo do SPI 5.13.2**: `pain.011` e `pain.012`.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. O passo a passo comum está em [como atualizar a documentação](../00-referencias/como-atualizar.md).

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| 01/02/2027 | Manual de Fluxos 2.2 | Seções 2, 3 e 6 |
| 01/03/2027 | Requisitos de Experiência 7.4 | Seções 5 e 14 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| Book do SPI: `pain.011` e `pain.012` | 5.13.2 | 6, 7, 8 e 12 | [mensagens e campos](../00-referencias/mensagens-e-campos.md) e [códigos](../00-referencias/codigos-de-erro.md) |
| IN BCB 513 | Redação da IN 743 | 4 e 11 | [prazos](../00-referencias/prazos.md) e [limites](../00-referencias/limites.md) |
| Manual de Padrões, Anexo IV | 2.11.0 | 8, 12 e 15 | [identificadores](../00-referencias/identificadores.md) |
| Requisitos de Experiência | 7.3 | 5 e 14 | [comunicações](../00-referencias/comunicacoes-ao-cliente.md) |
