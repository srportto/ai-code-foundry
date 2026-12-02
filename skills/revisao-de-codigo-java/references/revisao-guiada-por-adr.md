# Revisão guiada por ADR

Leia este arquivo antes de revisar em qualquer modo. Ele define as **fontes de regra** (ADRs do projeto e ADRs de time embutidas), a precedência, como citar, a seção "Conformidade com ADRs", o gate de PR e quando recomendar uma ADR nova.

## Sumário

1. Fontes de regra e precedência
2. Descobrir as ADRs do projeto
3. ADRs de time (embutidas)
4. Mapa prefixo → ADR de time
5. Matriz diff → ADR e filtro de tecnologia
6. Conflito, ajuste e citação
7. Seção "Conformidade com ADRs" e gate de PR
8. Decisão arquitetural sem ADR
9. Veredicto

## 1. Fontes de regra e precedência

| Ordem | Fonte | Como citar |
|---|---|---|
| 1 | ADR **do projeto** com `Status: Aceita` (pasta de ADRs do projeto alvo) | `ID (ADR-NNNN)` |
| 2 | ADR **de time** com `Status: Aceita`, embutida em `assets/adrs-time/` desta skill | `ID (ADR-TIME-NNNN)` |
| 3 | Registro de regras (`checklist-*.md`): default do foundry | `ID` (sem ADR) |

Vale a fonte de menor número da tabela, desde que respeite `Ajustável` (seção 6). As ADRs de time são o padrão do time para **todo** projeto: não dependem de existir uma pasta de ADRs no projeto alvo.

## 2. Descobrir as ADRs do projeto

Liste, nesta ordem, todas as pastas que existirem: `docs/ADRs/`, `docs/ADrsTeam/`, `docs/adr/`, `adr/`, `docs/architecture/decisions/`.

1. Leia o índice (`README.md`). Sem índice, liste `NNNN-*.md` e leia o cabeçalho (`Status`, `Tipo`).
2. Considere só `Status: Aceita`. `Proposta` serve de contexto (nunca de regra); `Substituída por ADR-XXXX` → siga a substituta; `Descontinuada` → ignore.
3. `Tipo: padrão` → "Regras verificáveis" e "Ajustes do projeto". `Tipo: decisão` → "Decisão", "Proteção e falhas" e "Gatilhos de revisão".
4. Pasta `docs/ADrsTeam/` **do projeto** (cópia local das ADRs de time) vale como ADR de time; se divergir da embutida, a do projeto prevalece e a divergência é um achado **Importante** ("ADR de time desatualizada").
5. Nenhuma pasta no projeto: use as ADRs de time embutidas e o registro, e diga isso no relatório.

## 3. ADRs de time (embutidas)

`assets/adrs-time/` contém as 16 ADRs de padrão do time, o índice (`README.md`) e o `checklist-pr.md`. Leia primeiro o `README.md` (regras de uso). Cada ADR traz ID, resumo, nível, severidade e `Ajustável`; a definição completa (como detectar, o que não é violação, prova) está nos `checklist-*.md` de origem desta skill.

## 4. Mapa prefixo → ADR de time

| Prefixo | ADR | Assunto | Prefixo | ADR | Assunto |
|---|---|---|---|---|---|
| `QCJ` | ADR-TIME-0001 | Qualidade de código | `JVM` | ADR-TIME-0009 | Runtime JVM em container |
| `CFG` | ADR-TIME-0002 | Configuração e segredos | `DAD` | ADR-TIME-0010 | Dados |
| `EST` | ADR-TIME-0003 | Estrutura central | `AWS` | ADR-TIME-0011 | AWS |
| `ERR` | ADR-TIME-0004 | Erro nas bordas | `OBS` | ADR-TIME-0012 | Observabilidade |
| `MSG` | ADR-TIME-0005 | Mensageria | `SEG` | ADR-TIME-0013 | Segurança |
| `CCH` | ADR-TIME-0006 | Cache | `TST` | ADR-TIME-0014 | Testes |
| `RES` | ADR-TIME-0007 | Resiliência | `CRG` | ADR-TIME-0015 | Carga e performance |
| `CON` | ADR-TIME-0008 | Concorrência | `CUS` | ADR-TIME-0016 | Redução de custo |

## 5. Matriz diff → ADR e filtro de tecnologia

Antes de passar os grupos do checklist, monte a matriz do que o diff toca (use o mapa da seção 4):

