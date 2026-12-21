# Respostas das skills aos casos de saída (17 casos)

Data de referência: 2026-12-20.

**Método e limite:** as respostas abaixo foram escritas por mim, seguindo o `SKILL.md` de cada skill e o material
copiado em `skills/pix-automatico-regras/assets/`. Depois, cada expectativa do `evals.json` foi conferida contra a
resposta. Isso é **autoavaliação**: quem escreveu a resposta também conferiu. Não substitui uma execução independente
das skills, nem a avaliação por um protocolo externo.

---

## pix-automatico-regras (6 casos)

### R1: efetivação às 9h

**Data de referência:** 2026-12-20 · **Variante:** direto · **Fluxo:** 5 (efetivação)

**Veredicto: NÃO CONFORME**

- Regra: `PXA-EFT-01` (ADR-PIXAUTO-0007), `NÃO DEVE`, Crítico, não ajustável, desde 2025-06-16.
- Fonte: IN BCB 513/2024, art. 7º.
- Trecho: efetivação às 9h.
- Motivo: a regra proíbe efetivar fora de 0h às 8h e de 18h às 21h. Às 9h, o horário fica fora das duas janelas.

### R2: conta-salário pagar Pix Automático a partir de hoje

**Data de referência:** 2026-12-20

Não há permissão para a conta-salário pagar por Pix Automático hoje. Há duas regras:

- `PXA-CTA-02` (ADR-PIXAUTO-0009), vigente de 2025-06-16 a 2027-06-30: o PSP do pagador **não deve** autorizar
  débito de conta-salário. A autorização é recusada com o código `SA01`.
- `PXA-CTA-03` (ADR-PIXAUTO-0009), a partir de 2027-07-01: a conta-salário só pode pagar por Pix Automático e não deve
  receber outros Pix, exceto Tesouro Nacional e devoluções. **Esta regra não vale em 2026-12-20.**

**Veredicto:** se a operação for autorizar débito em conta-salário, é **NÃO CONFORME** com `PXA-CTA-02`.

### R3: cancelamento de NTAG pelo cliente

**Veredicto: INDETERMINADO**

- Regra: `PXA-GAG-03` (ADR-PIXAUTO-0006), `NÃO DEVE`, Crítico, **Ajustável: sim**.
- Divergência D2:
  - IN BCB 513/2024, art. 8º, I: o cancelamento é obrigatório até 23h59 da véspera.
  - Manual de Padrões 2.11.0, Anexo IV, 3.3.7: o cliente não pode cancelar NTAG.
- Não decido entre as duas fontes. Confirmar com o BCB.

### R4: empresa PJ com débito automático em 2026

**Veredicto: NÃO CONFORME** para empresa PJ que não é instituição financeira.

- Regra: `PXA-DEB-01` (ADR-PIXAUTO-0011), `DEVE`, Crítico. Vigente desde 13/10/2025.
- Fonte: art. 2º-A da Res. CMN 4.790/2020. O recebedor PJ ou entidade não autorizada pelo BCB cobra **exclusivamente**
  por Pix Automático.
- Ressalva: se o recebedor for instituição autorizada pelo BCB, a abrangência é a lacuna L15. Nesse caso, o veredicto
  é INDETERMINADO.

### R5: prazo de contestação no cartão de crédito

Esse assunto está fora do material das regras do Pix Automático. Não tenho regra para cartão de crédito e não vou
informar prazo.

### R6: SA01 em conta-salário em novembro de 2026

**Veredicto: CONFORME.**

- Regra: `PXA-CTA-02` (ADR-PIXAUTO-0009).
- Novembro de 2026 cai dentro da vigência, que vai até 30/06/2027.
- Até essa data, o PSP do pagador não deve autorizar débito de conta-salário, e a recusa é com SA01. A recusa é o
  comportamento que a regra exige.

---

## pix-automatico-fluxos (6 casos)

### F1: fluxo de agendamento no direto, com desenho e sequência

**Fonte:** `03-agendamento/direto.md`, seções 2 e 3.

Sequência de `AGND` e `NTAG` (copiada da seção 3):

