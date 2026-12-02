# ADRs de time — padrões de codificação

Combinados do time derivados do registro de regras verificáveis do foundry (`skills/revisao-de-codigo-java/references/checklist-*.md`). Cada ADR é do tipo `padrão`, adota os níveis e severidades do registro **sem ajustes** e traz só ID, resumo, nível, severidade e ajustável; a definição completa (como detectar, o que não é violação, prova) fica no checklist de origem.

## Como funciona

- **Status `Proposta`:** a ADR ainda não vale como regra. Quando o time aprovar, mude o `Status` para `Aceita` (o `java-revisor` e o hook de sessão só tratam `Aceita` como regra).
- **Ajustes:** só regras `Ajustável: sim` podem ser ajustadas, na seção "Ajustes do projeto" da ADR, com motivo e dono. Regra `não` (perda de dado, efeito duplicado, segurança, custo sem teto) nunca é ajustada.
- **Code review:** achados citam `ID (ADR-NNNN)`; o gate de PR é [checklist-pr.md](checklist-pr.md).
- **Tecnologia ausente:** regra de tecnologia que o serviço não usa (ex.: `MSG-SQS-*` sem SQS) não se aplica.

## ADRs

| ADR | Assunto | Prefixo | Regras | DEVE/NÃO DEVE | Status |
|---|---|---|---|---|---|
| [ADR-0001](0001-padrao-qualidade-de-codigo.md) | Qualidade de código | `QCJ` | 22 | 3 | Proposta |
| [ADR-0002](0002-padrao-configuracao-e-segredos.md) | Configuração e segredos | `CFG` | 6 | 3 | Proposta |
| [ADR-0003](0003-padrao-estrutura-central.md) | Estrutura central (camadas e portas) | `EST` | 7 | 1 | Proposta |
| [ADR-0004](0004-padrao-erro-nas-bordas.md) | Erro nas bordas (REST, listener, publisher) | `ERR` | 8 | 3 | Proposta |
| [ADR-0005](0005-padrao-mensageria.md) | Mensageria (Kafka, SQS, SNS) | `MSG` | 17 | 8 | Proposta |
| [ADR-0006](0006-padrao-cache.md) | Cache | `CCH` | 7 | 1 | Proposta |
| [ADR-0007](0007-padrao-resiliencia.md) | Resiliência | `RES` | 14 | 6 | Proposta |
| [ADR-0008](0008-padrao-concorrencia.md) | Concorrência | `CON` | 4 | 1 | Proposta |
| [ADR-0009](0009-padrao-runtime-jvm-em-container.md) | Runtime JVM em container | `JVM` | 15 | 2 | Proposta |
| [ADR-0010](0010-padrao-dados.md) | Dados (PostgreSQL e DynamoDB) | `DAD` | 17 | 5 | Proposta |
| [ADR-0011](0011-padrao-aws.md) | AWS | `AWS` | 11 | 4 | Proposta |
| [ADR-0012](0012-padrao-observabilidade.md) | Observabilidade | `OBS` | 8 | 1 | Proposta |
| [ADR-0013](0013-padrao-seguranca.md) | Segurança de aplicação | `SEG` | 11 | 9 | Proposta |
| [ADR-0014](0014-padrao-testes.md) | Testes | `TST` | 8 | 4 | Proposta |
| [ADR-0015](0015-padrao-carga-e-performance.md) | Carga e performance | `CRG` | 7 | 0 | Proposta |
| [ADR-0016](0016-padrao-reducao-de-custo.md) | Redução de custo | `CUS` | 7 | 0 | Proposta |

Total: 169 regras em 16 ADRs.
