# Revisão guiada por ADR

Leia este arquivo antes de revisar em qualquer modo, quando o projeto alvo tiver (ou deveria ter) ADRs. Ele define como descobrir as ADRs, qual vale quando há conflito, como o achado as cita e quando recomendar uma ADR nova.

## 1. Descobrir as ADRs do projeto alvo

Procure, nesta ordem, e use a primeira pasta que existir: `docs/ADRs/`, `docs/adr/`, `adr/`, `docs/architecture/decisions/`. Se existir também `docs/ADrsTeam/` (padrões do time), leia-a **junto**: são ADRs de padrão do time e valem quando `Aceita`.

1. Leia o índice (`README.md`). Sem índice, liste os arquivos `NNNN-*.md` e leia o cabeçalho (`Status`, `Tipo`).
2. Considere só ADRs com `Status: Aceita`. Ignore `Proposta` (cite como contexto, nunca como regra),
   `Substituída por ADR-XXXX` (siga a substituta) e `Descontinuada`.
3. Para ADR `Tipo: padrão`, leia "Regras verificáveis" e "Ajustes do projeto". Para `Tipo: decisão`, leia
   "Decisão", "Proteção e falhas" e "Gatilhos de revisão".
4. Sem pasta de ADRs: aplique os defaults do foundry (tabelas dos `checklist-*.md`) e diga isso no relatório.

## 2. Matriz diff → ADR aplicável

Antes de passar os grupos do checklist, monte a matriz do que o diff toca:

| O diff toca | ADR/regras a consultar |
|---|---|
| Fila, listener, producer, DLQ | ADR de mensageria (`MSG-*`, `ERR-MSG-*`) e de erro |
| Controller, DTO, contrato | ADR de contrato HTTP/erro (`ERR-HTTP-*`) |
| Entidade, repositório, migration | ADR de dados (`DAD-*`) |
| Dockerfile, manifests, IaC | ADR de runtime/cloud (`JVM-*`, `AWS-*`, `CUS-*`) |
| Configuração, segredos | ADR de configuração (`CFG-*`) |
| Novo componente, tecnologia, dependência relevante | ADR de decisão correspondente — ou nenhuma (ver seção 5) |

Use `adr-padroes-java/references/deteccao-stack.md` para mapear tecnologia → assunto → prefixo.

## 3. Precedência e conflito

| Situação | Tratamento |
|---|---|
| Regra do foundry e ADR do projeto concordam | Cite `ID (ADR-NNNN)`. |
| ADR ajusta regra `Ajustável: sim` | Aplique o ajuste; cite "ajustado pela ADR-NNNN". |
| ADR ajusta regra `Ajustável: não` | Ignore o ajuste, aplique a severidade do foundry e reporte a ADR como achado **Importante** de inconsistência. |
| Código contradiz ADR `Aceita` (decisão ou padrão) | Achado com a severidade da regra; sem regra, **Importante** com a citação da ADR e do trecho violado. |
| Código segue ADR `Substituída` | Achado **Importante**: cite a ADR substituta. |
| Duas ADRs aceitas se contradizem | Achado **Importante** apontando as duas; não escolha uma em silêncio. |
| Código atende o checklist mas viola "Gatilho de revisão" já atingido | Achado **Importante**: a ADR precisa ser reaberta. |

Os IDs e as ADRs **não** alteram o veredicto da `auditoria`: APROVADO / REPROVADO (1+ Crítico) / PENDENTE
(evidência ausente, citando `TST-EVD-01`).

## 4. Seção "Conformidade com ADRs" no relatório

Todo relatório de revisão traz esta seção (omita só se não existir nenhuma ADR e o diff não exigir uma):

| ADR | Regras/decisão tocadas | Resultado | Observação |
|---|---|---|---|
| ADR-0012 (padrão mensageria) | `MSG-SQS-01`, `MSG-ACK-01` | ❌ violada | `infra/sqs.tf:12` sem `redrive_policy` |
| ADR-0003 (decisão: Postgres + outbox) | decisão | ✅ cumprida | |
| ADR-0007 (padrão dados) | `DAD-DDB-02` | ⚙️ ajustada | ajuste da ADR aceito (`Ajustável: sim`) |

Resultado ∈ ✅ cumprida · ❌ violada · ⚙️ ajustada · ➖ não tocada. Liste só ADRs relevantes ao diff.

## 5. Decisão arquitetural sem ADR

Se o diff introduz decisão difícil de reverter e **nenhuma ADR a cobre**, registre achado **Importante**
"decisão sem ADR" e recomende abrir uma (agent `arquiteto-sistemas`, variante `design`, template de `adr-padroes-java`). Sinais:

- Nova tecnologia ou dependência de infraestrutura (broker, banco, cache, provedor de nuvem).
- Mudança de estilo de consistência (síncrono → assíncrono, outbox, saga) ou de contrato público (versão de API).
- Novo limite de proteção global (timeout, retry, bulkhead, rate limit) sem registro.
- Quebra de uma regra por "exceção deliberada" explicada só no PR.

Não exija ADR para refactoring local, correção de bug ou escolha de biblioteca utilitária reversível.

## 6. Gate de PR

Se o projeto tem `checklist-pr.md` na pasta de ADRs, copie para o relatório apenas as linhas DEVE/NÃO DEVE
tocadas pelo diff e marque cada uma ✅/❌. PR que viola linha DEVE/NÃO DEVE `Crítico` não passa no gate.