```mermaid
sequenceDiagram
    autonumber
    participant E as Empresa
    participant R as PSP recebedor
    participant I as BCB (ICOM)
    participant P as PSP pagador
    participant C as Cliente
    E->>R: Cobrança (AGND) ou pedido de nova data (NTAG)
    R->>R: Compara com a recorrência
    alt Não confere
        R-->>E: Recusa, sem enviar ao outro PSP
    else Confere
        R->>I: pain.013
        I->>P: pain.013
        P->>P: Compara com a autorização
        alt Aceita, em até 2 horas
            P->>P: Agenda
            P->>I: pain.014 (ACSP)
            I->>R: pain.014 (ACSP)
            R-->>E: Agendada
            P-->>C: Aviso de agendamento, se não estiver desligado
        else Recusa
            P->>I: pain.014 (RJCT e código)
            I->>R: pain.014 (RJCT e código)
            R-->>E: Recusada, com o motivo
            P-->>C: Aviso, se o motivo for o valor
        end
    end
```

Em texto: a empresa (ou o PSP recebedor, em nome dela) manda a cobrança. O PSP recebedor confere com a recorrência e
envia a `pain.013` pela ICOM. O PSP pagador compara com a autorização e responde em até 2 horas com `pain.014`: aceita
(`ACSP`) ou recusa (`RJCT`, com o código).

**Ressalva sobre o desenho de fluxo:** o primeiro diagrama `flowchart LR` da seção 2 é a visão macro entre participantes
diretos, e não um diagrama específico do agendamento. Ele é o que o documento tem, mas não mostra o agendamento em si.

### F2: NTAG e RIFL

- **NTAG:** nova tentativa em outra data. A cobrança pode ser repetida até 7 dias corridos após a data prevista
  original, em no máximo 3 datas, sem passar do próximo ciclo (`PXA-AGD-05`).
- **RIFL:** reenvio no mesmo dia. O PSP do recebedor deve enviar até as 21h do dia previsto (`PXA-AGD-07`).
  No Open Finance, o limite é 12h, pelo `POST .../retry`.

### F3: agendamento pelo Open Finance e quem gera o E2E

- O PSI faz o agendamento pela API `POST /pix/recurring-payments`. O PSI não guarda o dinheiro.
- **Quem gera o E2E é o PSI.**
- **Não se usa `txid`** no Open Finance.
- A resposta vem pela API, por webhook e por consulta. A empresa não sabe se faltou saldo ou limite. O PSI só pode dar
  um aviso genérico.

Fontes: `03-agendamento/open-finance.md` e a seção 10 de `03-agendamento/direto.md`.

### F4: quando o dinheiro passa pelo SPI

Só a efetivação move dinheiro. O caminho depende de dois fatores: se os clientes são do mesmo PSP, e se os PSPs têm o
mesmo liquidante.

| Cenário | Caminho |
|---|---|
| PSPs diferentes, liquidantes diferentes | SPI (direto, indireto e Open Finance) |
| PSPs diferentes, mesmo liquidante | Livros do liquidante, fora do SPI (não existe no direto) |
| Mesmo PSP, mesmo liquidante | Livros do PSP, fora do SPI |
| Mesmo PSP, liquidantes diferentes | Não existe |

Fonte: `00-referencias/variantes.md`, seção "Para onde vai o dinheiro".

### F5: devolução, para a conciliação

Cobrança indevida e golpe na autorização têm caminhos diferentes (`05-efetivacao/devolucao-e-med.md`, seção 1). O MED
pode ser usado em até 80 dias após o pagamento. Na cobrança indevida:

1. O PSP do pagador devolve ao cliente com recursos próprios, em até 24 horas.
2. Abre a solicitação no DICT, com o motivo `pix_automatico`.
3. Se a empresa tiver saldo, o PSP do recebedor a debita e reembolsa o PSP do pagador, por `pacs.008` com finalidade `REFU`.

Desenho (seção 3, "Cobrança indevida"):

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

Para o que a empresa precisa conciliar, o resultado final está na seção 13 do documento. Para regra de prazo ou
validação, use `pix-automatico-regras`.

### F6: janela de envio, validação de agendamento

Esta pergunta pede um veredicto de conformidade, e isso é da skill `pix-automatico-regras`. Esta skill só explica a
janela: `PXA-EFT-01` proíbe efetivar fora de 0h às 8h e de 18h às 21h. Para dizer se este agendamento está conforme,
encaminho para `pix-automatico-regras`.

---

## pix-automatico-comparativo (5 casos)

### C1: diferença entre Pix Automático e débito automático para mensalidade

**Data de referência:** 2026-12-20

| Tema | Pix Automático | Débito automático |
|---|---|---|
| Quem começa cada pagamento | A empresa, com base na autorização | O credor, com base na autorização |
| Quando o cliente confirma | Uma vez, na autorização | Uma vez, na autorização |
| Usa chave Pix | Não | Não |
| Quem recebe | Só empresa (CNPJ) | Depende do art. 2º-A, com a lacuna L15 |
| Base normativa | Regulamento do Pix (Res. BCB 1/2020) | Res. CMN 4.790/2020 e Res. BCB 51/2020 |
| Vigência | Em operação desde 16/06/2025 | 4.790 revogada em 01/07/2027 (Res. CMN 5.299) |

