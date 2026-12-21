---
fluxo: efetivacao
variante: direto
subfluxos: [contestacao-pelo-cliente, devolucao-por-cobranca-indevida, ressarcimento-pelo-dict, med-golpe-na-autorizacao]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Efetivação: devolução e MED

## 1. Fluxo e variante

Depois de liquidado, um pagamento do Pix Automático pode ser contestado pelo cliente no **MED** (Mecanismo Especial de Devolução), em até **80 dias**. Há dois caminhos, e eles são diferentes:

| Caminho | Quando | Quem devolve ao cliente | Depende do saldo da empresa? |
|---|---|---|---|
| **Cobrança indevida** | Pagamento sem autorização vigente, com parâmetros diferentes dos autorizados, ou por falha operacional do PSP do pagador (por exemplo, ordem enviada depois de o agendamento ser cancelado) | **PSP do pagador**, com recursos próprios, em até **24 horas** | **Não.** Depois, o PSP do pagador tenta se ressarcir com o PSP do recebedor |
| **Golpe na autorização** | O cliente autorizou, mas a empresa era golpista | **PSP do recebedor**, pelo MED de fraude | **Sim** |

Na cobrança indevida, o PSP do pagador devolve primeiro e depois abre uma solicitação de devolução no DICT, com o motivo `pix_automatico`. Se houver saldo na conta da empresa, o PSP do recebedor o reembolsa por uma **`pacs.008` com finalidade `REFU`**. Não há notificação de infração antes.

O MED **não** cobre desacordo comercial, arrependimento nem transferência para a pessoa errada (Regulamento do Pix, art. 41-B, § 1º). **O dinheiro se move.**

