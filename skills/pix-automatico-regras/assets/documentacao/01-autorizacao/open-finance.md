---
fluxo: autorizacao
variante: open-finance
subfluxos: [consentimento, com-redirecionamento, sem-redirecionamento]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Autorização: Open Finance

## 1. Fluxo e variante

No Open Finance, a autorização é um **consentimento**, criado pelo iniciador (PSI) pela API. O cliente confirma no PSP dele, que é quem guarda a conta. O consentimento fica `AUTHORISED` depois da confirmação. Não há `pain.009` nem `pain.012`. **Nenhum dinheiro se move aqui.**

O BCB numera só as jornadas 1 a 4. A autorização pelo Open Finance é o que o prompt chama de "jornada 5", nome interno deste projeto. O consentimento faz o papel das jornadas 1 a 4.

## 2. Desenho

### Visão macro

O fluxo todo, com PSI e PSP pagador. O consentimento passa pela API, e não pelo SPI.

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

A autorização é a faixa **1**: o consentimento, pela API.

### Cenários de participantes

| Cenário | Existe? | Como fica a autorização |
|---|---|---|
| [0. Consentimento](#cenário-0-consentimento) | **Sim** | É o próprio fluxo deste documento |
| [1. PSPs e liquidantes diferentes](../03-agendamento/open-finance.md#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Pela API |
| [2. PSPs diferentes, mesmo liquidante](../03-agendamento/open-finance.md#cenário-2-psps-diferentes-mesmo-liquidante) | **Sim** | Pela API |
| [3. Mesmo PSP, mesmo liquidante](../03-agendamento/open-finance.md#cenário-3-mesmo-psp-mesmo-liquidante) | **Sim** | Pela API |
| [4. Mesmo PSP, liquidantes diferentes](../03-agendamento/open-finance.md#cenário-4-mesmo-psp-liquidantes-diferentes) | Não | Não se aplica |

#### Cenário 0: consentimento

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

## 3. Diagrama de sequência

### Com redirecionamento

```mermaid
sequenceDiagram
    autonumber
    participant E as Empresa
    participant S as PSI
    participant P as PSP pagador
    participant C as Cliente
    E->>S: Dados da recorrência
    S->>P: POST /recurring-consents
    P->>S: Endereço para autorizar
    S->>C: Leva o cliente ao PSP pagador
    C->>P: Autentica-se e autoriza
    S->>P: GET /recurring-consents/{recurringConsentId}
    P->>S: AUTHORISED
    S->>E: Autorizado
```

### Sem redirecionamento

Descrito no Guia do Pix Automático para o piloto de jornada sem redirecionamento. O cliente confirma sem sair do app do PSI. Os passos da API ainda estão em conferência, e a sequência não está detalhada aqui. Veja [seção 15](#15-interpretações-e-dúvidas-em-aberto).

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Cliente confirmar o consentimento | Até **30 dias**, ou menos se a empresa definir | Cliente | O consentimento expira | IN BCB 513, art. 3º |
| Consentimento precisa estar `AUTHORISED` | Antes do primeiro agendamento | PSI | Sem consentimento, não há agendamento | Guia do Pix Automático, 3.1 |

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Pedido de autorização | PSP pagador | Ao receber o consentimento | Empresa, valor máximo e o que está sendo autorizado | Não | Guia do Pix Automático, 2.2 |
| Autorização concluída | PSP pagador | Após a confirmação | Que o consentimento foi autorizado | Não | Guia do Pix Automático, 2.2 |
| Autorização revogada | PSI ou PSP pagador | Após a revogação | Que a autorização foi cancelada | Não | Guia do Pix Automático, 2.2 |

As notificações sobre o consentimento são obrigatórias para a ITP, e não podem ser desligadas pelo cliente. Veja [comunicações ao cliente](../00-referencias/comunicacoes-ao-cliente.md).

## 6. Comunicações com o SPI ou fluxo interno

| Ordem | Chamada | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | `POST /recurring-consents` | PSI | PSP pagador | API | Endereço para autorizar |
| 2 | `GET /recurring-consents/{recurringConsentId}` | PSI | PSP pagador | API | Situação do consentimento |
| 3 | Webhook de mudança de status | PSP pagador | PSI | API Webhook | Consulta do consentimento |

Não há `pain`, `camt` nem `pacs` nesta variante. O SPI só participa no pagamento.

## 7. Validações

| Validação | Quem faz | Código se falhar |
|---|---|---|
| Consentimento de Pix Automático | PSP pagador | Recusa na criação |
| Dados do recebedor, do devedor e do valor máximo | PSP pagador | Recusa na criação |
| Cliente autentica e autoriza | PSP pagador | Consentimento não autorizado |

**Regras verificáveis desta seção:** `PXA-VAR-03`, `PXA-COM-04`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

| Campo | Obrigatório? | Regra | Armadilha |
|---|---|---|---|
| `recurringConfiguration.automatic` | Sim | Define o consentimento como Pix Automático | Usar `fixedAmount` e `maximumVariableAmount` juntos |
| `maximumVariableAmount` | Só em valor variável | Valor máximo por cobrança | Não enviar: vira "indeterminado" |
| `expirationDateTime` | Não | Validade do consentimento. Se não enviada, a validade é indeterminada | Enviar uma data no passado |
| `creditors` | Sim | Dados do recebedor, com CNPJ | Usar CPF, que é proibido no Pix Automático |

As regras completas estão na especificação da API Pagamentos Automáticos 2.2.1, em [identificadores](../00-referencias/identificadores.md).

## 9. Tipos de conta

Igual ao [direto](direto-jornada-01.md#9-tipos-de-conta). A conta do pagador é a que o cliente autoriza no PSP dele.

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|
| Autorização | `pain.009` e `pain.012` | Igual ao direto, pelo liquidante | `POST /recurring-consents` | Não há |
| Confirmação | No app do PSP pagador | Igual ao direto | No PSP pagador, com ou sem redirecionamento | Não se aplica |
| Resposta final | `pain.012` com `CFDB` | Igual ao direto | `AUTHORISED` | Não se aplica |
| Quem guarda o dinheiro | PSP | PSP | O PSI não guarda | PSP |

## 11. Limites

| Limite | Valor | Quem define | Vale para |
|---|---|---|---|
| Valor máximo por cobrança | Definido no consentimento | Cliente, com piso da empresa | Agendamentos futuros |
| Validade | Definida no consentimento, ou indeterminada | Empresa e cliente | Todo o consentimento |

## 12. Erros e novas tentativas

| Código | Significado | Recusa a autorização? | Tentar de novo? | Como |
|---|---|---|---|---|
| `CONSENTIMENTO_INVALIDO` | Consentimento encerrado | Sim | Não | Criar outro consentimento |
| `PARAMETRO_INVALIDO` | Campo com formato errado | Sim | Sim | Corrigir e criar de novo |
| `PARAMETRO_NAO_INFORMADO` | Campo obrigatório ausente | Sim | Sim | Preencher e criar de novo |
| `CONSENTIMENTO_PENDENTE_AUTORIZACAO` | Cliente ainda não confirmou | Não se aplica | Só depois da confirmação | Esperar |

Os demais códigos estão em [códigos de erro](../00-referencias/codigos-de-erro.md#api-do-open-finance-recusa-do-pagamento).

## 13. Situação final

| Resultado | Situação do consentimento | O que cada parte faz |
|---|---|---|
| Autorizado | `AUTHORISED` | O PSI pode agendar |
| Recusado pelo cliente | `REJECTED` | O PSI cria outro consentimento, se a empresa quiser |
| Revogado | `REVOKED` | Os agendamentos seguem as regras da [gestão da autorização](../02-gestao-autorizacao/open-finance.md) |

## 14. Experiência nos canais

**Exigido pelo BCB:** o cliente confirma no PSP dele, com o valor máximo e a validade. Pode alterar ou cancelar depois.

**A definir pelo PSP:** as telas de atendimento e operação internas.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Dúvida | Passos completos da jornada sem redirecionamento | O Guia e a API 2.2.1 não detalham a sequência. Descrever só o que está confirmado |
| Dúvida | Versão da API em produção | A 2.2.1 está em 70 instituições do Diretório. Confirmar de novo a cada revisão. Ver [divergências e lacunas](../00-referencias/divergencias-e-lacunas.md), L4 |
| Interpretação | "Jornada 5" é nome interno deste projeto | O BCB numera as jornadas 1 a 4. Veja [seção 1](#1-fluxo-e-variante) |

## 16. Fontes

- **API Pagamentos Automáticos 2.2.1**, do Open Finance Brasil: `POST /recurring-consents`, `GET /recurring-consents/{recurringConsentId}` e webhook.
- **Guia do Pix Automático no Open Finance**, seção 2.2 (notificações) e 3.1.
- **IN BCB 513/2024**, art. 3º.
- **Manual de Fluxos do Pix 2.1**, seção 3.1.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. O passo a passo comum está em [como atualizar a documentação](../00-referencias/como-atualizar.md).

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| Quando a versão 2.2.1 for a única em produção | Consolidação | Seções 8, 12 e 15 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| API Pagamentos Automáticos | 2.2.1 | 3, 6, 8, 12 e 13 | [códigos](../00-referencias/codigos-de-erro.md) e [identificadores](../00-referencias/identificadores.md) |
| Guia do Pix Automático no Open Finance | API 2.1 e anteriores | 3, 5 e 15 | [comunicações](../00-referencias/comunicacoes-ao-cliente.md) |
