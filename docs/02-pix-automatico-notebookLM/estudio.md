# Itens do Estúdio

Materiais gerados por IA dentro do notebook.

## Inventário

| Item | Tipo | Fontes usadas | Extraído |
|---|---|---|---|
| Relatório Técnico: Análise dos Fluxos de Transação do Sistema Pix | Relatório | 2 | Sim, condensado abaixo |
| Pix Mapa | Mapa mental | 46 | Sim, abaixo |
| Pix Questionário | Teste | 46 | Não |
| Quiz Pix | Teste | 42 | Não |
| Pix Cartões | Cartões didáticos | 46 | Não |
| Pix Automático Revolução Recorrente | Slides | 42 | Não |
| revisao_audio_01 | Áudio (21min06s) | 2 | Não |
| Pix Automático: Fluxos e Mensagens | Infográfico | 2 | Não |
| Pix Automático: Novo Débito Automático | Infográfico | 2 | Não |

## Relatório técnico (condensado)

A parte sobre Pix Automático repete o que está em [01-regras-de-negocio.md](01-regras-de-negocio.md). Abaixo, o que trata do Pix em geral.

### Geração da ordem de pagamento

| Meio | Como funciona |
|---|---|
| Chave Pix | O PSP do pagador consulta o DICT, diretamente ou por um participante com acesso direto, e mostra os dados para confirmação |
| Dados manuais | Agência e conta informadas pelo pagador, sem consulta ao DICT |
| QR Code estático | Contém chave ou dados bancários. O pagador pode informar o valor |
| QR Code dinâmico | Contém uma location. O PSP do pagador busca a cobrança no PSP do recebedor |
| QR Code dinâmico com vencimento | Se o pagador mudar a data, o PSP do recebedor recalcula juros, multa ou desconto |

### Liquidação entre participantes diretos

```mermaid
sequenceDiagram
    participant PP as PSP do pagador
    participant SPI
    participant PR as PSP do recebedor
    PP->>PP: Bloqueia o valor na conta do pagador
    PP->>SPI: pacs.008
    SPI->>SPI: Bloqueia o valor na Conta PI
    SPI->>PR: Transferência pendente
    PR->>PR: Valida a conta e anota o crédito
    PR->>SPI: Confirma
    SPI->>SPI: Transfere entre as Contas PI
    SPI-->>PP: pacs.002
    SPI-->>PR: pacs.002
    PP->>PP: Efetiva o débito
    PR->>PR: Efetiva o crédito
```

- **Participantes indiretos:** o fluxo é o mesmo, intermediado pelo liquidante de cada PSP.
- **Mesmo PSP:** a liquidação é contábil e interna, sem passar pelo SPI.
- **Pix agendado por chave:** na data da liquidação, o PSP consulta o DICT de novo. Se a chave não existir mais ou mudar de titular, cancela a ordem e avisa o pagador.

### Devolução

Espelha o fluxo de pagamento, com os papéis invertidos. O PSP de destino localiza a transação original pelo E2EId e valida o prazo de 90 dias, o valor e a situação da conta.

## Mapa mental "Pix Mapa"

Transcrito da tela.

- **Pix: Regulação e Operação (IN 511 & Pix Automático)**
  - **Processo de Adesão ao Pix**
    - Etapas obrigatórias
      - Pré-cadastral: análise de fila e prioridade
      - Cadastral: envio e aprovação de documentos
      - Homologatória: testes técnicos e funcionais
      - Operação restrita: oferta limitada a usuários
    - Critérios de prioridade
      - Participação obrigatória
      - Instituições autorizadas pelo BCB
      - Data do pedido original
    - Operação restrita
      - Fase 1: 1% a 30% dos usuários
      - Fase 2: 30% a 70% dos usuários
      - Duração: 14 a 56 dias
  - **Modalidades de Participação**
    - Provedor de conta transacional
    - Liquidante especial
    - Iniciador de transação de pagamento (ITP)
    - Instituição usuária
  - **Pix Automático (Funcionalidade)**
    - Regras de liquidação
      - Janela primária: 0h às 8h
      - Retentativa obrigatória: 18h às 21h
      - Fluxo pós-vencimento: até D+7
    - Gestão de consentimento
      - Autorização prévia via QR Code
      - Pagamento recorrente sem autenticação manual
      - Cancelamento a qualquer momento
    - Benefícios
      - Comodidade e pontualidade
      - Segurança contra golpes de boleto
      - Redução de custos e inadimplência
  - **Homologação e Validação**
    - Testes técnicos
      - Conectividade SPI e DICT
      - Validação de QR Codes estáticos e dinâmicos
      - Iniciação via Open Finance
    - Experiência do usuário (UX)
      - Aderência do aplicativo para pessoas naturais
      - Verificação de fluxos e telas de pagamento
    - Segurança cibernética
      - Questionário de autoavaliação anual
      - Mecanismos contra ataques de leitura
      - Logs de auditoria e assinatura digital
  - **Alterações e Atualizações**
    - Mudança na modalidade de participação
    - Forma de acesso ao DICT e SPI
    - Substituição de participante responsável
    - Atualização cadastral no Unicad e Sisbacen
