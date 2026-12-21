## Context

- `docs/01-pix-auto-documentacao-vigente` veio do projeto `pix-auto-explorer` (pasta `03-documentacao-vigente-pix-auto`). Ela tem 24 docs no modelo de 17 seções, 10 referências comuns, 19 SVG gerados a partir de 4 `.drawio`, e 20 links para `00-normas-gerais-vigentes`, `01-todos-books-spi` e `02-pix-automatico-notebookLM`, que ficaram na origem.
- O plugin distribui só `skills/` e `agents/` ([plugins](https://docs.devin.ai/cli/plugins), [skills](https://docs.devin.ai/cli/skills), [subagents](https://docs.devin.ai/cli/subagents)). `docs/` não chega ao projeto alvo. Esse problema já foi resolvido para as ADRs de time com uma cópia gerada e verificada (ADR-0010).
- O repositório já tem o padrão de regras verificáveis com ID (`regras-verificaveis`, `validar_ids_regras`), mas ele foi feito para code review, com um único registro.
- Fontes primárias do débito automático foram conferidas em 20/12/2026 na API de normativos do BCB: Res. CMN 4.790 (v6), 5.251, 5.278, 5.299; Res. BCB 51, 505, 544, 552, 565, 587, 631.

## Goals / Non-Goals

**Goals:**
- Fazer o conhecimento do Pix Automático e do débito automático chegar a qualquer projeto que instale o plugin, com rastreabilidade até a norma.
- Fazer as respostas dependerem de uma data de referência explícita, sem misturar o que foi publicado com o que já vale.
- Fazer a defasagem (cópia velha, material vencido, regra futura sem agenda) aparecer no `validar.py`, e não na produção.

**Non-Goals:**
- Validar XML contra XSD ou executar qualquer coisa: o agent é somente leitura, e os books ficam em `docs/` para quem mantém.
- Cobrir o Pix fora do Pix Automático além do necessário para o comparativo (Pix na hora e Pix Agendado).
- Atualizar normas automaticamente pela rede: os hooks não acessam a rede (AGENTS.md, regra 6), e a conferência continua humana, guiada por `como-atualizar.md`.
- Cobrir o limitador de transações: está fora da documentação por decisão do projeto de origem.

## Decisions

### D1. A fonte fica em `docs/`, e a skill recebe uma cópia gerada
Quem mantém edita `docs/01-pix-auto-documentacao-vigente`, `docs/ADRsPixauto` e `docs/00-normas-gerais-vigentes`. `scripts/sincronizar_pixauto.py` gera `skills/pix-automatico-regras/assets/{documentacao,adrs-pixauto,normas}`, e o `validar.py` exige que a cópia seja idêntica.
- *Alternativa*: apontar para `docs/` direto. Descartada porque não funciona fora do repo, que é o problema da ADR-0010.
- *Alternativa*: mover a documentação para dentro da skill. Descartada porque mistura material de manutenção (PDF, book) com o pacote distribuído, e a estrutura de 17 seções em subpastas não cabe na regra de `references/` com um nível só.
- A cópia vai em `assets/` porque essa pasta aceita subpastas. Assim os links internos continuam relativos e válidos.

### D2. Uma só cópia, na skill de regras
`pix-automatico-fluxos` e `pix-automatico-comparativo` leem `../pix-automatico-regras/assets/...`. Há precedente: o `java-revisor` e a `revisao-de-codigo-java` já citam arquivos de outras skills (`adr-padroes-java/references/anatomia-regra.md`).
- *Alternativa*: uma cópia por skill. Descartada porque triplica ~550 KB e o risco de divergência.
- *Alternativa*: uma 4ª skill só de base. Descartada porque, no Devin, toda skill pode ser chamada pelo modelo, e uma skill sem gatilho próprio confunde o roteamento.

### D3. A quebra é por modo de uso, não por assunto
regras = julgar, fluxos = explicar, comparativo = comparar produtos. "Diferenças entre variantes" (direto, indireto, Open Finance) ficam em fluxos, e "diferenças entre produtos" ficam no comparativo, para que as duas skills não disputem gatilho.
- *Alternativa*: uma skill com três modos. Descartada porque a `description` de 1024 caracteres diluiria três gatilhos e o `SKILL.md` de até 500 linhas ficaria apertado.
- *Alternativa*: dividir a de regras por fluxo. Descartada porque a matriz fluxo × variante do índice já resolve o recorte.

### D4. ADRs Pix Automático como registro das regras `PXA-*`
Regra do BCB não é decisão, mas a interpretação de divergências e lacunas (D1–D12, L1–L14, seção 15) é. Cada ADR de assunto traz o contexto, a **decisão** sobre as interpretações e a tabela "Regras verificáveis". As regras normativas têm `Ajustável: não`, e as interpretações têm `sim`, o que permite um ajuste por ADR do projeto alvo, como já ocorre nas ADRs de time.
- A anatomia acrescenta `Variante`, `Vigência`, `Fonte normativa` e `Explicação` às colunas do code review. O `Prova` dá lugar a `Explicação`, porque a evidência aqui é a norma, e não um teste.
- O prefixo é único (`PXA`) e as áreas seguem os fluxos (`AUT`, `GAU`, `AGD`, `GAG`, `EFT`, `DEV`), mais `VAR`, `LIM`, `CTA`, `COM` e `DEB`. A numeração `NN` reserva a faixa 90–99 para as regras de interpretação.
- *Alternativa*: IDs dentro das tabelas da seção 7 dos docs. Descartada porque espalha a definição por 24 arquivos e muda o modelo de 17 seções. Os docs **citam** os IDs.
- *Alternativa*: citar só `arquivo §seção`. Descartada pelo usuário, que escolheu regras verificáveis.

### D5. Vigência por regra, com data de referência
Cada regra declara `desde`, `de a` ou `a partir de`. As skills e o agent fixam a data de referência e escolhem a regra válida nela. Uma regra futura sem linha na agenda do README falha no validador. Isso cobre a Res. BCB 587 (01/02/2027 e 01/07/2027), as exceções do débito automático (01/01/2027 e 01/01/2028) e a revogação da 4.790 (01/07/2027).
- *Alternativa*: manter só `revisar_ate` por documento. Descartada porque não diz qual regra vale numa data específica.

### D6. Só Mermaid, com remoção do drawio e do SVG
Os 19 SVG viram blocos Mermaid nos próprios docs: cenários de participantes como `flowchart` (com subgraphs BCB, PSP do pagador e PSP do recebedor, e marcação "não existe"), e faixas de mensagens como `sequenceDiagram`. Os `.drawio`, os `.svg` e o `exportar.py` são apagados, com aprovação do usuário. A conversão usa os rótulos do `.drawio` (XML), que são mais fiéis que o SVG.
- *Alternativa*: manter o SVG para humanos. Descartada porque o agent não lê imagem e duas fontes de desenho divergem. O Mermaid renderiza no GitHub e no Markdown, como já padroniza a `gerar-diagramas`.

### D7. Conteúdo referenciado: trazer tudo, distribuir só texto
Copiar de `pix-auto-explorer/docs` as pastas `00-normas-gerais-vigentes` (47 MB, com PDFs), `01-todos-books-spi` (sem `compactados/`) e `02-pix-automatico-notebookLM`. Nada disso vai para `skills/`, salvo os README das normas, que trazem a agenda que as skills precisam. Na cópia, os links para PDF viram a URL oficial do BCB.
- *Risco aceito*: cerca de 60 MB de binários no git. Fica registrado como gatilho de revisão da ADR-0011, com Git LFS como alternativa se crescer.

### D8. Agent somente leitura com veredicto em três estados
`validador-pix-automatico` com `read`, `grep` e `glob`, e `model: opus`, igual aos demais agents de análise ([subagents](https://docs.devin.ai/cli/subagents)). O veredicto é CONFORME, NÃO CONFORME ou INDETERMINADO. O terceiro estado é a resposta honesta quando há divergência em aberto, lacuna, informação ausente ou material vencido, e corresponde ao PENDENTE do `java-revisor`.

### D9. Validador: novas checagens dentro do `validar.py`
Ficam no mesmo script, com biblioteca padrão:
- a cópia idêntica, comparada contra uma geração em memória;
- nenhum binário na cópia;
- nenhum `.svg`, `.drawio` ou `.zip` nas pastas proibidas;
- a anatomia das tabelas `PXA`;
- o par nível × severidade;
- `Ajustável` normativo igual a `não`;
- a vigência bem formada e agendada;
- o checklist igual ao conjunto de regras críticas;
- citações `PXA` órfãs, inclusive em `docs/01-...`;
- avisos de `revisar_ate` vencido e de `catalogo_spi` divergente.

O `validar_ids_regras` passa a montar o registro a partir das duas fontes.

## Risks / Trade-offs

- [A norma muda e ninguém atualiza] → avisos de `revisar_ate` e da agenda no validador; as skills avisam na resposta quando o material está vencido; ADR-PIXAUTO-0001 define o ritual de atualização.
- [A extração das regras para as ADRs erra ou omite algo] → cada regra linka a seção que a explica, o que permite revisão lado a lado; as evals cobrem casos de prazo, código e divergência; o veredicto INDETERMINADO evita afirmar o que não está registrado.
- [A conversão SVG → Mermaid perde informação] → converter a partir dos rótulos do `.drawio` antes de apagá-lo; conferir cada cenário com a tabela "Cenários de participantes" da seção 2.
- [Interpretação do art. 2º-A ("PJ ou entidade não autorizada") e do prazo em conta de depósito depois de 01/07/2027] → registrar como lacunas no `divergencias-e-lacunas.md`, com regras `Ajustável: sim` e resposta INDETERMINADO até a confirmação.
- [Uma resolução do CMN de dezembro de 2026 ainda não indexada] → a ADR-PIXAUTO-0011 traz "Gatilho de revisão" para conferir a 4.790 e a Res. BCB 51 antes de 01/01/2027.
- [Repositório pesado com PDFs e planilhas] → aceito agora; revisar com Git LFS se passar de 100 MB.
- [O validador fica lento ou complexo] → as checagens de Pix Automático ficam em funções separadas, cobertas por casos no `teste_hooks.py`, ou em teste próprio, se for o caso.

## Migration Plan

1. Trazer o conteúdo referenciado. Os links da documentação passam a resolver.
2. Atualizar os docs: Res. BCB 587, débito automático e Mermaid. Só depois apagar o drawio e o SVG.
3. Criar as ADRs Pix Automático e a ADR-0011.
4. Criar o sincronizador e as checagens do validador, e gerar a cópia.
5. Criar as skills, as evals e o agent; atualizar `AGENTS.md`, `README.md` e `docs/devin-compat.md` (contagens).
6. Rodar `python scripts/validar.py` e os testes de hooks.

Rollback: as mudanças são aditivas em `skills/` e `agents/`. Reverter o commit remove as skills e o agent. Os desenhos removidos voltam pelo histórico do git.

## Open Questions

- O CMN publicará uma prorrogação equivalente à Res. BCB 631 para contas de depósito antes de 01/01/2027? Conferir na implementação e na revisão de 01/01/2027.
- A partir de 01/07/2027, o prazo de 01/01/2028 da Res. BCB 51 alcança as contas de depósito? Fica registrado como lacuna, para confirmar com o BCB.
- O Devin CLI resolve links relativos entre skills (`../pix-automatico-regras/assets/...`) no plugin instalado? É o mesmo ponto a verificar já listado em `docs/devin-compat.md`. Fazer o smoke test quando o CLI estiver disponível.
