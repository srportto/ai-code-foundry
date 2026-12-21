---
titulo: Entidades e fluxos do Pix e do Pix Automático
escrito_em: 2026-12-20
normas_conferidas_em: 2026-12-20
revisar_ate: 2027-02-01
---

# Entidades e fluxos do Pix e do Pix Automático

Mostra quem participa de um Pix, o que cada um faz e como as etapas se encadeiam.

> **Para agents e skills:** este documento segue as normas conferidas em 20/12/2026. Antes de usar, veja a data e a agenda no [README das normas](../00-normas-gerais-vigentes/README.md). Em **01/02/2027** entram em vigor o Manual de Fluxos 2.2 e o split tributário, que afetam este conteúdo.

# Entidades

## Principais

| Entidade | Nome nas normas | O que faz |
|---|---|---|
| Cliente | Usuário pagador | Paga o Pix e autoriza o Pix Automático |
| Empresa | Usuário recebedor | Cobra e recebe. No Pix Automático, precisa ter CNPJ |
| **Devedor** | Devedor | Responde pela dívida. Pode não ser quem paga |
| PSP do pagador | PSP do pagador | Guarda a autorização, agenda e envia a ordem de pagamento |
| PSP do recebedor | PSP do recebedor | Cria a recorrência e as cobranças a pedido da empresa |
| **BCB: ICOM** | Interface de Comunicação do SPI | Transporta as mensagens entre os PSPs |
| BCB: SPI | Sistema de Pagamentos Instantâneos | Transfere o dinheiro entre as Contas PI |
| BCB: DICT | Diretório de Identificadores de Contas Transacionais | Guarda as chaves Pix e apoia a contestação de fraudes |

PSP é o prestador de serviços de pagamento: o banco ou a instituição de pagamento onde está a conta.

**Exemplo de devedor:** um pai autoriza, na conta dele, a mensalidade da faculdade da filha. Ele é o pagador, e ela é a devedora. Nesse caso, a cobrança precisa trazer o nome e o CPF dela.

## Que aparecem só em alguns fluxos

| Entidade | Quando aparece |
|---|---|
| Participante liquidante | Um dos PSPs é participante indireto, sem Conta PI. O liquidante fala com o SPI em nome dele |
| Iniciador de pagamento (PSI) | O cliente paga ou autoriza em outro app, pelo Open Finance |
| Agente de saque e facilitador de saque | Pix Saque e Pix Troco |
| PSPs das contas seguintes | Contestação de fraude, quando o dinheiro já foi para outras contas |
| Receita Federal e Comitê Gestor do IBS | Split tributário, com prazo em 01/02/2027 |
| Provedor de tecnologia (PSTI) | O PSP se conecta à rede do BCB por um terceiro |

## Canais e contas

Não são entidades, mas ajudam a entender os desenhos:

