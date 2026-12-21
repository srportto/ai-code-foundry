## ADDED Requirements

### Requirement: Cópia embutida gerada
`scripts/sincronizar_pixauto.py` (somente biblioteca padrão) SHALL gerar em `skills/pix-automatico-regras/assets/` as pastas `documentacao/` (cópia dos `.md` de `docs/01-pix-auto-documentacao-vigente`, mantendo subpastas), `adrs-pixauto/` (cópia de `docs/ADRsPixauto`) e `normas/` (cópia dos `README.md` de `docs/00-normas-gerais-vigentes`). O script MUST apagar e recriar essas pastas a cada execução e MUST NOT copiar PDF, planilha, esquema, `.zip`, nem o conteúdo de `01-todos-books-spi` e `02-pix-automatico-notebookLM`.

#### Scenario: Regenerar após editar um doc
- **WHEN** `docs/01-pix-auto-documentacao-vigente/03-agendamento/direto.md` muda e o script roda
- **THEN** `skills/pix-automatico-regras/assets/documentacao/03-agendamento/direto.md` fica idêntico ao original, salvo links reescritos

#### Scenario: PDF não é copiado
- **WHEN** o script roda
- **THEN** não existe nenhum `.pdf` em `skills/pix-automatico-regras/assets/`

### Requirement: Reescrita de links externos à cópia
Na cópia, links relativos para destinos que não são copiados SHALL ser reescritos: PDF de norma para a URL oficial do BCB indicada no README do item; book do SPI para a página de comunicação de dados do BCB; NotebookLM e outros para texto sem link, com o caminho em `docs/` entre crases. Links entre arquivos copiados MUST permanecer relativos.

#### Scenario: Link para PDF local
- **WHEN** um README de norma linka `IX_ManualdeTemposdoPix.pdf`
- **THEN** a cópia linka a URL oficial do Manual de Tempos

### Requirement: Validador confere a cópia
`scripts/validar.py` SHALL falhar quando a cópia embutida divergir do que o sincronizador geraria a partir de `docs/`, quando houver link quebrado na cópia, ou quando existir arquivo não `.md` em `assets/documentacao/`, `assets/adrs-pixauto/` ou `assets/normas/`.

#### Scenario: Esqueceu de regenerar
- **WHEN** um doc muda em `docs/` e o sincronizador não roda
- **THEN** `python scripts/validar.py` falha com a mensagem "rode scripts/sincronizar_pixauto.py"

### Requirement: Validador confere vigência
`scripts/validar.py` SHALL avisar quando algum doc da documentação vigente, ADR Pix Automático ou README de norma tiver `revisar_ate` (ou `proxima_revisao_obrigatoria`) anterior à data de execução, e quando `catalogo_spi` divergir entre os docs.

#### Scenario: Material vencido
- **WHEN** o validador roda em 2027-02-02 e um doc tem `revisar_ate: 2027-02-01`
- **THEN** a saída traz um AVISO apontando o arquivo e a data

#### Scenario: Atualização pela metade
- **WHEN** um doc declara `catalogo_spi: 5.14.0` e outro `5.13.2`
- **THEN** a saída traz um AVISO listando os dois valores
