## Why

A documentação vigente do Pix Automático (`docs/01-pix-auto-documentacao-vigente`, 24 docs de 17 seções) só existe em `docs/`, que o plugin não instala: em outro projeto, nenhum agent a alcança. Além disso, ela tem 20 links para pastas que não vieram do projeto de origem, não cobre o débito automático (que desde 13/10/2025 é substituído por obrigação normativa, art. 2º-A da Res. CMN 4.790 e da Res. BCB 51) e não registra a Res. BCB 587/2026 (Pix Automático em conta-salário em 01/07/2027, devolução e cobrança híbrida em 01/02/2027). Há prazo curto: em 01/01/2027 vence a exceção de tributos, serviços públicos e planos de saúde em conta de depósito, e em 01/02/2027 entram o Manual de Fluxos 2.2 e o split tributário.

## What Changes

- **Conteúdo referenciado em `docs/`**: trazer de `pix-auto-explorer/docs` as pastas `00-normas-gerais-vigentes` (READMEs e PDFs), `01-todos-books-spi` (sem `compactados/`, sem `.zip`) e `02-pix-automatico-notebookLM` (rotulada como pista), para que os links da documentação funcionem.
- **Documentação atualizada**: registrar a Res. BCB 587 nas "Mudanças já anunciadas" e nas referências afetadas; novo `00-referencias/debito-automatico.md` (Res. CMN 4.790 e Res. BCB 51 com as alterações 505, 544, 552, 565, 631, CMN 5.251, 5.278, 5.299); novo item 13 "Débito automático" em `00-normas-gerais-vigentes` e datas novas na agenda.
- **Só Mermaid**: os 19 desenhos SVG viram Mermaid dentro dos docs (`flowchart` para cenários, `sequenceDiagram` para faixas de mensagens). **BREAKING (docs)**: `.drawio`, `.svg` e `desenhos/exportar.py` são removidos; `como-atualizar.md` passa a orientar a edição do Mermaid.
- **`docs/ADRsPixauto/`**: ADRs por assunto (fonte única, variantes, autorização, gestão da autorização, agendamento, gestão do agendamento, efetivação, devolução e MED, limites e contas, comunicações, débito automático) com tabela "Regras verificáveis" de IDs `PXA-<AREA>-<NN>`, vigência e fonte normativa por regra, decisões sobre as divergências D1–D12 e lacunas L1–L14, índice e `checklist-validacao.md`.
- **Sincronização**: `scripts/sincronizar_pixauto.py` gera a cópia embutida (só `.md`, links externos reescritos) em `skills/pix-automatico-regras/assets/`; `scripts/validar.py` passa a checar a cópia, os IDs `PXA-*`, a vigência e os prazos de revisão.
- **3 skills novas**: `pix-automatico-regras` (validar regras e fluxos; dona da cópia), `pix-automatico-fluxos` (explicar fluxos e variantes com Mermaid e sequência), `pix-automatico-comparativo` (Pix Automático × Pix na hora × Pix Agendado × débito automático), cada uma com `evals/evals.json`.
- **1 agent novo**: `validador-pix-automatico` (somente leitura), com veredicto CONFORME / NÃO CONFORME / INDETERMINADO.
- **ADR do repo**: `docs/ADRs/0011-conhecimento-pix-automatico-embutido.md`.

## Capabilities

### New Capabilities
- `docs-pix-automatico`: fonte humana em `docs/` — documentação vigente, conteúdo referenciado, débito automático, Res. BCB 587, diagramas só em Mermaid e processo de atualização.
- `adrs-pix-automatico`: ADRs Pix Automático, anatomia da regra `PXA-*` (com vigência e fonte normativa), decisões sobre divergências e gate de validação.
- `sincronizacao-pix-automatico`: cópia embutida gerada a partir de `docs/` e checagens do validador (cópia idêntica, links, IDs, vigência).
- `skills-pix-automatico`: as 3 skills, divisão de responsabilidades, data de referência e evals.
- `agent-validador-pix-automatico`: entradas, veredicto, formato do achado e fronteiras com outros agents.

### Modified Capabilities
- `regras-verificaveis`: o prefixo `PXA` passa a ser registrado com local de definição próprio (`docs/ADRsPixauto/`), fora do registro de code review; a checagem de citação órfã passa a cobrir os dois registros.

## Impact

- **Skills**: +3 (`pix-automatico-regras`, `pix-automatico-fluxos`, `pix-automatico-comparativo`); ~550 KB de `.md` embutidos em uma única skill, lidos sob demanda.
- **Agents**: +1 (`validador-pix-automatico`, `allowed-tools: read, grep, glob`); encaminha código Java a `java-revisor` e contrato REST a `projetista-api`.
- **Hooks e rules**: nenhuma mudança.
- **Scripts**: novo `scripts/sincronizar_pixauto.py`; `scripts/validar.py` ganha checagens de Pix Automático.
- **Docs**: ~62 MB de material de referência entram em `docs/` (PDFs e planilhas); nada disso é distribuído no plugin.
- **Devin CLI**: compatível; só `skills/` e `agents/` são distribuídos, no formato já usado (ADR-0002, ADR-0003); o conhecimento chega ao projeto alvo pela cópia embutida (mesmo modelo da ADR-0010).
- **ADR**: nova ADR-0011 (decisão difícil de reverter: conhecimento regulatório embutido e versionado com data de referência).
