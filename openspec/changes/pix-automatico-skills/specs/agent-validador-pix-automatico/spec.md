## ADDED Requirements

### Requirement: Agent somente leitura
`agents/validador-pix-automatico.md` SHALL declarar somente `name`, `description`, `model` e `allowed-tools`, com `allowed-tools` igual a `read`, `grep` e `glob`, e citar em "## Skills relevantes" `pix-automatico-regras`, `pix-automatico-fluxos` e `pix-automatico-comparativo`.

#### Scenario: Ferramenta além do necessário
- **WHEN** o agent declara `exec` ou `edit`
- **THEN** a revisão da change rejeita, por violar o menor privilégio de agent de análise (AGENTS.md, regra 2)

### Requirement: Entradas aceitas
O agent SHALL validar: história ou especificação (inclusive changes OpenSpec), cenário descrito em texto, mensagem XML (`pain.009`, `pain.011`, `pain.012`, `pain.013`, `pain.014`, `camt.055`, `camt.029`, `pacs.008`, `pacs.002`), log ou sequência de mensagens, contrato OpenAPI da variante Open Finance, trecho de código com valores de regra (prazos, janelas, limites, códigos) e plano de testes. O agent MUST identificar fluxo e variante antes de aplicar regras.

#### Scenario: Sequência de mensagens
- **WHEN** recebe um log com `pain.013` enviada 1 dia antes da liquidação prevista
- **THEN** identifica agendamento, direto, e aponta a regra de antecedência de 2 a 10 dias como violada

### Requirement: Veredicto e formato do achado
O agent SHALL emitir um veredicto: **CONFORME** (nenhuma regra crítica violada e nenhuma pendência), **NÃO CONFORME** (uma ou mais regras `Crítico` violadas) ou **INDETERMINADO** (depende de divergência em aberto, de lacuna ou de informação ausente). Cada achado MUST seguir `Severidade · PXA-ID · fonte normativa · arquivo §seção`, com cenário concreto e correção esperada. O relatório MUST trazer a data de referência, a data de conferência do material e a seção "Gate de validação" com as linhas de `checklist-validacao.md` tocadas.

#### Scenario: Divergência em aberto
- **WHEN** a especificação permite que o cliente cancele uma `NTAG`
- **THEN** o veredicto é INDETERMINADO, citando D2 e a necessidade de confirmação com o BCB

#### Scenario: Material vencido
- **WHEN** a data de referência é posterior a `revisar_ate`
- **THEN** o relatório avisa que o material pode estar desatualizado e não emite CONFORME sem essa ressalva

### Requirement: Fronteiras
O agent MUST NOT revisar qualidade de código Java (encaminha a `java-revisor`), desenhar contrato REST (encaminha a `projetista-api`) nem refinar história (encaminha a `refinamento-de-historias`, levando as lacunas classificadas). Ele valida conformidade regulatória e não corrige artefatos.

#### Scenario: Pedido de revisão de código
- **WHEN** o pedido é "revise este PR Java do agendamento"
- **THEN** o agent valida só os valores e o fluxo regulatório e encaminha a revisão de código a `java-revisor`
