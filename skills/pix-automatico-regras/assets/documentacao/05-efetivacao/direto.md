---
fluxo: efetivacao
variante: direto
subfluxos: [janela-1, janela-2, nova-tentativa, retencao-por-fraude]
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Efetivação: direto

## 1. Fluxo e variante

No dia previsto, o PSP do pagador envia a ordem de pagamento ao SPI, entre **0h e 8h**. Se não houver saldo ou limite, tenta de novo entre **18h e 21h**. O SPI transfere o valor entre as Contas PI dos dois liquidantes, e o PSP do recebedor credita a empresa. **Esta é a única etapa em que o dinheiro se move.**

Nesta variante, os dois PSPs são diretos. Cada um é o próprio liquidante, e usa a própria Conta PI. Veja [variantes e cenários](../00-referencias/variantes.md).

## 2. Desenho

### Visão macro

O fluxo todo, com PSPs e liquidantes diferentes. O pagamento é a parte que passa pelo SPI e pelas Contas PI.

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

A efetivação é a faixa **5**, no canal secundário, com dinheiro.

### Cenários de participantes

Na efetivação, o cenário decide por onde o dinheiro passa. Os cenários abaixo mostram isso, e ficam logo depois da visão macro.

| Cenário | Existe? | Como fica a efetivação |
|---|---|---|
| [1. PSPs e liquidantes diferentes](../03-agendamento/direto.md#cenário-1-psps-e-liquidantes-diferentes) | **Sim** | Pelo SPI, entre as Contas PI |
| [2. PSPs diferentes, mesmo liquidante](../03-agendamento/direto.md#cenário-2-psps-diferentes-mesmo-liquidante) | Não | Não se aplica |
| [3. Mesmo PSP, mesmo liquidante](../03-agendamento/direto.md#cenário-3-mesmo-psp-mesmo-liquidante) | **Sim** | Nos livros do PSP, fora do SPI |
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

Ponto de partida: o diagrama "3. Pagar na data prevista" de [entidades e fluxos](../01-entidades-e-fluxos.md#3-pagar-na-data-prevista), aqui detalhado com as mensagens e as exceções.

```mermaid
sequenceDiagram
    autonumber
    participant C as Cliente pagador
    participant P as PSP pagador
    participant S as SPI
    participant R as PSP recebedor
    participant U as Empresa
    P->>P: Entre 0h e 8h, confere saldo e limite
    P->>S: pacs.008
    S->>P: Bloqueia o valor na Conta PI do pagador
    S->>R: pacs.008
    R->>R: Valida a conta da empresa
    R->>S: pacs.002 (aceite)
    S->>S: Transfere entre as Contas PI
    S->>R: pacs.002 (liquidado)
    S->>P: pacs.002 (liquidado)
    R->>U: Crédito
    P->>C: Débito e aviso
```

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|
| Primeira janela | **0h às 8h** | PSP pagador | Avisa o cliente e usa a segunda janela | IN BCB 513, art. 7º |
| Segunda janela | **18h às 21h** | PSP pagador | Aviso final ao cliente | IN BCB 513, art. 7º, §§ 1º e 4º |
| Última tentativa do dia | Até **21h** | PSP pagador | Não há mais tentativas no dia | IN BCB 513, art. 7º, § 3º |
| Liquidação no canal secundário | **45 minutos** | SPI | O SPI rejeita | Manual de Tempos 7.0, 1.2 |
| Análise por suspeita de fraude, antes de enviar a ordem | Até **30 minutos** (dias úteis, 8h às 20h) ou **60 minutos** (demais horários) | PSP pagador | O PSP avisa o cliente e oferece o cancelamento durante a análise | Manual de Tempos 7.0, seção 2 |
| Informar ao BCB um pagamento liquidado fora do SPI (`trck.002`) | **30 dias** após a liquidação | PSP pagador | Não definido | Manual de Tempos 7.0, 1.4 |

Veja [prazos](../00-referencias/prazos.md).

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|
| Pagamento feito | PSP pagador | Após pagar. Se a liquidação for entre 0h e 6h, de preferência depois das 6h | Que é Pix Automático, data, valor e empresa | Não | Requisitos de Experiência 7.3, item 50 |
| Falta de saldo, na primeira janela | PSP pagador | Após a primeira janela | O motivo, a nova tentativa no mesmo dia e o horário da última | Não | Requisitos de Experiência 7.3, item 45 |
| Falta de limite, na primeira janela | PSP pagador | Após a primeira janela | O motivo e a opção de pedir aumento | Não | Requisitos de Experiência 7.3, item 47 |
| Não pago no dia, com novas tentativas | PSP pagador | Após a última tentativa do dia | O motivo e as novas tentativas nos próximos dias | Não | Requisitos de Experiência 7.3, item 46 |
| Não pago, sem novas tentativas | PSP pagador | Após a última tentativa | Que é preciso pagar por outro meio | Não | Requisitos de Experiência 7.3, item 48 |
| Falha operacional depois do envio | PSP pagador | Só na última tentativa | A falha e que é preciso pagar por outro meio | Não | Requisitos de Experiência 7.3, item 49 |

A empresa é avisada pelo PSP dela. A regra de não mostrar o motivo de saldo ou limite à empresa está em [comunicações ao cliente](../00-referencias/comunicacoes-ao-cliente.md).

## 6. Comunicações com o SPI ou fluxo interno

| Ordem | Mensagem | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|
| 1 | `pacs.008` | PSP pagador | SPI, e daí ao PSP recebedor | Secundário | `pacs.002` (aceite) |
| 2 | `pacs.002` (aceite) | PSP recebedor | SPI, e daí ao PSP pagador | Secundário | Não há |
| 3 | `pacs.002` (liquidado) | SPI | Os dois PSPs | Secundário | Não há |

O SPI transfere o valor entre as Contas PI dos dois liquidantes. Como os dois PSPs são diretos, cada um é o próprio liquidante.

Quando os dois clientes são do mesmo PSP, a efetivação é interna, e não passa pelo SPI. Veja o [cenário 3](../03-agendamento/direto.md#cenário-3-mesmo-psp-mesmo-liquidante).

## 7. Validações

| Validação | Quem faz | Código se falhar |
|---|---|---|
| A conta do pagador tem saldo | PSP pagador | `AB10`, na tentativa. Ou `AM04` |
| O valor cabe no limite diário | PSP pagador | Não paga. Avisa e tenta de novo |
| A conta do recebedor existe e está ativa | PSP recebedor | `AC03`, `AC06`, `AC07` ou `AC14` |
| A conta da Conta PI tem saldo | SPI | `AM04` |
| A cobrança não foi paga | PSP recebedor | `NIPA` ou `DUPL` |

**Regras verificáveis desta seção:** `PXA-EFT-01`, `PXA-EFT-02`, `PXA-EFT-03`, `PXA-EFT-04`, `PXA-EFT-05`, `PXA-LIM-01`, `PXA-LIM-02`, `PXA-LIM-03`. Ver o [índice das ADRs](../../adrs-pixauto/README.md).

## 8. Preenchimento dos campos

| Campo | Obrigatório? | Regra | Exemplo | Armadilha |
|---|---|---|---|---|
| `formaDeIniciacao` (`pacs.008`) | Sim | `AUTO` | `AUTO` | Usar `MANU` |
| `finalidadeDaTransacao` | Sim | `IPAY`. Não repita `AGND`, `RIFL` ou `NTAG` | `IPAY` | Repetir a finalidade do agendamento |
| `idFimAFim` | Sim | O mesmo do agendamento | `E22222222202705171500abcde123456` | Gerar outro |
| `valor` | Sim | Igual ao da `pain.013` | `100.00` | Mudar o valor |
| `idConciliacaoRecebedor` | Sim | O `txid` da `pain.013` | `CONTRATO87435ciclo202705x1` | Não preencher |

Veja [mensagens e campos](../00-referencias/mensagens-e-campos.md#pacs008-o-que-é-próprio-do-pix-automático).

## 9. Tipos de conta

| Lado | Contas aceitas | O que vai na `pacs.008` |
|---|---|---|
| Pagador | Corrente, poupança e pagamento | Número, agência e tipo |
| Recebedor | Corrente, poupança e pagamento, de empresa (CNPJ) | Número, agência e tipo |

Veja [tipos de conta](../00-referencias/tipos-de-conta.md).

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|
| Quem envia a ordem | PSP pagador | PSP pagador, pelo liquidante | O PSI pede, e o PSP pagador envia | O cliente |
| Liquidante | Cada PSP é o próprio | Liquidante de cada PSP | O PSP recebedor, e não o PSI | Não se aplica |
| Dinheiro entre os liquidantes | Pelo SPI | Pelo SPI | Pelo SPI | Pelo SPI |
| Nova tentativa no mesmo dia | Até 21h | Até 21h | Até 12h | Não há |

## 11. Limites

| Limite | Valor | Verificado na efetivação? | Se passar |
|---|---|---|---|
| Limite diário do Pix Automático | Definido pelo PSP pagador | Sim | Não paga. Avisa e tenta entre 18h e 21h |
| Saldo na conta do cliente | O que o cliente tiver | Sim | Não paga. Avisa e tenta de novo |
| Saldo na Conta PI do liquidante | O que a Conta PI tiver | Sim, pelo SPI | `AM04`. O SPI recusa |

Veja [limites](../00-referencias/limites.md).

## 12. Erros e novas tentativas

| Código | Significado | Recusa a cobrança ou só a tentativa? | Tentar no mesmo dia? | Como |
|---|---|---|---|---|
| `AB10` | Erro no PSP pagador | Tentativa | Sim | Nova tentativa até 21h |
| `AM04` | Falta de saldo na Conta PI | Tentativa | Sim, se a Conta PI for recomposta | Nova tentativa até 21h |
| `AC06` | Conta bloqueada | Tentativa | Só se for desbloqueada | A empresa fala com o cliente |
| `DUPL` | Pagamento repetido | Tentativa | Não | Conferir a situação, sem cobrar de novo |
| `NIPA` | Cobrança já paga | Tentativa | Não | Conferir a situação |

Veja [códigos de erro](../00-referencias/codigos-de-erro.md).

## 13. Situação final

| Resultado | Cobrança (`cobr`) | Tentativa | O que cada parte faz |
|---|---|---|---|
| **Pago** | `CONCLUIDA` | Paga | O PSP pagador avisa o cliente. O PSP recebedor credita a empresa |
| Não pago, com nova tentativa | `ATIVA` | `REJEITADA` | Nova tentativa no mesmo dia ou em outro |
| Não pago, sem nova tentativa | `EXPIRADA` | `EXPIRADA` | A empresa cobra por outro meio |

### Fechamento da janela

| Momento | O que acontece |
|---|---|
| Pago na primeira janela | Avisa o cliente. Não há segunda janela |
| Não pago às 8h | Avisa o cliente, e tenta entre 18h e 21h |
| Não pago às 21h | Aviso final, e nova tentativa em outro dia, se a autorização permitir |

## 14. Experiência nos canais

**Exigido pelo BCB:** os avisos da tabela da seção 5. Eles não podem ser desligados.

**A definir pelo PSP:** as telas de atendimento e operação internas. Não achamos regra do BCB para elas.

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|
| Interpretação | Retenção por suspeita de fraude | O Manual de Tempos 7.0, seção 2, permite reter a ordem por até 30 minutos (dias úteis, 8h às 20h) ou 60 minutos (demais horários), com aviso ao cliente e opção de cancelamento. O texto fala de ordens "enviadas pelo usuário pagador". Entendemos que vale também para o Pix Automático, porque a API do Open Finance tem o status `PDNG` (retida para análise). Ver [divergências e lacunas](../00-referencias/divergencias-e-lacunas.md), L3 |
| Dúvida | Retenção que passa das 8h ou das 21h | As fontes não dizem se a análise pode levar o pagamento para fora da janela. Recomendação: começar a análise cedo, para caber na janela |
| Interpretação | Aviso de pagamento feito entre 0h e 6h | O item 50 pede o envio **de preferência** depois das 6h. Não proíbe o envio antes |

## 16. Fontes

- **IN BCB 513/2024**, art. 7º: janelas, tentativas e aviso.
- **Requisitos Mínimos para a Experiência do Usuário 7.3**: capítulo do Pix Automático, itens 45 a 50.
- **Manual de Tempos do Pix 7.0**, seções 1.2 (45 minutos), 1.4 (`trck.002`) e 2 (retenção por suspeita de fraude).
- **Catálogo do SPI 5.13.2**: `pacs.008` e `pacs.002`.
- **Manual de Fluxos do Pix 2.1**, seção 3.1.1.

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. O passo a passo comum está em [como atualizar a documentação](../00-referencias/como-atualizar.md).

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|
| 01/02/2027 | Res. BCB 587, art. 39, incisos III a V: agente de saque não habilitado; ordem de Pix Automático inconsistente com os parâmetros da cobrança; cobrança híbrida já paga por boleto. Conferir o efeito no caput do art. 39, que a 587 não altera | Seções 7 e 12 |
| 01/07/2027 | Conta-salário pagadora de Pix Automático (Res. BCB 587, art. 3º, f) | Seção 9 |
| A cada nova versão do Manual de Tempos | Prazos de retenção e de liquidação | Seções 4 e 15 |
| 01/02/2027 | Manual de Fluxos 2.2 | Seções 2, 3 e 6 |

### O que rever, conforme a fonte que mudou

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
| Book do SPI: `pacs.008` e `pacs.002` | 5.13.2 | 6, 7, 8 e 12 | [mensagens e campos](../00-referencias/mensagens-e-campos.md) e [códigos](../00-referencias/codigos-de-erro.md) |
| IN BCB 513 | Redação da IN 743 | 4, 5, 12 e 15 | [prazos](../00-referencias/prazos.md) e [limites](../00-referencias/limites.md) |
| Requisitos de Experiência | 7.3 | 5 e 14 | [comunicações](../00-referencias/comunicacoes-ao-cliente.md) |
| Manual de Tempos | 7.0 | 4 | [prazos](../00-referencias/prazos.md) |
