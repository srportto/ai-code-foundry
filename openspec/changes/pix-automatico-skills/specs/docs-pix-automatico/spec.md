## ADDED Requirements

### Requirement: Conteúdo referenciado presente no repositório
O repositório SHALL conter, em `docs/`, as pastas referenciadas pela documentação vigente: `00-normas-gerais-vigentes` (READMEs e PDFs oficiais), `01-todos-books-spi` (planilhas, esquemas, exemplos e notas de cada versão) e `02-pix-automatico-notebookLM`. A pasta `01-todos-books-spi` MUST NOT conter arquivos `.zip` nem a subpasta `compactados/`. Os links relativos da documentação MUST resolver para arquivos existentes.

#### Scenario: Link para o book vigente
- **WHEN** `docs/01-pix-auto-documentacao-vigente/00-referencias/como-atualizar.md` linka `01-todos-books-spi/v5.13.2/xlsx`
- **THEN** o caminho existe em `docs/01-todos-books-spi/v5.13.2/xlsx`

#### Scenario: Zip no repositório
- **WHEN** existe `docs/01-todos-books-spi/compactados/spi.5.13.2.zip`
- **THEN** `python scripts/validar.py` falha apontando o arquivo

### Requirement: NotebookLM rotulado como pista
`docs/02-pix-automatico-notebookLM/README.md` SHALL declarar, no início, que o conteúdo é pista de baixa confiança e que vale a ordem de confiança de `divergencias-e-lacunas.md`. Nenhuma regra `PXA-*` MUST ter o NotebookLM como única fonte normativa.

#### Scenario: Regra com fonte só no NotebookLM
- **WHEN** uma regra `PXA-*` cita apenas `02-pix-automatico-notebookLM` na coluna `Fonte normativa`
- **THEN** `python scripts/validar.py` falha apontando o ID

### Requirement: Débito automático documentado com fonte primária
A documentação SHALL ter `docs/01-pix-auto-documentacao-vigente/00-referencias/debito-automatico.md` com: o escopo da Res. CMN 4.790/2020 (contas de depósitos e conta-salário) e da Res. BCB 51/2020 (contas de pagamento pré-pagas); a regra do art. 2º-A (recebedor PJ ou entidade não autorizada pelo BCB → exclusivamente Pix Automático) e a exceção do §1º (instituição depositária igual à destinatária); os prazos de adequação por tipo de conta (01/01/2026; tributos, convênios de serviços públicos e planos de saúde em 01/01/2027 para contas de depósito e 01/01/2028 para pré-pagas); as regras de autorização, cancelamento e informação vigentes; e as mudanças de 01/07/2027 (revogação da 4.790 pela Res. CMN 5.299 e nova Res. BCB 51 pela Res. BCB 565). Cada regra MUST citar norma e artigo. Dúvidas de interpretação MUST ficar marcadas como "a confirmar" e registradas em `divergencias-e-lacunas.md`.

#### Scenario: Exceção da mesma instituição
- **WHEN** alguém pergunta se o banco pode debitar a parcela do próprio empréstimo por débito automático
- **THEN** o documento responde que sim, pelo art. 2º-A, §1º, citando a norma

#### Scenario: Prazo por tipo de conta
- **WHEN** a pergunta é sobre o prazo de migração de convênio de serviço público em conta de depósito
- **THEN** o documento indica 01/01/2027 (Res. CMN 5.278) e registra como "a confirmar" o efeito da Res. BCB 51 sobre contas de depósito a partir de 01/07/2027

### Requirement: Comparativo de produtos
`00-referencias/variantes.md` (seção "Comparação com o Pix comum") ou um documento comum próprio SHALL comparar Pix Automático, Pix na hora, Pix Agendado e débito automático pelos mesmos eixos: quem inicia, quem autoriza e onde, necessidade de convênio, quem pode receber, canais de cancelamento e prazos, novas tentativas, comunicação ao cliente, base normativa e vigência.

#### Scenario: Diferença de convênio
- **WHEN** a pergunta é "o Pix Automático precisa de convênio entre a empresa e o banco do cliente?"
- **THEN** o comparativo responde pelos eixos definidos, com a fonte de cada célula

### Requirement: Res. BCB 587 registrada
Os documentos afetados SHALL registrar a Res. BCB 587/2026 em "Mudanças já anunciadas": Pix Automático em conta-salário a partir de 01/07/2027 (só saída, sem as jornadas 3 e 4) em `tipos-de-conta.md`, nas autorizações e na efetivação; e as alterações de 01/02/2027 dos arts. 39, 40 e 41-A em `devolucao-e-med.md`. A agenda de `00-normas-gerais-vigentes/README.md` MUST incluir as datas da 587 e as do débito automático.

#### Scenario: Conta-salário antes e depois
- **WHEN** a data de referência é 20/12/2026
- **THEN** `tipos-de-conta.md` mantém a recusa da conta-salário e aponta, em "Mudanças já anunciadas", a mudança de 01/07/2027

### Requirement: Diagramas somente em Mermaid
Todo desenho da documentação SHALL ser um bloco Mermaid no próprio `.md`: cenários de participantes como `flowchart` e faixas de mensagens como `sequenceDiagram`, preservando participantes, mensagens e cenários "não existe" dos SVG originais. A pasta `docs/01-pix-auto-documentacao-vigente` MUST NOT conter `.drawio`, `.svg` nem `desenhos/exportar.py`, e nenhum `.md` dela MUST referenciar imagem `.svg`.

#### Scenario: Imagem SVG remanescente
- **WHEN** um doc de fluxo ainda contém `![...](../desenhos/diretos_mesmo-psp.svg)`
- **THEN** `python scripts/validar.py` falha apontando o arquivo

#### Scenario: Cenário inexistente preservado
- **WHEN** o cenário "mesmo PSP, liquidantes diferentes" é convertido
- **THEN** o Mermaid o mostra marcado como "não existe", como o SVG original

### Requirement: Processo de atualização sem drawio
`00-referencias/como-atualizar.md` e o modelo `_modelo/template.md` SHALL orientar a edição direta do Mermaid, a regeneração da cópia embutida (`python scripts/sincronizar_pixauto.py`) e a atualização das regras `PXA-*` quando uma norma, book ou API mudar.

#### Scenario: Novo book do SPI
- **WHEN** quem mantém segue "Saiu um novo book do SPI"
- **THEN** o passo a passo termina com atualizar as ADRs Pix Automático afetadas, rodar o sincronizador e `python scripts/validar.py`