Este documento vale para o direto. O indireto e o Open Finance estão na [seção 10](#10-diferenças-direto-indireto-open-finance-e-pix-comum). Veja [variantes e cenários](../00-referencias/variantes.md).

## 2. Desenho

### Visão macro

O fluxo todo, com PSPs e liquidantes diferentes. O ressarcimento entre os PSPs passa pelo DICT (pedido) e pelo SPI (dinheiro).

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

A devolução não tem faixa própria no desenho de mensagens. A `pacs.008` com `REFU` segue o caminho da faixa **5**, no sentido contrário: sai do PSP do recebedor e chega ao PSP do pagador. O pedido pelo DICT está na [seção 6](#6-comunicações-com-o-spi-ou-fluxo-interno).

### Cenários de participantes

| Cenário | Existe? | Como fica a devolução |
|---|---|---|
| [1. PSPs e liquidantes diferentes](../03-agendamento/direto.md#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Pedido pelo DICT e reembolso pelo SPI |
| [2. PSPs diferentes, mesmo liquidante](../03-agendamento/direto.md#cenário-2-psps-diferentes-mesmo-liquidante) | Não | Não se aplica |
| [3. Mesmo PSP, mesmo liquidante](../03-agendamento/direto.md#cenário-3-mesmo-psp-mesmo-liquidante) | **Sim** | O PSP devolve ao cliente e se ressarce nos próprios livros. Ver a [seção 15](#15-interpretações-e-dúvidas-em-aberto) |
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

Ponto de partida: o diagrama "Devolução, no Pix comum" de [entidades e fluxos](../01-entidades-e-fluxos.md#devolução), aqui detalhado com as mensagens e as exceções.

### Cobrança indevida

```mermaid
sequenceDiagram
    autonumber
    participant C as Cliente
    participant P as PSP pagador
    participant D as DICT
    participant S as SPI
    participant R as PSP recebedor
    participant U as Empresa
    C->>P: Contesta no app: cobrança indevida
    P->>C: Protocolo e prazo de resposta (até 24 h)
    P->>P: Confere autorização, parâmetros e falha própria
    P->>C: Devolve com recursos próprios, em até 24 h
    P->>D: Cria solicitação de devolução (pix_automatico)
    R->>D: Consulta as solicitações abertas
    alt Há saldo na conta da empresa
        R->>S: pacs.008 (REFU): paga a empresa, recebe o PSP pagador
        S->>P: pacs.008 (REFU)
        R->>U: Avisa a devolução
    end
    R->>D: Conclui: aceita total, parcial ou rejeitada
    P->>D: Consulta o resultado
```

### Golpe na autorização

O caminho completo está no Manual Operacional do DICT, capítulo 20 (recuperação de valores). Aqui fica o resumo.

```mermaid
sequenceDiagram
    autonumber
    participant C as Cliente
    participant P as PSP pagador
    participant D as DICT
    participant R as PSP recebedor
    participant U as Empresa
    participant S as SPI
    C->>P: Contesta no app: golpe na autorização
    P->>D: Abre a recuperação de valores
    D-->>R: Notificação de infração
    R->>R: Bloqueia o valor na conta da empresa
    R->>U: Avisa o bloqueio
    alt Procedente e com saldo
        R->>S: pacs.004 (FR01)
        S->>P: pacs.004
        P->>C: Crédito e aviso
    end
```

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Contestar a transação | Até **80 dias** da transação | Cliente | O PSP informa que o prazo acabou | Requisitos de Experiência 7.3, capítulo MED, itens 03 e 06 |
| Responder e devolver, na cobrança indevida | Até **24 horas** após o pedido | PSP pagador | Descumprimento da norma | IN BCB 513, art. 15. Requisitos de Experiência 7.3, capítulo MED, item 15 |
| Iniciar uma devolução no MED | Até **90 dias** da transação original | PSPs | Não há mais devolução | Regulamento do Pix, art. 41-A, II |
| Concluir a solicitação `pix_automatico` no DICT | **48 horas**, no percentil 95 | PSP recebedor | Conta no indicador de ANS | Manual de Tempos 7.0, 4.2.1.9 |
| Concluir a solicitação por fraude no DICT | **6 horas**, no percentil 99 | PSP recebedor | Conta no indicador de ANS | Manual de Tempos 7.0, 4.2.1.8 |
| Bloqueio na conta da empresa, no golpe | Até **11 dias** | PSP recebedor | Não definido aqui | Requisitos de Experiência 7.3, capítulo MED, item 26 |

Os 48 e os 6 horas são metas de indicador (percentil), e não prazo para cada pedido. Veja [prazos](../00-referencias/prazos.md).

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Contestação registrada, cobrança indevida | PSP pagador | No registro | Protocolo com data e hora, prazo de resposta de até 24 horas e que o valor será ressarcido nesse prazo, se for procedente | Não | Requisitos 7.3, capítulo MED, item 15 |
| Contestação registrada, golpe | PSP pagador | No registro | Protocolo, prazo máximo de resposta, que a devolução depende de saldo e que a instituição da empresa será notificada | Não | Requisitos 7.3, capítulo MED, item 17 |
| Falha ao registrar | PSP pagador | Imediatamente | Que o registro não foi feito, por problema técnico | Não | Requisitos 7.3, capítulo MED, item 18 |
| Contestação já negada antes | PSP pagador | Na tentativa | Que não é possível novo registro, e o canal de atendimento | Não | Requisitos 7.3, capítulo MED, item 19 |
| Crédito da devolução | PSP pagador | Imediatamente | Valor creditado, remetente, data e hora e valor da transação original | Não | Requisitos 7.3, capítulo MED, item 29 |
| Bloqueio, liberação e devolução, no golpe | PSP recebedor, à empresa | Imediatamente | Pagador, data e hora, valor, motivo, valor bloqueado e prazo do bloqueio (11 dias) | Não | Requisitos 7.3, capítulo MED, itens 26 a 28. Regulamento, art. 41-F |
| Devolução, na cobrança indevida | PSP recebedor, à empresa | Após a `pacs.008` | Que houve devolução | Não | Manual Operacional do DICT, 17.3.1 |

Veja [comunicações ao cliente](../00-referencias/comunicacoes-ao-cliente.md).

## 6. Comunicações com o SPI ou fluxo interno

### Cobrança indevida

| Ordem | Mensagem | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | DICT: criar solicitação de devolução (`pix_automatico`) | PSP pagador | DICT | API do DICT | Solicitação "aberta" |
| 2 | DICT: consulta das solicitações abertas | PSP recebedor | DICT | API do DICT | Lista |
| 3 | `pacs.008` com `REFU` | PSP recebedor | SPI, e daí ao PSP pagador | Secundário | `pacs.002` |
| 4 | DICT: fechar a solicitação | PSP recebedor | DICT | API do DICT | Solicitação "concluída" |
| 5 | DICT: consulta das solicitações concluídas | PSP pagador | DICT | API do DICT | Resultado |

A regra geral do DICT diz que a devolução de uma `pacs.008` é uma `pacs.004`. A cobrança indevida do Pix Automático é a exceção: como o cliente já foi ressarcido, o reembolso vai **ao PSP do pagador**, por uma nova `pacs.008` com `REFU` (Manual Operacional do DICT, 17.3). Os campos e os códigos da `pacs.004` estão em [mensagens e campos](../00-referencias/mensagens-e-campos.md#pacs004-devolução-de-pagamento-liquidado). Pela seção 17.1 do manual, a falha operacional do PSP pagador é devolvida por `pacs.004` com `BE08`, e não há exclusão expressa do Pix Automático. Por isso o caminho desse caso está em aberto: ver a D13.

### Golpe na autorização

Segue o MED de fraude: recuperação de valores no DICT, notificação de infração, bloqueio e `pacs.004` com o motivo `FR01`. Veja o Manual Operacional do DICT, capítulos 10 e 20.

## 7. Validações

| Validação | Quem faz | Se falhar |
|---|---|---|
| A transação tem no máximo 80 dias | PSP pagador | Não registra a contestação |
| O motivo é coberto pelo MED | PSP pagador | Não registra, e orienta o cliente a falar com a empresa (Regulamento, art. 41-B, § 1º) |
| Na cobrança indevida, houve mesmo erro do PSP pagador | PSP pagador | Recusa a contestação no prazo de 24 horas |
| A contestação não foi negada antes | PSP pagador | Não registra (item 19) |
| Há saldo na conta da empresa | PSP recebedor | Solicitação rejeitada com `no_balance`, ou aceita parcial |
| O relacionamento com a empresa continua | PSP recebedor | Solicitação rejeitada com `account_closure` |

Na cobrança indevida, o PSP do recebedor **não monitora** a conta depois de uma devolução parcial ou de uma rejeição (Manual Operacional do DICT, capítulo 17).

**Regras verificáveis desta seção:** `PXA-DEV-01`, `PXA-DEV-02`, `PXA-DEV-03`, `PXA-DEV-04`, `PXA-DEV-05`, `PXA-DEV-06`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

### Solicitação no DICT

| Campo | Obrigatório? | Regra | Armadilha |
|---|---|---|---|
| `TransactionId` | Sim | `EndToEndId` da transação contestada | Usar o `txid` |
| `RefundReason` | Sim | `pix_automatico` | Usar `operational_flaw`: ele **não** cobre erro no Pix Automático |
| `RefundAmount` | Sim | Valor a devolver | Pedir mais que o pago |
| `RefundDetails` | Não | Texto livre para ajudar a análise | |

### Fechamento no DICT

| Campo | Obrigatório? | Regra |
|---|---|---|
| `RefundAnalysisResult` | Sim | `totally_accepted`, `partially_accepted` ou `rejected` |
| `RefundRejectionReason` | Se rejeitada | `no_balance`, `account_closure` ou `other`. O `invalid_request` vale só para `operational_flaw` |
| `RefundTransactionId` | Se aceita | O `idFimAFim` da `pacs.008` com `REFU` |
| `RefundAnalysisDetails` | Não | Texto livre |

### `pacs.008` com `REFU`

| Campo | Regra | Armadilha |
|---|---|---|
| `finalidadeDaTransacao` | `REFU` | Usar `IPAY` |
| `prioridadePagamento` | `HIGH` | Enviar `NORM` |
| `formaDeIniciacao` | `MANU` | Repetir o `AUTO` do pagamento original |
| Usuário pagador | A empresa: nome, CNPJ, conta e agência creditadas na transação original | Pôr o cliente |
| Usuário recebedor | O PSP do pagador original: CNPJ e ISPB ou conta | Pôr o cliente, que já foi ressarcido |
| `valor` | Único campo de valor | Preencher valores de troco ou saque |
| Bloco `Strd` | Não preencher | |

Fontes: Manual Operacional do DICT, capítulo 17, e Catálogo do SPI 5.13.2, `pacs.008`. Veja [mensagens e campos](../00-referencias/mensagens-e-campos.md#pacs008-o-que-é-próprio-do-pix-automático).

## 9. Tipos de conta

Na `pacs.008` com `REFU`, a conta debitada é a da empresa que recebeu o pagamento original, e a creditada é a do PSP do pagador (ISPB ou conta). Para o pagamento original, veja o [direto](direto.md#9-tipos-de-conta).

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|
| Quem devolve ao cliente, na cobrança indevida | PSP pagador, com recursos próprios | Igual ao direto | A detentora, que é o PSP do pagador | Não se aplica |
| Pedido de ressarcimento | DICT, `pix_automatico` | Pelo PSP com acesso direto ao DICT (responsável ou liquidante) | Igual ao direto | DICT, `fraud` ou `operational_flaw` |
| Mensagem do dinheiro | `pacs.008` com `REFU` | Igual ao direto | Igual ao direto | `pacs.004` |
| Notificação de infração antes | Não | Não | Não | Sim, na fraude |
| Golpe | MED de fraude | Igual ao direto | Igual ao direto | MED de fraude |

O indireto segue o fluxo 17.3.2 do Manual Operacional do DICT. No Open Finance, o PSI não aparece nos fluxos do MED. Veja a [seção 15](#15-interpretações-e-dúvidas-em-aberto).

## 11. Limites

| Limite | Regra | Fonte |
|---|---|---|
| Saldo da empresa | Na cobrança indevida, **não** é condição para o cliente ser ressarcido. É condição para o ressarcimento do PSP do pagador | Regulamento do Pix, art. 41-A, I e §§ 1º e 2º |
| Limites de valor do Pix | As devoluções do capítulo XI do Regulamento não consomem os limites de valor | IN BCB 512, art. 3º, § 12 |
| Janela de 90 dias | Prazo máximo para iniciar a devolução | Regulamento do Pix, art. 41-A, II |

## 12. Erros e novas tentativas

| Situação | Resultado no DICT | O que fazer |
|---|---|---|
| Sem saldo na conta da empresa | `rejected`, com `no_balance`, ou `partially_accepted` | Na cobrança indevida, não há monitoramento posterior. O prejuízo fica com o PSP do pagador |
| Empresa encerrou a conta | `rejected`, com `account_closure` | Igual |
| Pedido aberto sem motivo | `rejected`, com `other` | O PSP do pagador revê o caso |
| A `pacs.008` com `REFU` é recusada | Não se aplica | Ver os códigos de [`pacs.002`](../00-referencias/codigos-de-erro.md#pacs002-recusa-do-pagamento) |

Enquanto a solicitação não é analisada, o PSP do pagador pode cancelá-la.

## 13. Situação final

| Resultado | Cliente | Empresa | PSPs |
|---|---|---|---|
| Cobrança indevida, procedente | Ressarcido em até 24 horas | Debitada, se houver saldo | O PSP do pagador é reembolsado no todo, em parte ou em nada |
| Cobrança indevida, não procedente | Avisado em até 24 horas | Nada muda | Sem solicitação no DICT |
| Golpe, procedente e com saldo | Recebe a devolução | Debitada | `pacs.004` com `FR01` |
| Golpe, sem saldo | Avisado, após 90 dias, de que não haverá devolução | Nada muda | Requisitos 7.3, capítulo MED, item 24 |

Estados da solicitação no DICT: aberta, concluída ou cancelada.

## 14. Experiência nos canais

**Exigido pelo BCB** (Requisitos de Experiência 7.3, capítulo Autoatendimento MED):

- A contestação fica no ambiente Pix, e vale para golpe e para falha do PSP do pagador no Pix Automático (item 01).
- O cliente é informado das regras: prazo de 80 dias, o que o MED não cobre e, na cobrança indevida, a devolução em até 24 horas (itens 03 e 04).
- Ao contestar um Pix Automático, o cliente escolhe o motivo. As opções cobrem: autorizei, mas a empresa era golpista; não autorizei essa cobrança; já cancelei a autorização; a cobrança é diferente da autorização; outra situação (item 14).
- O cliente consulta as contestações e pode cancelá-las (itens 22 a 25).

**Recomendado pelo BCB:** pedir um relato de até 2.000 caracteres na "outra situação", oferecer uma opção fora do MED com orientação (item 20) e permitir contestar várias transações de uma vez (item 21).

**A definir pelo PSP:** as telas de atendimento e de operação internas.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Correção | Versões anteriores deste documento diziam que o PSP recebedor devolve, e depois deixavam o mecanismo "a confirmar" | Corrigido com o Regulamento, arts. 41-A a 41-C, e o Manual Operacional do DICT, 17.3 |
| Interpretação | No Open Finance, a detentora é o PSP do pagador e segue o mesmo fluxo. O PSI não participa | As fontes do MED não citam o PSI |
| Interpretação | Mesmo PSP para o cliente e para a empresa | O PSP devolve e se ressarce nos próprios livros, sem DICT nem SPI. As fontes não tratam o caso |
| Dúvida | A `pacs.008` com `REFU` conta nos limites de valor? | A IN 512 exclui as devoluções do capítulo XI. A `REFU` é um reembolso entre PSPs. Tratar como fora dos limites do cliente. Confirmar com o BCB |
| Dúvida | Prazo para o PSP do recebedor concluir a solicitação `pix_automatico` | Só há o indicador de 48 horas no percentil 95. Não achamos prazo por pedido |
| Recomendação | Golpe na autorização | Além de contestar, oferecer ao cliente o cancelamento da autorização. Não é exigência das fontes |
| Mudança já vigente | Resolução BCB 559/2026, com efeitos a partir de 1º/07/2026 | Revogou o pedido de cancelamento da devolução pela empresa (art. 41-G) e mudou as regras do bloqueio (art. 41-D) |

## 16. Fontes

- **Regulamento do Pix** (Resolução BCB 1/2020), arts. 41-A a 41-I, com a redação das Resoluções BCB 402/2024, 493/2025 e 559/2026.
- **IN BCB 513/2024**, art. 15: devolução em até 24 horas pelo PSP do pagador.
- **IN BCB 512/2024**, art. 3º, § 12: devoluções fora dos limites de valor.
- **Manual Operacional do DICT 8.5**, capítulo 17 (solicitação de devolução, 17.3 para o Pix Automático) e capítulos 10 e 20 (notificação de infração e recuperação de valores).
- **Manual de Tempos do Pix 7.0**, 4.2.1.8 e 4.2.1.9.
- **Requisitos Mínimos para a Experiência do Usuário 7.3**, capítulo Autoatendimento MED.
- **Catálogo do SPI 5.13.2**: `pacs.008` (finalidade `REFU`) e `pacs.004` (motivos `BE08` e `FR01`).
- **Manual de Penalidades do Pix** (Resolução BCB 507/2025): o descumprimento das regras do MED é infração.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. O passo a passo comum está em [como atualizar a documentação](../00-referencias/como-atualizar.md).

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| 01/02/2027 | Res. BCB 587, art. 40, § 1º: a devolução de um Pix deve ser iniciada pelo recebedor, por conta própria ou a pedido do pagador | Seções 3, 6 e 12 |
| 01/02/2027 | Res. BCB 587, art. 41-A, § 3º: cobrança híbrida liquidada por Pix depois de paga por boleto. O PSP do recebedor devolve a totalidade, com recursos próprios, em até 24 horas | Seções 4 e 13 |
| A cada nova versão do Manual Operacional do DICT | Fluxos do capítulo 17 e campos | Seções 3, 6, 8 e 12 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| Regulamento do Pix, arts. 41-A a 41-I | Redação da Resolução 559/2026 | 1, 4, 11 e 15 | [prazos](../00-referencias/prazos.md) |
| IN BCB 513 | Redação da IN 743 | 1, 4 e 13 | [prazos](../00-referencias/prazos.md) |
| Manual Operacional do DICT | 8.5 | 3, 6, 7, 8 e 12 | [mensagens e campos](../00-referencias/mensagens-e-campos.md) |
| Manual de Tempos | 7.0 | 4 | [prazos](../00-referencias/prazos.md) |
| Requisitos de Experiência | 7.3 | 4, 5 e 14 | [comunicações](../00-referencias/comunicacoes-ao-cliente.md) |
| Catálogo do SPI | 5.13.2 | 6, 8 e 9 | [mensagens e campos](../00-referencias/mensagens-e-campos.md) |
