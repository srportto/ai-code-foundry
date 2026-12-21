## 1. Conteúdo referenciado em `docs/`

- [x] 1.1 Copiar `pix-auto-explorer/docs/00-normas-gerais-vigentes` para `docs/00-normas-gerais-vigentes` (READMEs e PDFs)
- [x] 1.2 Copiar `pix-auto-explorer/docs/01-todos-books-spi` para `docs/01-todos-books-spi`, sem `compactados/` e sem nenhum `.zip`
- [x] 1.3 Copiar `pix-auto-explorer/docs/02-pix-automatico-notebookLM` e incluir no README o aviso "pista de baixa confiança"
- [x] 1.4 Corrigir os 20 links da documentação vigente para os novos caminhos (`../00-normas-gerais-vigentes`, `../01-todos-books-spi`, `../02-pix-automatico-notebookLM`) e conferir que todos resolvem

## 2. Atualização da documentação vigente

- [x] 2.1 Criar `00-referencias/debito-automatico.md` a partir de `levantamento-debito-automatico.md` (nesta change) (4.790, Res. BCB 51 e alterações), com norma e artigo por regra e "a confirmar" nas dúvidas
- [x] 2.2 Ampliar a comparação com o Pix comum em `variantes.md` com a coluna débito automático e os eixos do spec (convênio, quem autoriza e onde, cancelamento, novas tentativas, base normativa, vigência)
- [x] 2.3 Registrar em `divergencias-e-lacunas.md` as lacunas do débito automático (alcance de "PJ ou entidade não autorizada"; prazo das exceções em conta de depósito depois de 01/07/2027; possível prorrogação do CMN)
- [x] 2.4 Registrar a Res. BCB 587 em "Mudanças já anunciadas": `tipos-de-conta.md`, autorização (jornadas 3 e 4 fora da conta-salário), efetivação e `devolucao-e-med.md` (arts. 39, 40 e 41-A em 01/02/2027)
- [x] 2.5 Criar o item 13 "Débito automático" em `docs/00-normas-gerais-vigentes` e acrescentar à agenda 01/01/2027, 01/02/2027 (587), 01/07/2027 (587, 565, revogação da 4.790) e 01/01/2028

## 3. Desenhos em Mermaid

- [x] 3.1 Converter as abas de `diretos.drawio` em `flowchart` nos docs da variante direta (seção 2: visão macro e cenários, inclusive os "não existe")
- [x] 3.2 Converter as abas de `indiretos.drawio` e `openFinance.drawio` da mesma forma nos docs indireto e Open Finance
- [x] 3.3 Converter as faixas de `desenhos/mensagens.drawio` em `sequenceDiagram` ("Caminho das mensagens"), mantendo cancelamento e atualização pela empresa e pelo cliente
- [x] 3.4 Conferir cada desenho convertido com a tabela "Cenários de participantes" e remover todas as referências a `.svg`
- [x] 3.5 Apagar `diretos.drawio`, `indiretos.drawio`, `openFinance.drawio` e a pasta `desenhos/` (SVG, `mensagens.drawio`, `exportar.py`)
- [x] 3.6 Reescrever "Um desenho mudou" em `como-atualizar.md`, ajustar `README.md` e `_modelo/template.md` para Mermaid e incluir os passos de ADRs e sincronizador nas seções de atualização

## 4. ADRs Pix Automático

- [x] 4.1 Criar `docs/ADRsPixauto/README.md` (índice, total de regras, agenda de vigência) e a ADR-PIXAUTO-0001 (fonte única, data de referência, vigência, ritual de atualização)
- [x] 4.2 ADR-PIXAUTO-0002 (variantes e caminho do dinheiro, `PXA-VAR-*`) a partir de `variantes.md` e `01-entidades-e-fluxos.md`
- [x] 4.3 ADR-PIXAUTO-0003 e 0004 (autorização e gestão da autorização, `PXA-AUT-*`, `PXA-GAU-*`) a partir das seções 4, 7, 8, 12 e 13 dos docs 01 e 02
- [x] 4.4 ADR-PIXAUTO-0005 e 0006 (agendamento e gestão do agendamento, `PXA-AGD-*`, `PXA-GAG-*`), com D1, D2, D7, D9, L5–L9 e L11 como decisões
- [x] 4.5 ADR-PIXAUTO-0007 e 0008 (efetivação e devolução/MED, `PXA-EFT-*`, `PXA-DEV-*`), com D8, D10, L3, L12–L14
- [x] 4.6 ADR-PIXAUTO-0009 e 0010 (limites, prazos, contas e comunicações, `PXA-LIM-*`, `PXA-CTA-*`, `PXA-COM-*`), com as regras futuras da 587
- [x] 4.7 ADR-PIXAUTO-0011 (débito automático × Pix Automático, `PXA-DEB-*`), com vigências 2025–2028 e gatilho de revisão antes de 01/01/2027
- [x] 4.8 Gerar `checklist-validacao.md` com as regras `DEVE`/`NÃO DEVE` vigentes por fluxo
- [x] 4.9 Citar os IDs `PXA-*` na seção 7 dos docs de fluxo, ao lado do texto que explica cada regra
- [x] 4.10 Criar `docs/ADRs/0011-conhecimento-pix-automatico-embutido.md` no template e indexá-la em `docs/ADRs/README.md`

