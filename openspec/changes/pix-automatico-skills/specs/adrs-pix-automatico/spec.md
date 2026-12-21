## ADDED Requirements

### Requirement: ADRs Pix Automático por assunto
`docs/ADRsPixauto/` SHALL conter um `README.md` (índice, total de regras e agenda de vigência), um `checklist-validacao.md` e uma ADR por assunto, numeradas `ADR-PIXAUTO-NNNN`, no template de `docs/ADRs/0000-template.md`: 0001 fonte única, data de referência e vigência; 0002 variantes e caminho do dinheiro; 0003 autorização; 0004 gestão da autorização; 0005 agendamento; 0006 gestão do agendamento; 0007 efetivação e novas tentativas; 0008 devolução e MED; 0009 limites, prazos e tipos de conta; 0010 comunicações ao cliente; 0011 débito automático × Pix Automático. Toda ADR MUST constar no índice e ter `Status` válido.

#### Scenario: ADR fora do índice
- **WHEN** existe `docs/ADRsPixauto/ADR-PIXAUTO-0012-x.md` sem linha no `README.md`
- **THEN** `python scripts/validar.py` falha apontando o arquivo

### Requirement: Anatomia da regra PXA
Cada regra SHALL ser uma linha de uma tabela "Regras verificáveis" de uma ADR Pix Automático, com as colunas, nesta ordem: `ID`, `Regra`, `Nível`, `Severidade`, `Ajustável`, `Variante`, `Vigência`, `Fonte normativa`, `Como detectar`, `Não é violação`, `Explicação`. `ID` MUST seguir `PXA-<AREA>-<NN>`, com `AREA` em `VAR`, `AUT`, `GAU`, `AGD`, `GAG`, `EFT`, `DEV`, `LIM`, `CTA`, `COM`, `DEB`. `Variante` MUST ser `todas`, `direto`, `indireto`, `open-finance` ou combinação delas. `Vigência` MUST ser `desde AAAA-MM-DD`, `AAAA-MM-DD a AAAA-MM-DD` ou `a partir de AAAA-MM-DD`. `Fonte normativa` MUST citar norma ou manual com versão e artigo ou seção. `Explicação` MUST linkar a seção do doc de fluxo ou da referência comum que explica a regra.

#### Scenario: Regra completa
- **WHEN** um revisor lê a linha de uma regra de prazo da `NTAG`
- **THEN** encontra o prazo, a variante a que se aplica, desde quando vale, a fonte (IN BCB 513, art. 7º, §6º), o sinal a procurar, um caso que não é violação e o link para a seção 4 do agendamento

#### Scenario: Vigência malformada
- **WHEN** uma regra declara `Vigência: em breve`
- **THEN** `python scripts/validar.py` falha apontando o ID

#### Scenario: Link de explicação quebrado
- **WHEN** a coluna `Explicação` aponta para um arquivo inexistente
- **THEN** `python scripts/validar.py` falha apontando o ID

### Requirement: Severidade regulatória
`Severidade` SHALL seguir: **Crítico** — descumprimento de regulamento, instrução normativa, resolução ou manual que leva a recusa no SPI, no DICT ou na API, a débito indevido ao cliente ou a penalidade; **Importante** — descumprimento de requisito normativo sem efeito imediato no pagamento (comunicação, experiência, indicador); **Menor** — recomendação ou convenção do projeto. O `Nível` MUST derivar da severidade como em `regras-verificaveis`.

#### Scenario: Nível incoerente
- **WHEN** uma regra `PXA-*` declara `Crítico` e `RECOMENDADO`
- **THEN** `python scripts/validar.py` falha indicando o ID

### Requirement: Normativa não ajustável, interpretação ajustável
Regra cuja fonte é norma, manual, catálogo ou API oficial MUST ter `Ajustável: não`. Regra que registra decisão do projeto sobre divergência (D*), lacuna (L*) ou interpretação da seção 15 SHALL ter `Ajustável: sim`, citar o identificador da divergência ou lacuna na `Fonte normativa` e ter a decisão descrita na seção "Decisão" da ADR. Divergência em aberto MUST ser registrada como regra com `Severidade` "Indeterminado" no texto da decisão, sem afirmar um lado.

#### Scenario: Divergência D2 em aberto
- **WHEN** a ADR de gestão do agendamento trata do cancelamento de `NTAG` pelo cliente
- **THEN** a regra cita D2, tem `Ajustável: sim` e a decisão manda responder INDETERMINADO até a confirmação do BCB

### Requirement: Regra futura agendada
Regra com `Vigência: a partir de AAAA-MM-DD` SHALL ter a mesma data na agenda de `docs/ADRsPixauto/README.md`. Regra que deixa de valer MUST receber data final, sem apagar o ID.

#### Scenario: Regra futura sem agenda
- **WHEN** uma regra `PXA-CTA-*` declara `a partir de 2027-07-01` e a agenda não tem 01/07/2027
- **THEN** `python scripts/validar.py` falha apontando o ID

### Requirement: Gate de validação
`docs/ADRsPixauto/checklist-validacao.md` SHALL listar exatamente as regras com nível `DEVE`/`NÃO DEVE` vigentes, agrupadas por fluxo. O validador MUST falhar se o checklist divergir do conjunto de regras críticas.

#### Scenario: Regra crítica fora do checklist
- **WHEN** uma regra `Crítico` nova é adicionada à ADR 0005 e não ao checklist
- **THEN** `python scripts/validar.py` falha listando o ID

### Requirement: ADR do repositório
A decisão de embutir o conhecimento regulatório SHALL ser registrada em `docs/ADRs/0011-conhecimento-pix-automatico-embutido.md`, no template, e indexada em `docs/ADRs/README.md`.

#### Scenario: ADR indexada
- **WHEN** `python scripts/validar.py` roda
- **THEN** não reporta a ADR-0011 fora do índice