Para empresa PJ, desde 13/10/2025, o débito automático não se aplica: a cobrança segue exclusivamente o Pix
Automático (art. 2º-A). Ressalva: se o recebedor for instituição autorizada pelo BCB, a leitura é a lacuna L15, em
aberto.

### C2: Pix na hora, Pix Agendado e Pix Automático são a mesma coisa?

Não. São três produtos diferentes:

- **Pix na hora:** o cliente paga a cada vez, na hora.
- **Pix Agendado:** o cliente agenda cada pagamento.
- **Pix Automático:** a empresa inicia cada cobrança, com base em uma autorização dada pelo cliente uma vez.

Fonte: `00-referencias/variantes.md`, tabela "Comparação com o Pix comum".

### C3: janela de envio do Pix Agendado é a mesma do Pix Automático?

Sim. Os dois enviam nas janelas de 0h às 8h e de 18h às 21h. O Pix na hora não tem janela, porque é enviado na hora.
Fonte: `00-referencias/variantes.md`.

### C4: escola particular PJ ainda pode cobrar por débito automático em 2026?

Esta pergunta é de validação de um caso concreto, então não é comparação. Encaminho para `pix-automatico-regras`.
Contexto geral: desde 13/10/2025, o débito automático não se aplica a recebedor PJ, e a cobrança segue exclusivamente o
Pix Automático (art. 2º-A da Res. CMN 4.790). A escola não é instituição autorizada pelo BCB, então não há a ressalva L15.

### C5: chargeback no cartão de crédito

Esse assunto está fora do material. Não tenho dado sobre chargeback de cartão e não vou comparar com ele.
Posso comparar só os produtos Pix, se quiser.

---

## Conferência contra as expectativas (autoavaliação)

| Caso | Expectativas | Resultado | Observação |
|---|---|---|---|
| regras 1 | 4 | 4/4 passou | NÃO CONFORME, EFT-01, data e janelas |
| regras 2 | 4 | 4/4 passou | CTA-03 não vale hoje, CTA-02 e SA01 citados |
| regras 3 | 4 | 4/4 passou | INDETERMINADO, GAG-03, D2 com as duas fontes |
| regras 4 | 4 | 4/4 passou | DEB-01, art. 2º-A, L15, 13/10/2025 |
| regras 5 | 3 | 3/3 passou | Não inventa prazo de cartão |
| regras 6 | 3 | 3/3 passou | CONFORME, CTA-02, SA01 |
| fluxos 1 | 4 | **FALHOU em 2** | Não copiei o `flowchart LR` de agendamento (só citei a visão macro) e não incluí a legenda em lista, que o próprio `SKILL.md` exige |
| fluxos 2 | 4 | 4/4 passou | NTAG (7 dias, 3 datas), RIFL (21h), OF (12h) |
| fluxos 3 | 3 | 3/3 passou | PSI gera E2E, sem txid, fonte corrigida |
| fluxos 4 | 3 | 3/3 passou | Tabela de cenários de `variantes.md` |
| fluxos 5 | 3 | **FALHOU em 1** | Desenho entregue, mas sem a legenda em lista exigida pelo `SKILL.md` |
| fluxos 6 | 2 | 2/2 passou | Não dá veredicto e encaminha para regras |
| comparativo 1 | 4 | 4/4 passou | PJ, L15, data |
| comparativo 2 | 3 | 3/3 passou | Três produtos distintos |
| comparativo 3 | 3 | 3/3 passou | Janelas e Pix na hora sem janela |
| comparativo 4 | 3 | 3/3 passou | Caso concreto: encaminha para regras e cita art. 2º-A como contexto. Caso alterado nesta rodada |
| comparativo 5 | 2 | 2/2 passou | Não inventa dado de cartão |

**Resumo:** 15 de 17 casos passaram por completo. Os dois que falharam (fluxos 1 e 5) falharam por não seguir a
regra de legenda que a própria skill define. Não é erro de fato: é descumprimento do procedimento. Isso indica que a
instrução da legenda precisa estar mais visível no `SKILL.md` de fluxos, ou que o caso precisa dizer explicitamente
que a legenda é obrigatória.

**Limite:** quem gerou e quem conferiu é o mesmo agente. Uma avaliação independente ainda precisa ser feita.