| Item | O que é |
|---|---|
| Conta PI | Conta do PSP no BCB, de onde sai e entra o dinheiro no SPI. Veja [abaixo](#conta-pi) |
| API Pix | Canal entre a empresa e o PSP dela. O arquivo em lote é a alternativa |
| QR Code | O que o pagador lê. Pode trazer um pagamento, uma recorrência ou os dois |

## Conta PI

A Conta Pagamentos Instantâneos (Conta PI) é a conta que o **PSP**, e não o cliente, mantém no Banco Central para liquidar Pix. Quando o pagamento passa pelo SPI, ele tira dinheiro da Conta PI de um PSP e põe na de outro.

**Exemplo:** Ana, do Banco A, paga R$ 100 à loja, do Banco B.

| Conta | Onde fica | O que acontece | Quem movimenta |
|---|---|---|---|
| Conta da Ana | Banco A | − R$ 100 | Banco A |
| **Conta PI do Banco A** | **BCB** | **− R$ 100** | **SPI** |
| **Conta PI do Banco B** | **BCB** | **+ R$ 100** | **SPI** |
| Conta da loja | Banco B | + R$ 100 | Banco B |

As contas da Ana e da loja são chamadas nas normas de **contas transacionais**.

- **Quem tem:** os participantes diretos do SPI, com uma Conta PI cada. O participante indireto usa a do liquidante dele.
- **De onde vem o dinheiro:** dos Pix recebidos e de transferências de outras contas do PSP no BCB, como a Reservas Bancárias, feitas pelo Sistema de Transferência de Reservas (STR). Há também outras fontes, como o redesconto do BCB.
- **Reserva do valor:** ao receber a ordem, o SPI primeiro bloqueia o valor na Conta PI do PSP do pagador. A transferência só ocorre depois do aceite do PSP do recebedor.
- **Se faltar saldo:** a Conta PI não pode ficar negativa. O SPI rejeita a ordem na hora, com o código `AM04`, **mesmo que o cliente tenha dinheiro na conta dele**. A ordem também é rejeitada se levar o saldo abaixo do limite mínimo que o próprio PSP configurou.
- **Rendimento:** o saldo no fechamento diário do STR rende pela Selic, até um limite definido pelo BCB.

Quando o pagamento ocorre [fora do SPI](#pelo-spi-ou-fora-dele), o dinheiro não passa de uma Conta PI para outra.

## Mapa

```mermaid
flowchart TD
    CLI["Cliente<br/>(usuário pagador)"]
    DEV["Devedor"]
    PSI["Iniciador (PSI)"]
    PP["PSP do pagador"]
    PR["PSP do recebedor"]
    EMP["Empresa<br/>(usuário recebedor)"]
    subgraph BCB["Banco Central"]
        DICT["DICT<br/>chaves e fraudes"]
        ICOM["ICOM<br/>mensagens"]
        SPI["SPI<br/>dinheiro, nas Contas PI"]
    end
    DEV -.-|pode ser outra pessoa| CLI
    CLI -->|paga e autoriza| PP
    CLI -.->|Open Finance| PSI
    PSI -.-> PP
    PP <--> ICOM
    PP <--> DICT
    ICOM <--> PR
    ICOM <--> SPI
    DICT <--> PR
    PR <-->|API Pix ou arquivo| EMP
```

As linhas tracejadas são opcionais. O liquidante, quando existe, fica entre o PSP indireto e a ICOM.

# Pelo SPI ou fora dele

O PSP do recebedor pode ser a mesma instituição do pagador ou outra. Isso não cria uma nova entidade: muda o **caminho do dinheiro**.

```mermaid
flowchart TD
    A{"As duas contas estão<br/>no mesmo PSP?"}
    A -- Sim --> B["Fora do SPI:<br/>o PSP ajusta os próprios livros"]
    A -- Não --> C{"Os PSPs têm o mesmo liquidante,<br/>ou um é liquidante do outro?"}
    C -- Sim --> D["Fora do SPI:<br/>o liquidante ajusta os saldos internos"]
    C -- Não --> E["Pelo SPI:<br/>o dinheiro passa entre Contas PI"]
```

| | Pelo SPI | Fora do SPI |
|---|---|---|
| Quem rejeita por tempo esgotado | SPI | Participante que liquida |
| Aviso ao BCB | Não precisa | Enviar `trck.002` |
| Se usar o caminho errado | | O SPI recusa com o código `AG12` |

Se as duas contas estão no **mesmo PSP**, os fluxos do Pix Automático são iguais, mas sem troca de mensagens `pain` e `camt`.

# Fluxos do Pix

Nestes desenhos, os dois PSPs são diferentes e participam diretamente do SPI. ICOM e SPI aparecem juntos, para simplificar.

## Pix com chave ou QR Code

```mermaid
sequenceDiagram
    actor C as Cliente
    participant PP as PSP do pagador
    participant D as BCB: DICT
    participant S as BCB: SPI/ICOM
    participant PR as PSP do recebedor
    actor E as Empresa
    C->>PP: Informa a chave ou lê o QR Code
    opt QR Code dinâmico
        PP->>PR: Busca a cobrança no endereço do QR Code
        PR-->>PP: Dados da cobrança
    end
    PP->>D: Consulta a chave
    D-->>PP: Dados do recebedor
    PP->>C: Mostra recebedor e valor
    C->>PP: Confirma com senha ou biometria
    PP->>PP: Bloqueia o valor na conta
    PP->>S: pacs.008 (ordem de pagamento)
    S->>PR: pacs.008
    PR->>PR: Valida a conta da empresa
    PR->>S: pacs.002 (aceite)
    S->>S: Transfere entre as Contas PI
    par Aviso ao recebedor
        S->>PR: pacs.002 (liquidado)
        PR->>E: Credita e avisa
    and Aviso ao pagador
        S->>PP: pacs.002 (liquidado)
        PP->>C: Debita e avisa
    end
```

- Com dados bancários digitados, não há consulta ao DICT.
- O SPI rejeita a ordem que passar de **40 segundos** no canal primário.

## Devolução

```mermaid
sequenceDiagram
    actor E as Empresa
    participant PR as PSP do recebedor
    participant S as BCB: SPI/ICOM
    participant PP as PSP do pagador
    actor C as Cliente
    E->>PR: Pede a devolução, total ou parcial
    PR->>S: pacs.004 (devolução)
    S->>PP: pacs.004
    PP->>PP: Confere prazo, cliente, valor e conta
    PP->>S: pacs.002 (aceite)
    S->>S: Transfere entre as Contas PI
    S->>PR: pacs.002 (liquidado)
    S->>PP: pacs.002 (liquidado)
    PP->>C: Credita e avisa
```

A devolução é possível por até **90 dias** após o Pix. Para golpe ou fraude, o caminho é o MED, descrito no [Manual do DICT](../00-normas-gerais-vigentes/10-manual-operacional-do-dict/README.md#med-recuperação-de-valores).

# Fluxos do Pix Automático

O cliente autoriza **uma vez**. Depois, cada cobrança é agendada e paga sem nova confirmação.

```mermaid
flowchart LR
    A["1. Autorizar<br/>uma vez"] --> B["2. Agendar<br/>a cada ciclo"]
    B --> C["3. Pagar<br/>na data prevista"]
    C -->|próximo ciclo| B
    A -.-> X["Cancelar"]
    B -.-> X
```

| Etapa | Mensagens | Move dinheiro? | Canal |
|---|---|---|---|
| Autorizar | `pain.009`, `pain.012` | Não | Primário |
| Agendar | `pain.013`, `pain.014` | Não | Secundário |
| Pagar | `pacs.008`, `pacs.002` | **Sim** | Secundário |
| Cancelar | `pain.011`, `pain.012`, `camt.055`, `camt.029` | Não | Primário |

**O Pix Automático não usa chave Pix.** As cobranças levam os dados bancários. O DICT só aparece no pagamento feito junto com a autorização (Jornadas 3 e 4), na contestação de fraude e no ressarcimento por erro do PSP do pagador.

Nos próximos desenhos, a **ICOM** aparece sozinha quando só há troca de mensagens. Quando também há dinheiro, aparece **SPI/ICOM**.

## 1. Autorizar

Há quatro jornadas. Todas terminam com a mesma troca de `pain.012`.

| Jornada | Como começa | Paga na hora? |
|---|---|---|
| 1 | Aviso no app do PSP do pagador | Não |
| 2 | QR Code só com a recorrência | Não |
| 3 | QR Code com cobrança imediata e recorrência | Sim, obrigatório |
| 4 | QR Code com cobrança e recorrência | Paga ou agenda, e a autorização é oferecida depois |

### Jornada 1: aviso no app

```mermaid
sequenceDiagram
    actor E as Empresa
    participant PR as PSP do recebedor
    participant I as BCB: ICOM
    participant PP as PSP do pagador
    actor C as Cliente
    E->>PR: Dados da recorrência
    PR->>I: pain.009 (pedido de autorização)
    I->>PP: pain.009
    PP->>I: pain.012 (pedido recebido)
    I->>PR: pain.012
    PP->>C: Avisa que há autorização pendente
    C->>PP: Confere os dados e autoriza
    PP->>I: pain.012 (autorizado)
    I->>PR: pain.012
    PR->>E: Avisa que foi autorizado
    PR->>I: pain.012 (resposta)
    I->>PP: pain.012
    PP->>C: Autorização concluída
```

- A primeira `pain.012` deve chegar em até **1 minuto**. Sem ela, o PSP do recebedor cancela o pedido.
- A última `pain.012` deve chegar em até **1 hora**. Sem ela, o cliente é avisado de que a autorização não foi concluída.
- Se o cliente recusar, o PSP dele envia `pain.012` com a recusa, e o fluxo termina.

### Jornada 2: QR Code só com a recorrência

```mermaid
sequenceDiagram
    actor E as Empresa
    participant PR as PSP do recebedor
    participant I as BCB: ICOM
    participant PP as PSP do pagador
    actor C as Cliente
    E->>C: Entrega o QR Code, fora do Pix
    C->>PP: Lê o QR Code
    PP->>PR: Busca a recorrência no endereço do QR Code
    PR-->>PP: Dados da recorrência
    PP->>C: Mostra os dados
    C->>PP: Autoriza
    PP->>I: pain.012 (autorizado)
    I->>PR: pain.012
    PR->>E: Avisa que foi autorizado
    PR->>I: pain.012 (resposta)
    I->>PP: pain.012
    PP->>C: Autorização concluída
```

A busca pelo endereço do QR Code é uma chamada direta entre os PSPs. Não passa pela ICOM.

### Jornada 3: pagar e autorizar juntos

```mermaid
sequenceDiagram
    participant PR as PSP do recebedor
    participant S as BCB: SPI/ICOM
    participant D as BCB: DICT
    participant PP as PSP do pagador
    actor C as Cliente
    C->>PP: Lê o QR Code
    PP->>PR: Busca a cobrança e a recorrência
    PR-->>PP: Dados das duas
    PP->>D: Consulta a chave da cobrança
    D-->>PP: Dados do recebedor
    PP->>C: Mostra o pagamento e a recorrência
    C->>PP: Confirma os dois de uma vez
    PP->>S: pacs.008 (Pix comum, canal primário)
    S->>PR: pacs.008
    PR->>S: pacs.002 (aceite)
    S->>S: Transfere entre as Contas PI
    S->>PR: pacs.002 (liquidado)
    S->>PP: pacs.002 (liquidado)
    Note over PR,PP: Só depois da liquidação
    PP->>S: pain.012 (autorizado)
    S->>PR: pain.012
    PR->>S: pain.012 (resposta)
    S->>PP: pain.012
    PP->>C: Pagamento e autorização concluídos
```

Se o pagamento falhar, a autorização também para. No extrato, esse primeiro pagamento aparece como **Pix comum**.

### Jornada 4: pagar e depois receber a oferta

```mermaid
flowchart TD
    A["Cliente lê o QR Code"] --> B["PSP do pagador busca a cobrança e a recorrência"]
    B --> C["Cliente paga ou agenda a cobrança"]
    C --> D{"Pagou ou agendou sem erro?"}
    D -- Não --> E["Fim, sem oferta"]
    D -- Sim --> F{"Os dados da recorrência carregaram?"}
    F -- Não --> G["Fim, só com o pagamento"]
    F -- Sim --> H["PSP do pagador oferece o Pix Automático"]
    H --> I{"Cliente aceita?"}
    I -- Não --> G
    I -- Sim --> J["PSPs trocam as pain.012"]
    J --> K["Próximas cobranças no Pix Automático"]
```

## 2. Agendar cada cobrança

```mermaid
sequenceDiagram
    actor E as Empresa
    participant PR as PSP do recebedor
    participant I as BCB: ICOM
    participant PP as PSP do pagador
    actor C as Cliente
    E->>PR: Envia a cobrança do ciclo
    PR->>PR: Compara com a recorrência
    PR->>I: pain.013 (instrução de pagamento)
    I->>PP: pain.013
    PP->>PP: Compara com a autorização
    alt Cobrança de acordo
        PP->>PP: Agenda o pagamento
        PP->>I: pain.014 (agendado)
        I->>PR: pain.014
        PR->>E: Cobrança agendada
        PP->>C: Avisa valor e data
    else Cobrança fora da autorização
        PP->>I: pain.014 (recusado, com código)
        I->>PR: pain.014
        PR->>E: Cobrança recusada
    end
```

- A `pain.013` é enviada, como regra, de **10 a 2 dias** antes do pagamento.
- O PSP do pagador agenda em até **2 horas**.
- O cliente pode desligar o aviso de agendamento.
- Alguns códigos recusam a cobrança inteira, e outros, só a tentativa. Veja a [lista de códigos](../00-normas-gerais-vigentes/02-manual-de-padroes-para-iniciacao-do-pix/README.md#recusa-da-pain013-cancela-a-cobrança-ou-só-a-tentativa).

## 3. Pagar na data prevista

```mermaid
sequenceDiagram
    actor C as Cliente
    participant PP as PSP do pagador
    participant S as BCB: SPI/ICOM
    participant PR as PSP do recebedor
    actor E as Empresa
    Note over PP: Primeira tentativa entre 0h e 8h
    PP->>PP: Confere saldo e limite
    PP->>S: pacs.008 (ordem de pagamento)
    S->>PR: pacs.008
    PR->>S: pacs.002 (aceite)
    S->>S: Transfere entre as Contas PI
    S->>PR: pacs.002 (liquidado)
    PR->>E: Credita e avisa
    S->>PP: pacs.002 (liquidado)
    PP->>C: Debita e avisa
```

O cliente não precisa confirmar nada nesta etapa.

### Se o pagamento falhar

```mermaid
flowchart TD
    A["Falha no dia do pagamento"] --> B{"A ordem chegou a ir para o SPI?"}
    B -- "Não: faltou saldo ou limite" --> C["PSP do pagador avisa o cliente"]
    C --> D["Tenta de novo no mesmo dia, entre 18h e 21h"]
    D --> E{"Pagou?"}
    E -- Sim --> Z["Pago"]
    E -- Não --> F{"A recorrência permite novas tentativas?"}
    F -- Não --> G["Cliente paga por outro meio"]
    F -- Sim --> H["PSP do recebedor pode enviar nova pain.013:<br/>até 3 dias diferentes, em 7 dias corridos"]
    B -- "Sim: houve erro ou rejeição" --> J["PSP do pagador cancela com camt.055"]
    J --> K["PSP do recebedor confirma com camt.029"]
    K --> L["PSP do recebedor pode enviar nova pain.013,<br/>até as 21h do mesmo dia"]
```

Na segunda situação, o identificador do pagamento (`EndToEndId`) não pode ser reaproveitado. Por isso, é preciso uma nova `pain.013`.

## Cancelar

| O que cancelar | Quem pede | Prazo | Mensagens |
|---|---|---|---|
| Um pagamento agendado | Cliente | Até 23h59 da véspera | `camt.055` e `camt.029` |
| Uma cobrança | Empresa | Chegar ao PSP do pagador até 22h da véspera | `camt.055` e `camt.029` |
| A autorização ou recorrência | Cliente ou empresa | A qualquer momento | `pain.011` e `pain.012` |

```mermaid
sequenceDiagram
    actor C as Cliente
    participant PP as PSP do pagador
    participant I as BCB: ICOM
    participant PR as PSP do recebedor
    actor E as Empresa
    C->>PP: Cancela a autorização
    PP->>I: pain.011 (cancelamento)
    I->>PR: pain.011
    PR->>E: Avisa o cancelamento
    PR->>I: pain.012 (resposta)
    I->>PP: pain.012
    PP->>C: Cancelamento concluído
    loop Cada pagamento já agendado
        PP->>I: camt.055 (cancela o agendamento)
        I->>PR: camt.055
        PR->>I: camt.029 (resposta)
        I->>PP: camt.029
    end
```

- Se quem cancela é a empresa, a `pain.011` sai do PSP do recebedor. Mesmo assim, é o **PSP do pagador** que cancela os agendamentos pendentes.
- Agendamentos do próprio dia não são cancelados. Se o cancelamento pela empresa chegar depois das 22h, o do dia seguinte também é mantido.

# Fontes

| Conteúdo | Fonte |
|---|---|
| Papéis e modalidades de participação | [Resolução BCB 1/2020](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=1), Regulamento, arts. 3º e 23 |
| Conta PI | [Resolução BCB 195/2022](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=195), Regulamento, arts. 2º, 19 a 24-A, 36 e 44 |
| Sequência dos fluxos | [Manual de Fluxos 2.1](../00-normas-gerais-vigentes/03-manual-de-fluxos-do-processo-de-efetivacao-do-pix/README.md), seções 2 a 5 |
| QR Codes, jornadas e ausência de chave | [Manual de Padrões para Iniciação 2.11.0](../00-normas-gerais-vigentes/02-manual-de-padroes-para-iniciacao-do-pix/README.md) |
| Horários e prazos do Pix Automático | [IN BCB 513](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Instru%C3%A7%C3%A3o%20Normativa%20BCB&numero=513) |
| Tempos de resposta e casos fora do SPI | [Manual de Tempos 7.0](../00-normas-gerais-vigentes/09-manual-de-tempos-do-pix/README.md) |
| Mensagens, campos e códigos `AG12` e `AM04` | [Planilhas do SPI 5.13.2](../01-todos-books-spi/v5.13.2/xlsx/) |
| Detalhes das jornadas 3 e 4 | [Guia de implementação 1.2](../02-pix-automatico-notebookLM/02-jornadas-de-autorizacao.md), de 29/05/2025 |

**Interpretação nossa:** o Manual de Fluxos descreve as etapas de pagamento e devolução sem citar o nome de todas as mensagens. Os nomes `pacs.008`, `pacs.004` e `pacs.002` nos desenhos vêm do Catálogo de Serviços.
