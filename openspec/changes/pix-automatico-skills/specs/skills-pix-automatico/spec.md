## ADDED Requirements

### Requirement: Três skills com papéis distintos
O plugin SHALL ter três skills no padrão do repositório (ADR-0002): `pix-automatico-regras` (validar regras e fluxos contra as regras `PXA-*`), `pix-automatico-fluxos` (explicar fluxos e variantes direto, indireto e Open Finance com Mermaid e diagramas de sequência) e `pix-automatico-comparativo` (comparar Pix Automático, Pix na hora, Pix Agendado e débito automático). Cada `description` MUST dizer quando usar e quando não usar, apontando a skill irmã. Cada skill MUST ter `evals/evals.json` com casos de saída e de gatilho (`should_trigger` e `should_not_trigger`), em que os `should_not_trigger` incluem pedidos das skills irmãs.

#### Scenario: Pedido de comparação
- **WHEN** o pedido é "qual a diferença entre Pix Automático e débito automático?"
- **THEN** a eval de gatilho espera `pix-automatico-comparativo`, e não `pix-automatico-fluxos`

### Requirement: Uma única cópia do conhecimento
Somente `pix-automatico-regras` SHALL guardar a cópia embutida em `assets/`. As outras duas MUST acessá-la por caminho relativo (`../pix-automatico-regras/assets/...`) e MUST NOT ter cópia própria de docs ou ADRs.

#### Scenario: Cópia duplicada
- **WHEN** existe `skills/pix-automatico-fluxos/assets/documentacao/`
- **THEN** `python scripts/validar.py` falha apontando a pasta

### Requirement: Leitura por índice
Cada skill SHALL ter em `references/` um índice que mapeia a pergunta para os arquivos e seções da cópia: `pix-automatico-regras` → matriz fluxo × variante → ADR, regras e seções 4, 7, 8, 9, 11, 12 e 13; `pix-automatico-fluxos` → seções 1, 2, 3, 6 e 13 e as referências comuns; `pix-automatico-comparativo` → `debito-automatico.md`, `variantes.md` e as seções 10. O `SKILL.md` MUST mandar abrir só os arquivos necessários.

#### Scenario: Explicar um fluxo
- **WHEN** o pedido é "explique o agendamento no indireto"
- **THEN** a skill de fluxos abre `03-agendamento/indireto.md` pelas seções indicadas no índice, e não todos os docs

### Requirement: Data de referência e vigência
As três skills SHALL fixar uma data de referência (a da pergunta ou hoje), comparar com `revisar_ate` e com a agenda (`adrs-pixauto/README.md` e `normas/README.md`) e: informar na resposta a data da conferência do material; avisar quando a data de referência passar de `revisar_ate`; aplicar a regra cuja `Vigência` cobre a data de referência; e mencionar mudança anunciada que ainda não vale, sem aplicá-la ("publicado não é o mesmo que valendo").

#### Scenario: Pergunta sobre data futura
- **WHEN** a pergunta é "conta-salário pode pagar Pix Automático em agosto de 2027?"
- **THEN** a resposta aplica a regra vigente a partir de 01/07/2027 (Res. BCB 587) e informa que, hoje, a conta-salário é recusada

### Requirement: Citação obrigatória e sem memória
Toda afirmação normativa nas respostas das skills SHALL citar o ID `PXA-*` (quando houver), a fonte normativa e o arquivo e seção da cópia. As skills MUST NOT afirmar regra que não esteja na cópia: na falta, respondem que o material não cobre o ponto e apontam a fonte oficial.

#### Scenario: Pergunta fora do material
- **WHEN** a pergunta é sobre um código de erro que não consta em `codigos-de-erro.md`
- **THEN** a skill diz que o material não cobre e indica o Catálogo do SPI vigente, sem inventar o significado

### Requirement: Diagramas na resposta
`pix-automatico-fluxos` SHALL reaproveitar os blocos Mermaid da cópia; ao gravar diagrama em arquivo, MUST seguir `gerar-diagramas` (Mermaid em `.md`); em conversa direta, MAY usar ASCII.

#### Scenario: Diagrama gravado em arquivo
- **WHEN** o pedido é "documente a sequência da efetivação no Open Finance no design.md"
- **THEN** a skill escreve um `sequenceDiagram` em Mermaid, derivado da seção 3 de `05-efetivacao/open-finance.md`