| O diff toca | Prefixos a consultar |
|---|---|
| Qualquer `.java` | `QCJ`, `ERR`, `EST`, `OBS` (logs), `SEG` |
| Fila, listener, producer, DLQ, SNS | `MSG`, `ERR-MSG`, `RES` |
| Controller, DTO, contrato HTTP | `ERR`, `EST-DTO`, `RES-PAG`, `SEG` |
| Entidade, repositório, migration, DynamoDB | `DAD`, `EST-TRX` |
| Cache | `CCH` |
| Executor, thread, semáforo, virtual thread | `CON`, `RES` |
| Dockerfile, manifest K8s | `JVM`, `AWS` (se houver LB/IAM), `CUS` |
| IaC AWS | `AWS`, `CUS`, `SEG` |
| Configuração, segredos, profiles | `CFG`, `SEG-SEC` |
| Testes, pipeline, plano de carga | `TST`, `CRG` |
| Métricas, tracing, alertas | `OBS` |

**Filtro de tecnologia:** regra de tecnologia que o projeto não usa (ex.: `MSG-SQS-*` sem SQS, `DAD-DDB-*` sem DynamoDB, `AWS-*`/`CUS-*` fora da AWS) **não se aplica** e não vira achado nem linha do gate. Use `adr-padroes-java/references/deteccao-stack.md` para detectar a stack.

## 6. Conflito, ajuste e citação

| Situação | Tratamento |
|---|---|
| ADR do projeto e ADR de time concordam | Cite a de menor ordem (projeto). |
| ADR do projeto **ajusta** regra `Ajustável: sim` da ADR de time | Aplique o ajuste; cite "ajustado pela ADR-NNNN". |
| ADR do projeto ajusta regra `Ajustável: não` | Ignore o ajuste, aplique a severidade do time e reporte a ADR do projeto como achado **Importante** de inconsistência. |
| Código contradiz ADR `Aceita` sem regra com ID (decisão) | **Importante** com citação da ADR e do trecho violado. |
| Código segue ADR `Substituída` | **Importante**: cite a substituta. |
| Duas ADRs aceitas do mesmo nível se contradizem | **Importante** apontando as duas; não escolha uma em silêncio. |
| Código atende o checklist mas um "Gatilho de revisão" já foi atingido | **Importante**: a ADR precisa ser reaberta. |
| Severidade condicional (ex.: `AWS-ENC-01` "Crítico com dado sensível") | Use a mais alta quando a condição estiver evidente no diff; senão, a base e registre a dúvida. |

Citação: `Severidade · ID (ADR-TIME-NNNN) · arquivo:linha` para ADR de time e `ID (ADR-NNNN)` para ADR do projeto — nunca `ADR-NNNN` sem namespace para ADR de time.

## 7. Seção "Conformidade com ADRs" e gate de PR

Todo relatório traz a seção "Conformidade com ADRs": liste as ADRs cujos prefixos a matriz marcou como tocados (✅ cumprida · ❌ violada · ⚙️ ajustada). Prefixos aplicáveis ao projeto que o diff não alterou ficam fora (ou ➖, se valer a menção). Sem nenhuma ADR e sem regra aplicável, omita a seção.

**Gate de PR:** copie para o relatório, na seção "Gate de PR (ADR de time)", só as linhas de `assets/adrs-time/checklist-pr.md` cujo prefixo foi tocado e que se aplicam à stack; marque ✅/❌. Regra de tecnologia ausente não entra.

- `tempestivo`: o gate é informativo (aponta as linhas ❌).
- `auditoria`: linha ❌ é achado **Crítico** (DEVE/NÃO DEVE) e reprova o veredicto.

## 8. Decisão arquitetural sem ADR

Se o diff introduz decisão difícil de reverter e **nenhuma ADR a cobre**, registre achado **Importante** "decisão sem ADR" e recomende registrá-la (agent `arquiteto-sistemas`, variante `design`, template de `adr-padroes-java`). Sinais:

- Nova tecnologia ou dependência de infraestrutura (broker, banco, cache, provedor de nuvem).
- Mudança de estilo de consistência (síncrono → assíncrono, outbox, saga) ou de contrato público (versão de API).
- Novo limite de proteção global (timeout, retry, bulkhead, rate limit) sem registro.
- Quebra de uma regra por "exceção deliberada" explicada só no PR (peça uma ADR de ajuste do projeto, se a regra for `Ajustável: sim`).

Não exija ADR para refactoring local, correção de bug ou escolha de biblioteca utilitária reversível.

## 9. Veredicto

IDs e ADRs **não** alteram os critérios do modo `auditoria`: APROVADO / REPROVADO (1+ Crítico, inclusive linha ❌ do gate) / PENDENTE (evidência ausente, citando `TST-EVD-01`).
