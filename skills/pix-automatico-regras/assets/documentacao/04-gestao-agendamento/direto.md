---
fluxo: gestao-agendamento
variante: direto
subfluxos: [cancelamento-pelo-cliente, cancelamento-pela-empresa, atualizacao-pela-empresa, atualizacao-pelo-cliente]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Gestão do agendamento: direto

## 1. Fluxo e variante

Depois que a cobrança foi agendada, o agendamento pode ser **cancelado**, pelo cliente ou pela empresa, até um prazo. Um agendamento **não é alterado**: para mudar valor ou data, a empresa cancela e cria outra cobrança, com novo `txid`. O cliente pode mudar o valor máximo, mas isso não altera o que já está agendado. **Nenhum dinheiro se move aqui.**

Nesta variante, os dois PSPs são diretos. Veja [variantes e cenários](../00-referencias/variantes.md).

## 2. Desenho

### Visão macro

O fluxo todo, com PSPs e liquidantes diferentes. O cancelamento do agendamento passa pela ICOM, como o agendamento.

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

A gestão do agendamento é a faixa **4**, com as partes `a` a `d`.

### Cenários de participantes

| Cenário | Existe? | Como fica a gestão |
|---|---|---|
| [1. PSPs e liquidantes diferentes](../03-agendamento/direto.md#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Por `camt.055` e `camt.029`, pela ICOM |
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
    C->>P: Pede o cancelamento, até 23h59 da véspera
    P->>P: Cancela o agendamento
    P->>I: camt.055 (SLBD)
    I->>R: camt.055
    R->>R: Registra o cancelamento
    R->>I: camt.029 (até 12 h)
    I->>P: camt.029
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
    U->>R: Pede o cancelamento, até 22h da véspera
    alt A cobrança ainda não foi enviada ao PSP pagador
        R->>R: Cancela a cobrança e avisa a empresa
    else Já foi enviada
        R->>I: camt.055 (SLCR)
        I->>P: camt.055
        P->>P: Cancela o agendamento
        P->>C: Avisa, se o cliente já sabia do agendamento
        P->>I: camt.029 (até 12 h)
        I->>R: camt.029
        R->>U: Avisa
    end
```

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Cliente cancelar o agendamento | Até **23h59** da véspera da data prevista | Cliente, pelo PSP dele | O pagamento segue | IN BCB 513, art. 8º, I |
| Pedido da empresa chegar ao PSP do pagador | Até **22h** da véspera | PSP recebedor | Recusa com `FBRD` | IN BCB 513, art. 8º, II |
| Responder ao cancelamento (`camt.055`) | **12 horas** | PSP pagador | Vale como cancelado | Manual de Tempos 7.0, 3.4 |
| Cancelar `NTAG` pelo cliente | Não é permitido | Não se aplica | Não se aplica | Manual de Padrões 2.11.0, Anexo IV, 3.3.7 |

Veja [prazos](../00-referencias/prazos.md).

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Agendamento cancelado pelo cliente | PSP pagador | Logo após o cancelamento | Confirmação do cancelamento | Não se aplica. O cliente pediu | Manual de Fluxos 2.1, 5.2.3 |
| Agendamento cancelado pela empresa | PSP pagador | Após o cancelamento, se o cliente já sabia do agendamento | Data, valor e empresa | Não | Requisitos de Experiência 7.3, item 51 |
| Cobrança cancelada pela empresa, antes de enviar ao pagador | Ninguém é obrigado | | | | Sem regra nos Requisitos |

A empresa é avisada pelo PSP dela, pela API Pix ou por arquivo. Veja [comunicações ao cliente](../00-referencias/comunicacoes-ao-cliente.md).

## 6. Comunicações com o SPI ou fluxo interno

A ICOM só retransmite. Nenhuma mensagem passa pelo SPI, porque não há pagamento.

### Cancelamento pelo cliente

| Ordem | Mensagem | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | `camt.055` (`SLBD`) | PSP pagador | PSP recebedor | Primário | `camt.029` |
| 2 | `camt.029` | PSP recebedor | PSP pagador | Primário | Não há |

### Cancelamento pela empresa

| Ordem | Mensagem | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | `camt.055` (`SLCR`) | PSP recebedor | PSP pagador | Primário | `camt.029` |
| 2 | `camt.029` | PSP pagador | PSP recebedor | Primário | Não há |

Quando os dois clientes são do mesmo PSP, não há mensagens. O PSP faz tudo nos próprios sistemas.

## 7. Validações

| Validação | Quem faz | Código se falhar |
|---|---|---|
| O agendamento existe e ainda não foi liquidado | PSP pagador | `CN01` |
| O `txid` e o E2E conferem com o original | Os dois PSPs | `CH16` ou `FF08` |
| O pagamento ainda não foi concluído | PSP pagador | `PRJL` |
| O CNPJ ou CPF de quem pediu confere | Os dois PSPs | `CRNC` ou `DENC` |
| O pedido da empresa chegou até as 22h da véspera | PSP pagador | `FBRD` |

**Regras verificáveis desta seção:** `PXA-GAG-01`, `PXA-GAG-02`, `PXA-GAG-03`, `PXA-GAG-04`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

| Campo | Obrigatório? | Regra | Armadilha |
|---|---|---|---|
| `participanteSolicitanteDoCancelamento` | Sim | PSP do lado que teve a iniciativa | Pôr o PSP da outra ponta |
| `participanteDestinatarioDoCancelamento` | Sim | PSP do outro lado | |
| `idCancelamentoAgendamento` | Sim | Começa com `CA` | Repetir o de outra mensagem |
| `idConciliacaoRecebedorOriginal` e `idFimAFimOriginal` | Sim | Os da `pain.013` | Usar os da cobrança cancelada, em vez dos do agendamento |
| `motivoDoCancelamento` | Sim | `SLBD` (cliente), `SLCR` (empresa), `FAIL`, `CCLD`, `ACCT`, `BLCK` ou `OTHR` | Usar `SLBD` quando foi a empresa |
| `tipoSolicitacaoOuInformacao` | Sim | `DHIP` (o PSP do pagador informa) ou `DHSR` (o PSP do recebedor solicita) | Trocar os dois |

Veja [mensagens e campos](../00-referencias/mensagens-e-campos.md#camt055-cancelamento-de-agendamento).

## 9. Tipos de conta

Igual ao [direto da autorização](../01-autorizacao/direto-jornada-01.md#9-tipos-de-conta).

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|
| Cancelamento pelo cliente | `camt.055`, até 23h59 | Igual ao direto, pelo liquidante | `PATCH /pix/recurring-payments`, até 23h59 | Pelo app, até o horário do pagamento |
| Cancelamento pela empresa | `camt.055`, até 22h | Igual ao direto | `PATCH`, até 22h, ou só ela cancela novas tentativas | Não há |
| Resposta | `camt.029`, até 12 h | Igual ao direto | Resposta da API, com webhook | Não se aplica |
| Atualização do agendamento | Não há. Cancela e cria outro | Igual ao direto | Não há. Cancela e cria outro | Não se aplica |

## 11. Limites

| Limite | Valor | Vale para |
|---|---|---|
| Prazo de cancelamento do cliente | 23h59 da véspera | Cada agendamento |
| Prazo de cancelamento da empresa | 22h da véspera | Cada agendamento |
| Valor máximo | Mudar não altera o agendamento já feito | Só os agendamentos futuros |

Veja [limites](../00-referencias/limites.md).

## 12. Erros e novas tentativas

| Código | Significado | Recusa o cancelamento? | Tentar de novo? | Como |
|---|---|---|---|---|
| `FBRD` | Pedido da empresa depois das 22h da véspera | Sim | Não | Não há o que cancelar. A empresa cobra por outro meio |
| `CN01` | Agendamento já cancelado | Sim | Não | Conferir a situação |
| `PRJL` | Pagamento já concluído | Sim | Não | Conferir a situação |
| `CH16` ou `FF08` | `txid` ou E2E diferentes do original | Sim | Sim | Corrigir e enviar de novo |

## 13. Situação final

| Resultado | Situação do agendamento | O que cada parte faz |
|---|---|---|
| Cancelado pelo cliente | Cancelado | O PSP pagador não debita. A empresa é avisada |
| Cancelado pela empresa | Cancelado | O PSP pagador não debita. O cliente é avisado, se já sabia do agendamento |
| Cancelamento recusado | Continua agendado | A empresa é avisada, e o agendamento segue para a efetivação |

## 14. Experiência nos canais

**Exigido pelo BCB:**

- O cliente vê os pagamentos agendados e pode cancelar cada um até 23h59 da véspera (Requisitos de Experiência 7.3, itens 32 e 34).
- O cliente vê o nome e o CNPJ da empresa, o valor, a data e o objeto de cada agendamento.

**Opcional pelo BCB:** o PSP pode oferecer a edição de um parâmetro (valor máximo, linha de crédito ou avisos) em todas as autorizações de uma vez (itens 3 e 37 a 39). Isso não altera os agendamentos já feitos.

**A definir pelo PSP:** as telas de atendimento e operação internas.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Dúvida | Cancelamento do agendamento pelo cliente cancela também a cobrança da empresa? | O Manual de Fluxos 5.2.3 só fala no agendamento. A linha da seção 3 do documento de agendamento diz que a cobrança também é cancelada. Confirmar com o BCB |
| Dúvida | O cliente pode cancelar uma `NTAG`? | Ver [agendamento, seção 15](../03-agendamento/direto.md#15-interpretações-e-dúvidas-em-aberto). O Manual de Padrões diz que não. A IN 513 não traz essa exceção |
| Interpretação | Edição em lote | Os Requisitos tratam da edição em lote dos parâmetros das autorizações (itens 3 e 37 a 39), e não dos agendamentos. Um agendamento não é alterado |
| Interpretação | "Cancelar e criar outra" para a empresa mudar o valor ou a data | É a regra do agendamento: a `pain.013` não pode ser alterada |

## 16. Fontes

- **IN BCB 513/2024**, art. 8º: cancelamento de ordem agendada.
- **Manual de Fluxos do Pix 2.1**, seções 5.2.3 e 5.2.4: sequência do cancelamento.
- **Manual de Padrões para Iniciação do Pix 2.11.0**, Anexo IV, 3.3.7: `NTAG` e cancelamento.
- **Manual de Tempos do Pix 7.0**, seção 3.4.
- **Requisitos Mínimos para a Experiência do Usuário 7.3**, itens 3, 32 a 34, 37 a 39 e 51.
- **Catálogo do SPI 5.13.2**: `camt.055` e `camt.029`.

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
| Book do SPI: `camt.055` e `camt.029` | 5.13.2 | 6, 7, 8 e 12 | [mensagens e campos](../00-referencias/mensagens-e-campos.md) e [códigos](../00-referencias/codigos-de-erro.md) |
| IN BCB 513 | Redação da IN 743 | 4 e 11 | [prazos](../00-referencias/prazos.md) |
| Requisitos de Experiência | 7.3 | 5 e 14 | [comunicações](../00-referencias/comunicacoes-ao-cliente.md) |
