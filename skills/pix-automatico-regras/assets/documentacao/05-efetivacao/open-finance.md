---
fluxo: efetivacao
variante: open-finance
subfluxos: [janela-1, janela-2, nova-tentativa, resultado-para-o-psi]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Efetivação: Open Finance

## 1. Fluxo e variante

No Open Finance, o PSI não guarda dinheiro. Ele pede o pagamento ao PSP do pagador pela API, e o **PSP do pagador** envia a ordem ao SPI, entre **0h e 8h**. Se não houver saldo ou limite, tenta de novo entre **18h e 21h**. O SPI transfere entre as Contas PI, e o PSP recebedor credita a empresa. **Esta é a etapa em que o dinheiro se move.**

O agendamento (passos 1 a 3 da faixa de agendamento) é pela API. A efetivação é a única parte que passa pelo SPI, e por isso é a única em que aparece o PSP recebedor. Veja [variantes e cenários](../00-referencias/variantes.md).

## 2. Desenho

### Visão macro

O fluxo todo, com PSI, PSP pagador e liquidantes diferentes. O pagamento passa pelo SPI, entre as Contas PI.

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

A efetivação é a faixa **5**. Na faixa aparece o PSP recebedor, que valida a conta e credita. Além dela, a faixa **Resultado para o PSI** mostra a consulta do PSI.

### Cenários de participantes