## 5. Sincronizador e validador

- [x] 5.1 Criar `scripts/sincronizar_pixauto.py` (stdlib): gera `assets/{documentacao,adrs-pixauto,normas}` só com `.md` e reescreve links para PDF, book e NotebookLM
- [x] 5.2 Em `validar.py`: cópia idêntica à gerada em memória, sem binários na cópia, sem cópia nas skills irmãs
- [x] 5.3 Em `validar.py`: proibir `.zip`/`compactados/` em `docs/01-todos-books-spi` e `.svg`/`.drawio`/link `.svg` em `docs/01-pix-auto-documentacao-vigente`
- [x] 5.4 Em `validar.py`: anatomia das tabelas `PXA` (11 colunas), áreas válidas, par nível × severidade, `Ajustável` coerente com a fonte, vigência bem formada e agendada, fonte não só NotebookLM, link de `Explicação` válido, checklist igual às regras críticas, ADR no índice
- [x] 5.5 Em `validar.py`: registro de IDs com dois domínios (checklists de code review + `docs/ADRsPixauto`), citação órfã também em `docs/01-pix-auto-documentacao-vigente`, e definição `PXA` fora de `docs/ADRsPixauto` como erro
- [x] 5.6 Em `validar.py`: avisos de `revisar_ate`/`proxima_revisao_obrigatoria` vencidos e de `catalogo_spi` divergente
- [x] 5.7 Testes das novas checagens com casos positivos e negativos (fixtures temporárias), na suíte `unittest`
- [x] 5.8 Rodar o sincronizador e gerar a cópia embutida

## 6. Skills

- [x] 6.1 `skills/pix-automatico-regras/`: `SKILL.md` (data de referência, procedimento de validação, citação obrigatória, INDETERMINADO), `references/matriz-validacao.md` (fluxo × variante → ADR, regras, seções) e `references/vigencia-e-atualizacao.md`
- [x] 6.2 `skills/pix-automatico-fluxos/`: `SKILL.md`, `references/mapa-fluxos.md` (pergunta → doc e seções 1, 2, 3, 6, 13) e `references/glossario.md` (entidades, mensagens, subfluxos AGND/NTAG/RIFL), lendo `../pix-automatico-regras/assets/`
- [x] 6.3 `skills/pix-automatico-comparativo/`: `SKILL.md` e `references/eixos-comparacao.md` (Pix Automático × Pix na hora × Pix Agendado × débito automático), lendo `debito-automatico.md`, `variantes.md` e as seções 10
- [x] 6.4 `evals/evals.json` das três skills: casos de saída (prazo, código, data futura, divergência em aberto, pergunta fora do material) e gatilho com `should_not_trigger` cruzado entre as irmãs

## 7. Agent

- [x] 7.1 Criar `agents/validador-pix-automatico.md` (`read`, `grep`, `glob`; `model: opus`), com entradas, identificação de fluxo e variante, veredicto CONFORME/NÃO CONFORME/INDETERMINADO, formato do achado, gate e fronteiras com `java-revisor`, `projetista-api` e `refinamento-de-historias`

## 8. Documentação do repositório

- [x] 8.1 Atualizar `AGENTS.md` (mapa: `docs/ADRsPixauto`, `docs/00-normas-gerais-vigentes`, `docs/01-todos-books-spi`, sincronizador; regra de contribuição "mudou doc Pix → rode o sincronizador"), `README.md` e as contagens em `docs/devin-compat.md`
- [x] 8.2 Aplicar o delta de `regras-verificaveis` no texto das skills que descrevem a anatomia (`adr-padroes-java/references/anatomia-regra.md`), citando o prefixo `PXA` e seu registro

## 9. Verificação

- [x] 9.1 Rodar `openspec validate pix-automatico-skills --strict` e corrigir
- [x] 9.2 Rodar `python scripts/validar.py` (0 erro) e `python -m unittest discover -s hooks -p "teste_*.py"` (todos passando)
