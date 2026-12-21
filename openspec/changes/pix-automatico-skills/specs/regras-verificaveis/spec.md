## MODIFIED Requirements

### Requirement: Identificador estável de regra
Toda regra cobrável em revisão SHALL ter um identificador no formato `<PREFIXO>-<AREA>-<NN>`, em que `PREFIXO` é
um dos 16 prefixos de assunto registrados na skill `adr-padroes-java` (`QCJ`, `CFG`, `EST`, `ERR`, `MSG`, `CCH`,
`RES`, `CON`, `JVM`, `DAD`, `AWS`, `OBS`, `SEG`, `TST`, `CRG`, `CUS`) ou o prefixo `PXA`, reservado às regras
regulatórias do Pix Automático, `AREA` tem de 2 a 4 caracteres maiúsculos ou dígitos e `NN` tem dois dígitos. Um
identificador publicado MUST NOT ser reutilizado para outra regra; regra descontinuada mantém o ID marcado como
descontinuado.

#### Scenario: ID bem formado
- **WHEN** uma regra é definida com o ID `MSG-SQS-01`
- **THEN** a validação do repositório aceita o ID, porque o prefixo `MSG` está registrado e o formato confere

#### Scenario: ID regulatório bem formado
- **WHEN** uma regra é definida com o ID `PXA-AGD-01` numa ADR de `docs/ADRsPixauto/`
- **THEN** a validação do repositório aceita o ID, porque o prefixo `PXA` está registrado e o formato confere

#### Scenario: Prefixo desconhecido
- **WHEN** uma regra é definida com o ID `XYZ-ABC-01`
- **THEN** `python scripts/validar.py` falha apontando o arquivo e o prefixo não registrado

#### Scenario: ID duplicado
- **WHEN** duas definições de regra usam o mesmo ID
- **THEN** a validação falha listando os dois arquivos

### Requirement: Toda citação aponta para uma definição
Todo ID citado SHALL ter uma definição numa tabela "Regras verificáveis" do registro do seu prefixo, e citação
sem definição MUST falhar a validação. Vale para citações em skills, agents, comandos, `README.md`, nos mapas da
skill `adr-padroes-java` e na documentação de `docs/01-pix-auto-documentacao-vigente`. O registro é formado pelos
checklists de `revisao-de-codigo-java` para os 16 prefixos de código e por `docs/ADRsPixauto/` para `PXA`.

#### Scenario: Citação órfã
- **WHEN** o agent `java-revisor` cita `RES-FIL-09` e nenhuma tabela define esse ID
- **THEN** `python scripts/validar.py` falha apontando o arquivo e o ID órfão

#### Scenario: Citação PXA órfã
- **WHEN** a skill `pix-automatico-regras` cita `PXA-EFT-99` e nenhuma ADR Pix Automático define esse ID
- **THEN** `python scripts/validar.py` falha apontando o arquivo e o ID órfão

### Requirement: Local de definição das regras
Toda regra verificável de código SHALL ser definida numa tabela "Regras verificáveis" de um checklist de
`revisao-de-codigo-java` (`references/checklist-*.md`). Assunto que ainda não tem checklist MUST ganhar um
arquivo `references/checklist-<assunto>.md` nessa skill antes de receber a primeira regra. A skill dona do
mecanismo MUST NOT repetir a definição: ela cita o ID ao lado do trecho que ensina a regra e o checklist linka
de volta para ela. Regras `PXA` SHALL ser definidas somente nas ADRs de `docs/ADRsPixauto/`; a cópia embutida em
`skills/pix-automatico-regras/assets/adrs-pixauto/` não conta como segunda definição.

#### Scenario: Regra nova de assunto com checklist
- **WHEN** a regra `ERR-VAL-01` é criada
- **THEN** sua linha está na tabela "Regras verificáveis" de `checklist-contrato-http.md` e
  `api-rest-design/references/validacao-borda.md` apenas cita `ERR-VAL-01`

#### Scenario: Definição fora do registro
- **WHEN** uma skill dona contém uma linha de tabela "Regras verificáveis" que define um ID
- **THEN** `python scripts/validar.py` falha apontando o arquivo fora de
  `revisao-de-codigo-java/references/`

#### Scenario: Citação na skill dona
- **WHEN** um revisor abre `qualidade-codigo-java/references/excecoes.md`
- **THEN** encontra os IDs `ERR-CAU-01`, `ERR-EXC-01` e `ERR-CAT-01` citados junto ao ensino, sem a tabela de
  definição

#### Scenario: Regra PXA definida numa skill
- **WHEN** `skills/pix-automatico-regras/references/matriz-validacao.md` contém uma linha que define `PXA-AGD-01`
- **THEN** `python scripts/validar.py` falha apontando o arquivo fora de `docs/ADRsPixauto/`
