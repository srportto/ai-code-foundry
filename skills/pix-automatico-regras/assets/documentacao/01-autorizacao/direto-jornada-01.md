---
fluxo: autorizacao
variante: direto
subfluxos: [jornada-1]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Autorização: direto, jornada 1

## 1. Fluxo e variante

A empresa cria a recorrência e o PSP dela envia um pedido (`pain.009`) ao PSP do cliente. O cliente confere os dados e confirma no app dele. O PSP do cliente responde com `pain.012`, e a recorrência fica confirmada. **Nenhum dinheiro se move aqui.**

A jornada 1 começa **fora do ecossistema Pix**: a empresa sai do próprio sistema, e o cliente só vê o pedido depois que o PSP dele o recebe. Nesta variante, os dois PSPs são diretos. Veja [variantes e cenários](../00-referencias/variantes.md).

## 2. Desenho

### Visão macro

O fluxo todo, com PSPs e liquidantes diferentes: quem participa e como a autorização passa pelo BCB. A jornada 1 é a faixa **1** do caminho das mensagens.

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

A autorização é a faixa **1**, com a jornada 1 como exemplo. As faixas **2** e **4** mostram o cancelamento e a atualização, pela empresa e pelo cliente.

### Cenários de participantes

| Cenário | Existe? | Como fica a autorização |
|---|---|---|
| [1. PSPs e liquidantes diferentes](../03-agendamento/direto.md#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Por `pain.009` e `pain.012`, pela ICOM |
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

Ponto de partida: o diagrama "Jornada 1" de [entidades e fluxos](../01-entidades-e-fluxos.md#jornada-1-aviso-no-app), aqui detalhado com as mensagens e as exceções.

```mermaid
sequenceDiagram
    autonumber
    participant U as Empresa
    participant R as PSP recebedor
    participant I as BCB (ICOM)
    participant P as PSP pagador
    participant C as Cliente
    U->>R: Dados da recorrência
    R->>R: Armazena
    R->>I: pain.009
    I->>P: pain.009
    P->>P: Armazena o pedido
    P->>I: pain.012 (recebido)
    I->>R: pain.012 (recebido)
    P->>C: Pede a autorização
    C->>P: Confirma no app
    P->>I: pain.012 (confirmação)
    I->>R: pain.012 (confirmação)
    R->>U: Autorizado
    P->>C: Confirma a autorização
```

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Cliente responder ao pedido | Até **30 dias**, ou menos se a empresa definir | Cliente | O pedido expira | IN BCB 513, art. 3º |
| Confirmar o recebimento da `pain.009` | **1 minuto** | PSP pagador | O PSP recebedor cancela o pedido (`NRES`) | Manual de Tempos 7.0, 3.1 |
| Responder à autorização | **1 hora** | PSP recebedor | O cliente é avisado de que não deu certo | Manual de Tempos 7.0, 3.2 |
| Responder ao cancelamento (`pain.011`) | **12 horas** | Quem recebe | Vale como cancelado | Manual de Tempos 7.0, 3.3 |

Esta jornada segue as mesmas regras de prazo de todas as jornadas. Veja [prazos](../00-referencias/prazos.md).

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Pedido de autorização | PSP pagador | Após receber a `pain.009` | Empresa, valor, objeto e o que está sendo autorizado | Não | Manual de Fluxos 2.1, 5.1.1.1 |
| Autorização concluída | PSP pagador | Após a confirmação | Que o Pix Automático foi autorizado | Não | Manual de Fluxos 2.1, 5.1.1.1 |
| Autorização não concluída | PSP recebedor | Após o prazo ou a recusa | Que a autorização não deu certo | Não | Manual de Tempos 7.0, 3.2 |
| Pedido vence hoje, sem confirmação | PSP pagador | No dia da expiração do pedido | Alerta de vencimento, empresa, devedor (se for outra pessoa) e objeto | Não | Requisitos de Experiência 7.3, item 6 |
| Pedido excluído pela empresa | PSP pagador | Após a exclusão | Empresa, que foi a pedido dela, e o motivo: erro nos dados ou autorização feita por outro meio | Não | Requisitos de Experiência 7.3, item 55 |

A empresa é avisada pelo PSP dela, pela API Pix ou por arquivo. A lista completa está em [comunicações ao cliente](../00-referencias/comunicacoes-ao-cliente.md).

## 6. Comunicações com o SPI ou fluxo interno

A ICOM só retransmite. Nenhuma mensagem passa pelo SPI, porque não há pagamento.

| Ordem | Mensagem | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | `pain.009` | PSP recebedor | PSP pagador | Primário | `pain.012` (recebido) |
| 2 | `pain.012` (recebido) | PSP pagador | PSP recebedor | Primário | Não há |
| 3 | `pain.012` (autorizado) | PSP pagador | PSP recebedor | Primário | Não há |
| 4 | `pain.012` (confirmação) | PSP pagador | PSP recebedor | Primário | `pain.012` (resposta) |
| 5 | `pain.012` (resposta) | PSP recebedor | PSP pagador | Primário | Não há |

Quando os dois clientes são do mesmo PSP, não há mensagens. O PSP faz tudo nos próprios sistemas.

## 7. Validações

| Validação | Quem faz | Código se falhar |
|---|---|---|
| Conta do pagador existe e é a informada | PSP pagador | `AC01` |
| Conta do pagador não encerrada ou bloqueada | PSP pagador | `AC04` ou `AC06` |
| Conta não é de salário | PSP pagador | `SA01` |
| Agência localizada, se a conta tiver agência | PSP pagador | `AP03` |
| CPF ou CNPJ do pagador confere | Os dois PSPs | `AP02` |
| `idRecorrencia` válido | Os dois PSPs | `AP04` |
| CNPJ da empresa confere | Os dois PSPs | `AP06` |
| Cliente reconhece a empresa | PSP pagador | `AP13` |
| Cliente quer o Pix Automático | PSP pagador | `AP14` |
| O PSP oferece a pessoa jurídica | PSP pagador | `AP15` |
| Confirmação dentro do prazo | PSP recebedor | `AP07` |

Os códigos e a origem de cada um estão em [códigos de erro](../00-referencias/codigos-de-erro.md).

**Regras verificáveis desta seção:** `PXA-AUT-01`, `PXA-AUT-02`, `PXA-AUT-03`, `PXA-AUT-04`, `PXA-AUT-05`, `PXA-CTA-01`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

| Campo | Obrigatório? | Regra | Exemplo | Armadilha |
|---|---|---|---|---|
| `idRecorrencia` | Sim | Começa com `RR` ou `RN` | `RR2222222220270110abcde123456` | Mudar o ID depois da confirmação |
| `tipoFrequencia` | Sim | `WEEK`, `MNTH`, `QURT`, `MIAN` ou `YEAR` | `MNTH` | Usar outro código |
| `dataInicialRecorrencia` | Sim | Abre o primeiro ciclo | `2027-01-15` | Esquecer de checar se o dia existe no mês |
| `dataFinalRecorrencia` | Só com prazo | Sem prazo, não preencher | | Preencher com data genérica |
| `valor` | Só se for fixo | Maior que zero | `100.00` | Preencher com valor variável |
| `pisoValorMaximo` | Não | Menor valor máximo que o cliente pode definir | | Enviar com valor fixo, que é proibido |
| `contaUsuarioPagador` | Sim | Número e agência da conta a debitar | | Enviar o tipo da conta, que não vai nesta mensagem |
| `participanteEmissor` (`pain.012`) | Sim | ISPB do participante **direto** que envia | | Usar o ISPB do indireto |

Os demais campos estão em [mensagens e campos](../00-referencias/mensagens-e-campos.md).

## 9. Tipos de conta

| Lado | Contas aceitas | O que vai na mensagem |
|---|---|---|
| Pagador | Corrente, poupança e pagamento. Salário não | Número e agência, sem o tipo, na `pain.009` e na `pain.012` |
| Recebedor | Empresa (CNPJ) em corrente, poupança ou pagamento | Só CNPJ e PSP |

O PSP do pagador guarda a conta da autorização, porque ela não volta na cobrança. Veja [tipos de conta](../00-referencias/tipos-de-conta.md).

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto (jornada 1) | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|
| Como começa | A empresa envia a recorrência ao PSP dela | Igual ao direto, com os liquidantes no caminho | A empresa envia a recorrência ao PSI, que cria o consentimento | Não há autorização |
| Mensagem de autorização | `pain.009` e `pain.012` | Igual ao direto, pelo liquidante | `POST /recurring-consents` | Não se aplica |
| Confirmação do cliente | No app do PSP pagador | Igual ao direto | No PSP pagador, com redirecionamento | Não se aplica |
| Resposta final | `pain.012` com `CFDB` | Igual ao direto | `AUTHORISED` | Não se aplica |
| Validade | Até 30 dias para responder | Igual ao direto | Definida no consentimento | Não se aplica |

Para as demais jornadas, veja [jornada 2](direto-jornada-02.md), [jornada 3](direto-jornada-03.md) e [jornada 4](direto-jornada-04.md). Para o indireto e o Open Finance, veja [indireto](indireto.md) e [Open Finance](open-finance.md).

## 11. Limites

| Limite | Valor | Quem define | Vale para |
|---|---|---|---|
| Valor máximo por cobrança | Definido na autorização, se for variável | Cliente, com piso da empresa, se houver | Agendamentos futuros |
| Prazo para responder ao pedido | 30 dias, ou menos | Empresa | O pedido |

Os limites de valor e de quantidade estão em [limites](../00-referencias/limites.md).

## 12. Erros e novas tentativas

| Código | Significado | Recusa a autorização? | Tentar de novo? | Como |
|---|---|---|---|---|
| `AC01` | Conta não localizada | Sim | Só com dados corretos | Corrigir a conta e criar nova `pain.009` |
| `AP02` | CPF ou CNPJ do pagador não confere | Sim | Sim | Corrigir e criar nova `pain.009` |
| `AP07` | Confirmação fora do prazo | Sim | Sim | Nova `pain.009` |
| `AP13` | Cliente não reconhece a empresa | Sim | Não | Ele não quer o serviço |
| `AP14` | Cliente não quer o Pix Automático | Sim | Não | Cobrar por outro meio |

Depois de enviada, a `pain.009` não pode ser corrigida. É preciso cancelar e criar outra, com novo `idSolicitacaoRecorrencia`. Veja [novas tentativas](../00-referencias/codigos-de-erro.md).

## 13. Situação final

| Resultado | Status da recorrência (`statusRecorrencia`) | O que cada parte faz |
|---|---|---|
| Enviada, sem resposta | Pendente | O PSP recebedor espera a resposta |
| **Confirmada** | `CFDB` | A recorrência fica ativa, e os agendamentos podem começar |
| Em processamento | `PDNG` | O resultado sai depois, e o cliente é avisado |
| Cancelada | `CCLD` | Os agendamentos pendentes são cancelados. Veja [gestão da autorização](../02-gestao-autorizacao/direto.md) |

## 14. Experiência nos canais

**Exigido pelo BCB:**

- O cliente vê o pedido com os dados da empresa e pode confirmar ou recusar.
- A autorização pode ser cancelada depois. Veja [gestão da autorização](../02-gestao-autorizacao/direto.md).

**A definir pelo PSP:** as telas de atendimento e operação internas. Não achamos regra do BCB para elas.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Interpretação | Depois de um erro, a `pain.009` não é corrigida, e sim cancelada e refeita | Está no Guia de Pix Automático e na API Pix. Vale como regra |
| Dúvida | Sequência exata das mensagens da jornada 1 entre dois PSPs diretos | O Manual de Fluxos traz as etapas, mas a ordem das `pain.012` de confirmação precisa ser conferida com o diagrama |
| A confirmar | Prazo para o cliente responder, quando a empresa define um prazo menor | IN 513, art. 3º, diz "30 dias, ou menos". O prazo mínimo não está na norma |

## 16. Fontes

- **IN BCB 513/2024**, art. 3º: prazo para o cliente responder.
- **Manual de Fluxos do Pix 2.1**, seção 5.1.1.1: sequência da jornada 1.
- **Manual de Tempos do Pix 7.0**, seção 3: prazos de confirmação e resposta.
- **Requisitos Mínimos para a Experiência do Usuário 7.3**, capítulo do Pix Automático, itens 6 e 55.
- **Catálogo do SPI 5.13.2**: `pain.009`, `pain.011` e `pain.012`.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. A data da última conferência está no topo, em `normas_conferidas_em`.

O passo a passo para um novo book, uma nova norma ou manual e mudanças nos desenhos está em [como atualizar a documentação](../00-referencias/como-atualizar.md). Abaixo fica só o que é próprio deste documento.

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| 01/07/2027 | Res. BCB 587, art. 3º, f, do Regulamento: a conta-salário passa a poder **pagar** só Pix Automático. Hoje é recusada com `SA01` | Seções 8 e 10 (tabela "Conta não é de salário") |
| 01/02/2027 | Manual de Fluxos 2.2 | Seções 2, 3 e 6. Pelo histórico, a jornada 1 não muda |
| 01/03/2027 | Requisitos de Experiência 7.4 | Seção 5 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| Book do SPI: `pain.009`, `pain.011` e `pain.012` | 5.13.2 | 6, 7, 8 e 12 | [mensagens e campos](../00-referencias/mensagens-e-campos.md), [códigos](../00-referencias/codigos-de-erro.md), [identificadores](../00-referencias/identificadores.md) e [contas](../00-referencias/tipos-de-conta.md) |
| IN BCB 513 | Redação da IN 743 | 4 e 11 | [prazos](../00-referencias/prazos.md) |
| Manual de Fluxos | 2.1 | 2, 3, 5 e 6 | [variantes](../00-referencias/variantes.md) |
| Manual de Tempos | 7.0 | 4 | [prazos](../00-referencias/prazos.md) |
| Requisitos de Experiência | 7.3 | 5 e 14 | [comunicações](../00-referencias/comunicacoes-ao-cliente.md) |
