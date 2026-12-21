---
documento: Manual Operacional do Diretório de Identificadores de Contas Transacionais (DICT)
versao_vigente: "8.5"
data_da_versao: "2026-09-01, com parte das regras em vigor desde 2026-10-26"
proxima_versao: nenhuma publicada
verificado_em: 2026-12-20T09:45:28-03:00
fonte: https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/X_ManualOperacionaldoDICT.pdf
leitura: regras de todas as seções; os fluxos passo a passo com acesso indireto foram só conferidos por amostragem
---

# Manual Operacional do DICT

Define como registrar, consultar e mover chaves Pix, e como contestar fraudes pelo MED.

- **Documento oficial:** [PDF da versão 8.5](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/X_ManualOperacionaldoDICT.pdf) (146 páginas)
- **Prazos de cada etapa:** [Manual de Tempos do Pix](../09-manual-de-tempos-do-pix/README.md)
- **Lista de participantes:** [participantes do Pix](https://www.bcb.gov.br/estabilidadefinanceira/pix-participantes)
- **Cópia local da versão vigente:** PDF (`docs/00-normas-gerais-vigentes/10-manual-operacional-do-dict/X_ManualOperacionaldoDICT.pdf`)

# Chaves

## Tipos e limites

| Tipo | Formato |
|---|---|
| CPF | 11 dígitos |
| CNPJ | 14 caracteres, **alfanumérico** |
| Celular | Padrão internacional, como `+5561912345678` |
| E-mail | Até 77 caracteres |
| Aleatória | UUID gerado pelo DICT |

Cada conta aceita até **5 chaves** (pessoa física) ou **20 chaves** (pessoa jurídica), qualquer que seja o número de titulares.

## Validações antes do registro

| O que validar | Regra |
|---|---|
| Posse de CPF ou CNPJ | Deve ser o mesmo da conta |
| Posse de celular ou e-mail | Código enviado ao contato e confirmado em ambiente autenticado |
| Situação na Receita, pessoa física | Irregular se suspensa, cancelada, de titular falecido ou nula |
| Situação na Receita, pessoa jurídica | Irregular se suspensa, inapta, baixada ou nula, com exceções para inapta e MEI suspenso |
| Nome, pessoa física | Nome civil completo. Nome social só se constar no CPF |
| Nome, pessoa jurídica | Razão social. Nome fantasia só se constar no CNPJ |

Na pessoa física, nomes do meio podem ser abreviados a uma letra. O primeiro nome e o último sobrenome, não. Na pessoa jurídica, nenhuma abreviação é aceita.

Se a chave for excluída por situação irregular na Receita, use o motivo `RFB_VALIDATION`. Se for por fraude, use `FRAUD`. O usuário deve ser avisado na hora, com o motivo.

## Chave bloqueada pela Justiça

O DICT responde `EntryBlocked` (HTTP 400) a consulta, alteração, exclusão, portabilidade e reivindicação. O PSP deve bloquear a chave também na base interna.

## Portabilidade e reivindicação de posse

| | Portabilidade | Reivindicação de posse |
|---|---|---|
| Quando usar | Mesmo titular, outro PSP | Outro titular |
| Prazo para o doador responder | 7 dias | 7 dias |
| **Se o doador não responder** | **O pedido é cancelado** | **O pedido é confirmado** |
| Período extra | Não há | Mais 7 dias, em que o doador ainda pode validar a posse |
| Limite final | Não há | 30 dias para o novo dono validar a posse, ou o pedido é cancelado |

- Enquanto o pedido está aberto, a chave não pode ser registrada nem excluída.
- Quem tem acesso direto consulta a lista de pedidos **pelo menos uma vez por minuto**.

# Consulta de chave

Só estes dados podem aparecer para quem consulta:

- nome completo ou nome empresarial, e nome fantasia, se houver;
- CPF mascarado (`***.777.888-**`) ou CNPJ;
- a própria chave;
- nome do PSP do recebedor, opcional.

Agência, conta e os demais dados são de uso exclusivo do PSP.

## Caches

| Cache | Regra |
|---|---|
| Resposta de consulta | Só para chaves de pessoa jurídica, por até 180 segundos |
| Existência de chave | Só o hash (SHA-256 ou mais forte) e datas. Até 30 dias, se vier de consulta para Pix, portabilidade ou reivindicação. Uso interno, nunca oferecido a usuários |

## Limite de consultas

Cada usuário e cada PSP tem um balde de fichas. Consulta gasta ficha, e pagamento concluído devolve. Com o balde vazio, o DICT responde HTTP 429.

| | Pessoa física | Pessoa jurídica | PSP |
|---|---|---|---|
| Tamanho do balde | 100 | 1.000 | 50 a 50.000, conforme a categoria |
| Reposição por minuto | 2 | 20 | 2 a 25.000 |
| Gasto por consulta válida | 1 | 1 | 1 |
| **Gasto por chave inexistente** | **20** | **20** | **3** |
| Devolução por ordem de pagamento | 1 | 2 | 1 |

Usuários têm dois baldes: um para celular e e-mail, outro para CPF, CNPJ e chave aleatória.

| Categoria do PSP | A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|---|
| Tamanho | 50.000 | 40.000 | 30.000 | 16.000 | 5.000 | 500 | 250 | 50 |
| Reposição por minuto | 25.000 | 20.000 | 15.000 | 8.000 | 2.500 | 250 | 25 | 2 |

O campo `PI-PayerId` deve trazer o CPF ou CNPJ de quem vai pagar, o mesmo da ordem de pagamento.

## Proteção contra varredura

O PSP deve:

1. permitir consulta só em ambiente autenticado;
2. ter limite próprio, igual ou mais restritivo que o do DICT;
3. acompanhar consultas por ordem enviada. Valores perto de 2 ou mais sugerem anomalia;
4. acompanhar a taxa de chaves inexistentes. Acima de 7% no PSP, ou 20% em usuário com 100 consultas em 24 horas, é suspeito;
5. bloquear o usuário em caso de suspeita fundada;
6. avisar o BCB de imediato em ataque confirmado: `pix-operacional@bcb.gov.br`.

Os percentuais são referências do manual, não limites fixos. Para checar chaves em lote, use `checkKeys`, exclusivo do PSP.

## Limites das principais operações da API

| Operação | Por minuto | Balde |
|---|---|---|
| Criar ou excluir chave | 800 | 1.200 |
| Alterar chave | 600 | 600 |
| Movimentar portabilidade ou reivindicação | 1.200 | 36.000 |
| Listar portabilidades e reivindicações, com filtro de papel | 40 | 200 |
| Movimentar notificação de infração | 1.200 | 36.000 |
| Movimentar solicitação de devolução | 2.400 | 72.000 |
| `checkKeys` | 70 | 70 |
| Estatísticas por pessoa | 12.000 | 36.000 |

## Sincronismo

O PSP guarda um CID (hash de 256 bits) por chave e calcula um VSync por tipo de chave. São cinco VSyncs. Se o DICT responder que há divergência, o PSP corrige e envia de novo. O [Manual de Tempos](../09-manual-de-tempos-do-pix/README.md) define a frequência.

# MED: recuperação de valores

Toda contestação por fraude passa pela **Recuperação de Valores**, que segue o dinheiro também nas contas seguintes.

```mermaid
flowchart TD
    A[Cliente contesta ou PSP suspeita de fraude] --> B{Até 80 dias da transação?}
    B -- Não --> C[PSP rejeita e avisa o cliente]
    B -- Sim --> D[PSP abre a Recuperação de Valores no DICT]
    D --> E[DICT rastreia e prioriza as transações]
    E --> F[Cada PSP recebedor bloqueia o saldo na hora]
    F --> G{PSP recebedor analisa em até 7 dias}
    G -- Rejeita --> H[Desbloqueia. DICT cancela as notificações que perderam conexão]
    G -- Aceita --> I[Marca a fraude e mantém o bloqueio]
    I --> J{PSP que abriu inicia a devolução em até 72 horas?}
    J -- Não --> K[DICT encerra o caso]
    J -- Sim --> L[DICT pede as devoluções em sequência]
    L --> M[Valores voltam ao pagador original]
```

## Regras

| Tema | Regra |
|---|---|
| Quem abre | O PSP do pagador, assim que houver suspeita ou reclamação. A análise do mérito vem depois |
| Prazo de contestação | **80 dias**, para pagamento e para devolução |
| Quantas vezes | Uma por transação, mesmo se a anterior foi cancelada |
| Bloqueio | Imediato, até o valor pedido. Se faltar saldo, bloquear novas entradas |
| Conta sem saldo | Aceitar mesmo assim, se houve fraude, para permitir a devolução nas contas seguintes |
| Efeito do aceite | Marca o recebedor com fraude, ainda que não haja devolução |
| Devolução da transação original | `pacs.004` |
| Devolução de transação seguinte | `pacs.008` com finalidade `IPRT` e o próprio PSP como pagador |
| Desbloqueio | Só após rejeitar, concluir a devolução, ou se o caso for cancelado ou encerrado |
| Monitorar a conta depois | Não é mais necessário |
| Cancelamento | Só por quem abriu, a qualquer momento e de forma definitiva. Os valores recebidos devem ser devolvidos, se houver saldo |

A camada da transação vem em `TransactionDepth`: 1 é a transação original, 2 a seguinte, e assim por diante.

## Estados

`CREATED` → `TRACKED` → `AWAITING_ANALYSIS` → `ANALYSED` → `REFUNDING` → `COMPLETED`. Também pode terminar em `CANCELLED`.

O PSP acompanha pelo serviço `ListEventNotifications`, que guarda os eventos por 7 dias.

## Causas e tipos de fraude

| Causa (`SituationType`) | Situação |
|---|---|
| `scam` | Golpe ou estelionato |
| `account_takeover` | Transação sem autenticação do pagador |
| `coercion` | Coerção ou extorsão |
| `fraudulent_access` | Terceiro acessou e autenticou |
| `other` | Outros. Exige descrição. Obrigatório ao contestar uma devolução |

| Tipo (`FraudType`) | Situação do recebedor |
|---|---|
| `application_fraud` | Conta aberta com documentos de outra pessoa |
| `mule_account` | Conta-laranja |
| `scammer_account` | Conta do próprio fraudador |
| `other` | Outros. Exige descrição |

## Transações liquidadas fora do SPI

Se forem rastreáveis, seguem o mesmo processo. Se não forem, o PSP ou o liquidante em comum resolve por fora do DICT, com as mesmas regras do MED. Confirmada a fraude, o recebedor deve ser marcado no DICT.

# Devoluções sem fraude

| Motivo | Quando | Como |
|---|---|---|
| Falha operacional (`operational_flaw`) | Erro do PSP do pagador que causou prejuízo ao cliente, como duplicidade ou valor errado. Até 90 dias | `pacs.004`. Não vale para chave digitada errada pelo cliente nem para golpe |
| **Erro no Pix Automático (`pix_automatico`)** | Sem autorização válida, cobrança fora da autorização ou falha operacional | Ver abaixo |

### Erro no Pix Automático

1. O PSP do pagador devolve ao cliente com **recursos próprios**, descontado o que já voltou.
2. Depois, pede o ressarcimento no DICT.
3. Se houver saldo na conta do recebedor, o PSP dele paga com `pacs.008`, finalidade `REFU`, em favor do **CNPJ do PSP do pagador**.

Nos dois motivos, não é preciso abrir notificação de infração.

# Marcação de fraude e estatísticas

- `CreateFraudMarker` marca um **cliente do próprio PSP**, sem pedir devolução. Informe a chave sempre que for conhecida.
- As estatísticas trazem fraudes confirmadas em 90 dias, 12 meses e 60 meses, com até 12 horas de atraso.
- São de uso interno. É proibido oferecê-las a usuários.
- Excluir ou mover a chave não apaga o histórico de fraude.

# O que mudou nas últimas versões

| Versão | Vigência | Mudança |
|---|---|---|
| 8.5 | 26/10/2026 | Campo `TransactionDepth` na notificação de infração |
| 8.5 | 01/09/2026 | Contestação de devolução em até 80 dias |
| 8.4 | 01/07/2026 | CNPJ alfanumérico. Fim do monitoramento da conta após a devolução |
| 8.3 | 09/06/2026 | Rejeição cancela as notificações que perderam conexão |
| 8.2 | 11/05/2026 | Infração para devolução só pela Recuperação de Valores |
| 8.1 | 02/02/2026 | Ajustes gerais na Recuperação de Valores |
| 8.0 | 23/11/2025 | Criação da Recuperação de Valores e das notificações de eventos |
