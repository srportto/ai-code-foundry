# API Pix: entidades, estados e endpoints

Fonte principal: MPI (Manual de Padrões para Iniciação do Pix). Especificação oficial: <https://github.com/bacen/pix-api>.

A API Pix liga o recebedor ao seu PSP. O Pix Automático **não usa chaves Pix**: trabalha sempre com dados bancários completos.

## Identificadores

| Identificador | Formato (29 caracteres, diferencia maiúsculas) |
|---|---|
| `idRec` | `[R ou C][R ou N]` + agente (8) + `yyyyMMdd` + sequencial (11 alfanuméricos) |
| `idSolicRec` | `SC` + ISPB (8) + `yyyyMMdd` + sequencial (11 alfanuméricos) |

| Prefixo do `idRec` | Origem | Permite retentativa após o vencimento |
|---|---|---|
| `RR` | Pix | Sim |
| `RN` | Pix | Não |
| `CR` | Open Finance | Sim |
| `CN` | Open Finance | Não |

- Pela API Pix só são aceitos identificadores iniciados por `R`.
- Os 8 caracteres do agente são alfanuméricos no MPI e numéricos no Guia. Ver [06-divergencias.md](06-divergencias.md), item 5.

## Entidades

### Rec (recorrência)

| Atributo | Observação |
|---|---|
| `recebedor` | Preenchido pelo PSP recebedor, com os dados cadastrais |
| `calendario` | Data inicial, data final e periodicidade |
| `politicaRetentativa` | `NAO_PERMITE` ou `PERMITE_3R_7D` |
| `ativacao.tipoJornada` | Criado como `AGUARDANDO_DEFINICAO`. Depois recebe o valor vindo da `pain.012`, sem validação |
| `ativacao.dadosJornada.txid` | Cobrança imediata da jornada 3 |
| `encerramento` | `rejeicao` ou `cancelamento`, nunca os dois |
| `atualizacao` | Histórico de status |

### SolicRec (jornada 1)

- `destinatario`: CPF ou CNPJ e conta de destino. Os dados bancários são obrigatórios porque não há chave Pix.
- Depois de recebida pelo PSP pagador, não pode ser corrigida. É preciso cancelar e criar outra.

### CobR (cobrança recorrente)

| Atributo | Observação |
|---|---|
| `recebedor` | Conta de recebimento, informada em toda cobrança. Deve ser do mesmo titular e no mesmo PSP |
| `ajusteDiaUtil` | Padrão `true` |
| `politicaRetentativa` | Cópia da política vigente na Rec |
| `tentativas[]` | Uma entrada por agendamento: original, `RIFL` e `NTAG` |

A única alteração permitida é o cancelamento, até a véspera da primeira liquidação. Para corrigir, cancela-se e cria-se outra com novo `txid`.

## Estados

> No manual, os diagramas de estado são imagens. As transições abaixo foram montadas a partir do texto que os descreve.

### Rec

```mermaid
stateDiagram-v2
    [*] --> CRIADA
    CRIADA --> APROVADA: pagador confirma
    CRIADA --> REJEITADA: pagador recusa (só jornada 1)
    CRIADA --> CANCELADA
    CRIADA --> EXPIRADA: passou da data final
    APROVADA --> CANCELADA: pagador, recebedor ou PSPs
    APROVADA --> EXPIRADA: passou da data final
```

### SolicRec

```mermaid
stateDiagram-v2
    [*] --> CRIADA
    CRIADA --> ENVIADA: pain.009 enviada
    ENVIADA --> RECEBIDA: pain.012 de recebimento
    ENVIADA --> REJEITADA: erro, como conta inexistente
    ENVIADA --> CANCELADA: sem resposta em 1 minuto
    RECEBIDA --> ACEITA: pagador confirma
    RECEBIDA --> REJEITADA: pagador recusa
    RECEBIDA --> EXPIRADA: prazo vencido
    RECEBIDA --> CANCELADA: Rec cancelada, aprovada por outra jornada ou erro
```

### CobR

```mermaid
stateDiagram-v2
    [*] --> CRIADA
    CRIADA --> ATIVA: enviada ao PSP pagador
    CRIADA --> CANCELADA
    ATIVA --> CONCLUIDA: tentativa paga
    ATIVA --> EXPIRADA: tentativas esgotadas
    ATIVA --> REJEITADA: código da pain.014 rejeita a cobrança
    ATIVA --> CANCELADA: pagador ou recebedor
```

### Tentativa (`cobr.tentativas[].status`)

`SOLICITADA` → `AGENDADA` → paga, `EXPIRADA`, `REJEITADA` ou cancelada.

- O detalhe do andamento fica na tentativa. A CobR só muda no desfecho.
- A rejeição de uma tentativa nem sempre rejeita a cobrança. Ver [03-mensageria-e-codigos.md](03-mensageria-e-codigos.md).
- A expiração não é um evento. O PSP recebedor atualiza o estado ao constatar que a data passou.

## Endpoints

| Grupo | Endpoints |
|---|---|
| Rec | `POST /rec`, `GET /rec`, `GET /rec/{idRec}`, `PATCH /rec/{idRec}` |
| RecPayload (público, usado pelo PSP pagador) | `GET /rec/{recUrlAccessToken}` |
| SolicRec | `POST /solicrec`, `GET /solicrec/{idSolicRec}`, `PATCH /solicrec/{idSolicRec}` |
| CobR | `POST /cobr`, `PUT /cobr/{txid}`, `GET /cobr`, `GET /cobr/{txid}`, `PATCH /cobr/{txid}` |
| Retentativa | `POST /cobr/{txid}/retentativa/{data}` |
| Location | `POST /locrec`, `GET /locrec`, `GET /locrec/{id}`, `DELETE /locrec/{id}/idRec` |
| Webhook de recorrência | `PUT`, `GET` e `DELETE /webhookrec` |
| Webhook de cobrança | `PUT`, `GET` e `DELETE /webhookcobr` |

Lista obtida da documentação do Banco Inter, que implementa a API Pix. O MPI confirma os grupos e o endpoint de retentativa. Confira os detalhes na especificação oficial.

## Validações a cargo do PSP recebedor

1. O recebedor da CobR é titular da conta informada.
2. A cobrança é compatível com a recorrência antes de enviar a `pain.013`.
3. Só há uma SolicRec pendente por recorrência.
4. Ao aprovar ou cancelar uma Rec, a SolicRec pendente é cancelada.
5. A retentativa respeita a política (3 datas, 7 dias) e a recorrência a permite.
6. Na jornada 3, a Rec só é aprovada depois de confirmado o pagamento imediato.
7. Pedidos de cancelamento após as 22h da véspera são negados.
