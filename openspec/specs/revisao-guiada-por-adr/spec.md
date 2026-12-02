# revisao-guiada-por-adr Specification

## Purpose
Revisão de código Java guiada por ADRs: regras identificadas nos checklists, achados citando `ID (ADR-NNNN)`, descoberta e precedência das ADRs do projeto alvo, seção "Conformidade com ADRs", detecção de decisão arquitetural sem ADR e veredicto inalterado pelos IDs.

## Requirements
### Requirement: Checklist de revisão com regras identificadas
Os checklists de `revisao-de-codigo-java` (`references/checklist-*.md`) SHALL definir, em tabelas "Regras verificáveis", as regras cobradas por severidade, com ID estável (`PREFIXO-AREA-NN`). Todo ID citado em skills, agents e evals MUST existir nessas tabelas (verificado por `scripts/validar.py`).

#### Scenario: ID órfão
- **WHEN** uma skill cita `MSG-SQS-99` e o registro não o define
- **THEN** o validador falha apontando o arquivo

### Requirement: Achado cita o ID e a ADR
Todo achado que corresponde a uma regra SHALL citar o ID; havendo ADR do projeto com a regra, MUST citar `ID (ADR-NNNN)`. Achado sem regra MAY ser reportado como "sem regra registrada".

#### Scenario: Projeto com ADR
- **WHEN** o diff cria fila SQS sem `RedrivePolicy` e a ADR-0012 contém `MSG-SQS-01`
- **THEN** o relatório traz `🚨 Crítico · MSG-SQS-01 (ADR-0012) · <arquivo>:<linha>`

#### Scenario: Projeto sem ADR
- **WHEN** o mesmo diff ocorre num projeto sem pasta de ADRs
- **THEN** o relatório traz `MSG-SQS-01` sem número de ADR e informa que o projeto não tem ADRs

### Requirement: Descoberta e validade das ADRs
O revisor SHALL usar como fontes, em ordem de precedência, as ADRs do projeto (`docs/ADRs/`, `docs/ADrsTeam/`, `docs/adr/`, `adr/`), as ADRs de time embutidas na skill (`assets/adrs-time/`, citadas como `ADR-TIME-NNNN`) e o registro; SHALL ler o índice e considerar como regra somente ADRs `Aceita`. ADR `Substituída` MUST ser ignorada em favor da substituta; `Proposta` serve só de contexto.

#### Scenario: ADR substituída
- **WHEN** o código segue a ADR-0005, `Substituída por ADR-0009`
- **THEN** o revisor cita a ADR-0009 e reporta o desvio

### Requirement: Precedência das ADRs do projeto
Um ajuste em "Ajustes do projeto" SHALL valer somente para regra `Ajustável: sim`. Para `Ajustável: não`, o ajuste MUST ser ignorado, a severidade do foundry aplicada e a ADR reportada como achado Importante de inconsistência.

#### Scenario: Ajuste proibido
- **WHEN** a ADR declara `MSG-ACK-01` como Menor
- **THEN** o revisor reporta Crítico e adiciona achado Importante apontando a ADR

### Requirement: Conformidade com ADRs no relatório
Todo relatório SHALL trazer a seção "Conformidade com ADRs" (ADR, regras tocadas, resultado ✅/❌/⚙️/➖), omitida apenas se não houver ADRs e o diff não exigir uma.

#### Scenario: Relatório com ADR violada
- **WHEN** o diff viola uma regra da ADR-0012
- **THEN** a seção marca a ADR-0012 como ❌ violada com `arquivo:linha`

### Requirement: Decisão arquitetural sem ADR
Quando o diff introduz tecnologia nova, mudança de consistência/contrato ou limite global de proteção sem ADR correspondente, o revisor SHALL reportar achado Importante "decisão sem ADR" recomendando registrar a ADR (agent `arquiteto-sistemas`), sem bloquear o veredicto.

#### Scenario: Novo broker
- **WHEN** o diff adiciona `spring-kafka` e não há ADR de mensageria
- **THEN** o relatório recomenda abrir ADR (variante `design`)

### Requirement: Veredicto inalterado pelos IDs
IDs e ADRs MUST NOT alterar os critérios do modo `auditoria`: APROVADO, REPROVADO (1+ Crítico) e PENDENTE (evidência ausente, citando `TST-EVD-01`).

#### Scenario: Build com testes pulados
- **WHEN** a única evidência é `mvn verify -DskipTests`
- **THEN** o veredicto é PENDENTE e cita `TST-EVD-01`

### Requirement: Gate de PR de time
O relatório SHALL trazer o "Gate de PR (ADR de time)" com as linhas DEVE/NÃO DEVE de `checklist-pr.md` cujo prefixo o diff tocou e que se aplicam à stack. No modo `auditoria`, linha violada MUST reprovar o veredicto; no `tempestivo` é informativa. Regra de tecnologia ausente MUST NOT entrar.

#### Scenario: Projeto sem ADRs
- **WHEN** o diff cria fila SQS sem `RedrivePolicy` num projeto sem pasta de ADRs
- **THEN** o achado cita `MSG-SQS-01 (ADR-TIME-0005)` e o gate marca a linha como ❌

#### Scenario: Tecnologia ausente
- **WHEN** o projeto não usa DynamoDB
- **THEN** nenhuma regra `DAD-DDB-*` aparece no gate nem nos achados