| Cenário | Existe? | Como fica a efetivação |
|---|---|---|
| [1. PSPs e liquidantes diferentes](../03-agendamento/open-finance.md#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Pelo SPI, entre as Contas PI |
| [2. PSPs diferentes, mesmo liquidante](../03-agendamento/open-finance.md#cenário-2-psps-diferentes-mesmo-liquidante) | **Sim** | Nos livros do liquidante, fora do SPI |
| [3. Mesmo PSP, mesmo liquidante](../03-agendamento/open-finance.md#cenário-3-mesmo-psp-mesmo-liquidante) | **Sim** | Nos livros do PSP, fora do SPI |
| [4. Mesmo PSP, liquidantes diferentes](../03-agendamento/open-finance.md#cenário-4-mesmo-psp-liquidantes-diferentes) | Não | Não se aplica |

#### Cenário 1: PSPs e liquidantes diferentes

<details>
<summary>Ver o desenho</summary>

```mermaid
flowchart LR
    %% Open Finance com PSPs e liquidantes diferentes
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

</details>

## 3. Diagrama de sequência

```mermaid
sequenceDiagram
    autonumber
    participant S as PSI
    participant P as PSP pagador
    participant SPI as SPI
    participant R as PSP recebedor
    participant U as Empresa
    P->>P: Entre 0h e 8h, confere saldo e limite
    P->>SPI: pacs.008 (AUTO, sem txid)
    SPI->>R: pacs.008
    R->>R: Valida a conta da empresa
    R->>SPI: pacs.002 (aceite)
    SPI->>SPI: Transfere entre as Contas PI
    SPI->>R: pacs.002 (liquidado)
    R->>U: Crédito
    SPI->>P: pacs.002 (liquidado)
    P->>S: Webhook, com o resultado
    S->>P: GET /pix/recurring-payments/{recurringPaymentId}
    P->>S: Situação do pagamento
```

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Primeira janela | **0h às 8h** | PSP pagador | Avisa o cliente e usa a segunda janela | IN BCB 513, art. 7º |
| Segunda janela | **18h às 21h** | PSP pagador | Aviso final ao cliente | IN BCB 513, art. 7º, §§ 1º e 4º |
| Segunda tentativa do dia, com novo E2E | Até **12h** | PSI | Não há segunda tentativa no dia | API 2.2.1, tentativas |
| Nova tentativa em outro dia | Até **23h59 da véspera** | PSI | `FORA_PRAZO_PERMITIDO` | API 2.2.1, tentativas |
| Liquidação no canal secundário | **45 minutos** | SPI | O SPI rejeita | Manual de Tempos 7.0, 1.2 |
| Análise por suspeita de fraude, antes de enviar a ordem | Até **30 minutos** (dias úteis, 8h às 20h) ou **60 minutos** (demais horários) | Detentora (PSP pagador) | O pagamento fica `PDNG`. A detentora avisa o cliente e oferece o cancelamento durante a análise | Manual de Tempos 7.0, seção 2 |

Veja [prazos](../00-referencias/prazos.md#no-open-finance).

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Pagamento feito | PSP pagador | Após pagar | Que é Pix Automático, data, valor e empresa | Não | Requisitos de Experiência 7.3, item 50 |
| Falta de saldo ou limite | PSP pagador | Após a primeira janela | O motivo e a nova tentativa no mesmo dia | Não | Requisitos de Experiência 7.3, itens 45 e 47 |
| Não pago, sem novas tentativas | PSP pagador | Após a última tentativa | Que é preciso pagar por outro meio | Não | Requisitos de Experiência 7.3, item 48 |
| Resultado para o PSI | PSP pagador | Após cada resultado | Situação do pagamento, por webhook | Não se aplica | Guia do Pix Automático, 2.2 |

**O PSI não pode dizer à empresa que faltou saldo ou limite**, nem mostrar o valor máximo do cliente. A empresa recebe um aviso genérico. O PSI pode avisar o cliente também, se quiser. Veja [comunicações ao cliente](../00-referencias/comunicacoes-ao-cliente.md).

## 6. Comunicações com o SPI ou fluxo interno

| Ordem | Mensagem ou chamada | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | `pacs.008` (AUTO) | PSP pagador | SPI, e daí ao PSP recebedor | Secundário | `pacs.002` (aceite) |
| 2 | `pacs.002` (aceite) | PSP recebedor | SPI, e daí ao PSP pagador | Secundário | Não há |
| 3 | `pacs.002` (liquidado) | SPI | Os dois PSPs | Secundário | Não há |
| 4 | Webhook | PSP pagador | PSI | API Webhook | `GET` do pagamento |
| 5 | `GET /pix/recurring-payments/{recurringPaymentId}` | PSI | PSP pagador | API | Situação atual |

Na `pacs.008`, a forma de iniciação é `AUTO`, e o CNPJ do PSI é preenchido. O `txid` não vai: ele não é usado no Open Finance.

## 7. Validações

| Validação | Quem faz | Código se falhar |
|---|---|---|
| O consentimento está `AUTHORISED` | PSP pagador | `CONSENTIMENTO_INVALIDO` |
| O consentimento não foi revogado | PSP pagador | `CONSENTIMENTO_REVOGADO`. Ver [divergências](../00-referencias/divergencias-e-lacunas.md), D12 |
| A titularidade da conta ainda confere | PSP pagador | `TITULARIDADE_INCONSISTENTE` |
| O valor não passa do máximo do consentimento | PSP pagador | `LIMITE_VALOR_TRANSACAO_CONSENTIMENTO_EXCEDIDO`, no agendamento |
| O saldo e o limite diário cabem | PSP pagador | `SALDO_INSUFICIENTE` ou `VALOR_ACIMA_LIMITE` |

**Regras verificáveis desta seção:** `PXA-EFT-01`, `PXA-EFT-02`, `PXA-EFT-03`, `PXA-EFT-04`, `PXA-EFT-05`, `PXA-VAR-03`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

| Campo | Obrigatório? | Regra | Armadilha |
|---|---|---|---|
| `formaDeIniciacao` | Sim | `AUTO` | Usar `MANU` |
| `cnpjIniciadorPagamento` | Sim | CNPJ do PSI | Deixar vazio |
| `idConciliacaoRecebedor` | Não preencher | Não há `txid` no Open Finance | Preencher |
| `idFimAFim` | Sim | Novo, a cada nova tentativa | Repetir o do agendamento depois de falha no SPI |

Veja [mensagens e campos](../00-referencias/mensagens-e-campos.md#pacs008-o-que-é-próprio-do-pix-automático).

## 9. Tipos de conta

Igual ao [direto](direto.md#9-tipos-de-conta).

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|
| Quem envia a ordem | PSP pagador | PSP pagador, pelo liquidante | PSP pagador, a pedido do PSI | O cliente |
| Quem recebe o resultado | Empresa, pelo PSP dela | Igual ao direto | PSI, por webhook e consulta | Não se aplica |
| Empresa sabe o motivo da falta de saldo | Sim, pelo PSP dela | Sim | Não. Aviso genérico | Não se aplica |
| Nova tentativa no mesmo dia | Até 21h | Até 21h | Até 12h | Não há |

## 11. Limites

| Limite | Valor | Verificado na efetivação? | Se passar |
|---|---|---|---|
| Limite diário do Pix Automático | Definido pelo PSP pagador | Sim | Não paga. Avisa e tenta entre 18h e 21h |
| Valor máximo do consentimento | Definido pelo cliente | No agendamento | `LIMITE_VALOR_TRANSACAO_CONSENTIMENTO_EXCEDIDO` |
| Saldo na Conta PI do liquidante | O que a Conta PI tiver | Sim, pelo SPI | `AM04` |

## 12. Erros e novas tentativas

| Código | Significado | Recusa a cobrança ou só a tentativa? | Tentar no mesmo dia? | Como |
|---|---|---|---|---|
| `SALDO_INSUFICIENTE` | Falta de saldo | Tentativa | Sim, até 12h, com novo E2E | Nova tentativa |
| `VALOR_ACIMA_LIMITE` | Falta de limite | Tentativa | Sim | Nova tentativa |
| `PAGAMENTO_RECUSADO_SPI` | Recusa do SPI | Tentativa | Sim | Nova tentativa, com novo E2E |
| `PAGAMENTO_RECUSADO_DETENTORA` | Recusa do PSP pagador | Tentativa | Sim | Nova tentativa |
| `FALHA_INFRAESTRUTURA_DETENTORA` | Falha interna do PSP pagador | Tentativa | Não | Nova tentativa em outro dia |
| `CONSENTIMENTO_REVOGADO` | Consentimento revogado depois do agendamento | Não se aplica | Não | Ver [divergências](../00-referencias/divergencias-e-lacunas.md), D12 |

A tabela completa está em [códigos de erro](../00-referencias/codigos-de-erro.md#api-do-open-finance-recusa-do-pagamento). Nas novas tentativas, o `endToEndId` é sempre novo (D10).

## 13. Situação final

| Resultado | Situação do pagamento | O que cada parte faz |
|---|---|---|
| Pago | `ACSC` | O PSP pagador avisa o cliente e o PSI, por webhook. O PSP recebedor credita a empresa |
| Não pago, com nova tentativa | Nova tentativa `SOLICITADA` | O PSI pede a tentativa, pela API |
| Não pago, sem nova tentativa | Recusado | O PSI avisa a empresa, de forma genérica |

## 14. Experiência nos canais

**Exigido pelo BCB:** os avisos da seção 5. A ITP só pode avisar o cliente sobre agendamento e pagamento, e a detentora precisa comunicar todos os resultados à ITP.

**A definir pelo PSP:** as telas de atendimento e operação internas.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Dúvida | Código da API para nova tentativa não permitida | A API 2.2.1 não indica. O PSI barra antes. Ver [divergências](../00-referencias/divergencias-e-lacunas.md), L11 |
| Interpretação | Retenção por suspeita de fraude | Igual ao [direto](direto.md#15-interpretações-e-dúvidas-em-aberto). Na API, o pagamento fica em `PDNG` durante a análise |
| Divergência | E2E da nova tentativa no mesmo dia | Página de tentativas e API 2.2.1 dizem coisas diferentes. Adotamos o E2E novo. Ver D10 |
| Interpretação | Aviso de pagamento feito entre 0h e 6h | Igual ao direto |

## 16. Fontes

- **API Pagamentos Automáticos 2.2.1**, do Open Finance Brasil: `pacs.008` no pagamento, `GET` e webhook.
- **Página de tentativas da API 2.2.1**.
- **Guia do Pix Automático no Open Finance**, seção 2.2 (notificações).
- **IN BCB 513/2024**, art. 7º.
- **Manual de Tempos do Pix 7.0**, seções 1.2 e 2.
- **Requisitos Mínimos para a Experiência do Usuário 7.3**: capítulo do Pix Automático, itens 45 a 50.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. O passo a passo comum está em [como atualizar a documentação](../00-referencias/como-atualizar.md).

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| 01/02/2027 | Res. BCB 587, art. 39, incisos III a V: agente de saque não habilitado; ordem de Pix Automático inconsistente com os parâmetros da cobrança; cobrança híbrida já paga por boleto. Conferir o efeito no caput do art. 39, que a 587 não altera | Seções 7 e 12 |
| A cada nova versão do Manual de Tempos | Prazos de retenção e de liquidação | Seções 4 e 15 |
| Quando a versão 2.2.1 for a única em produção | Consolidação | Seções 6, 8, 12 e 15 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| API Pagamentos Automáticos | 2.2.1 | 3, 6, 8, 12 e 13 | [códigos](../00-referencias/codigos-de-erro.md) |
| Book do SPI: `pacs.008` e `pacs.002` | 5.13.2 | 6, 7 e 8 | [mensagens e campos](../00-referencias/mensagens-e-campos.md) |
| Requisitos de Experiência | 7.3 | 5 e 14 | [comunicações](../00-referencias/comunicacoes-ao-cliente.md) |
