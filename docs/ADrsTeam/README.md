# ADRs de time — padrões de codificação

Combinados do time derivados do registro de regras verificáveis do foundry (`skills/revisao-de-codigo-java/references/checklist-*.md`). Cada ADR é do tipo `padrão`, adota os níveis e severidades do registro **sem ajustes** e traz só ID, resumo, nível, severidade e ajustável; a definição completa (como detectar, o que não é violação, prova) fica no checklist de origem.

## Como funciona

- **Status `Aceita`:** as ADRs estão em vigor. O `java-revisor` e o hook de sessão só tratam como regra ADR `Aceita`; ADR `Substituída` ou `Descontinuada` é ignorada.
- **Ajustes:** só regras `Ajustável: sim` podem ser ajustadas, **por uma ADR do projeto** que cite `ID (ADR-TIME-NNNN)` (seção "Ajustes do projeto"), com motivo e dono. Regra `não` (perda de dado, efeito duplicado, segurança, custo sem teto) nunca é ajustada. Precedência: ADR do projeto > ADR de time > registro.
- **Code review:** achados citam `ID (ADR-TIME-NNNN)` (ADR de time) ou `ID (ADR-NNNN)` (ADR do projeto); o gate de PR é [checklist-pr.md](checklist-pr.md). Uma cópia destas ADRs vai embutida na skill `revisao-de-codigo-java` (`assets/adrs-time/`).
- **Tecnologia ausente:** regra de tecnologia que o serviço não usa (ex.: `MSG-SQS-*` sem SQS) não se aplica.

## ADRs

| ADR | Assunto | Prefixo | Regras | DEVE/NÃO DEVE | Status |
|---|---|---|---|---|---|
| [ADR-TIME-0001](0001-padrao-qualidade-de-codigo.md) | Qualidade de código | `QCJ` | 22 | 3 | Aceita |
| [ADR-TIME-0002](0002-padrao-configuracao-e-segredos.md) | Configuração e segredos | `CFG` | 6 | 3 | Aceita |
| [ADR-TIME-0003](0003-padrao-estrutura-central.md) | Estrutura central (camadas e portas) | `EST` | 7 | 1 | Aceita |
| [ADR-TIME-0004](0004-padrao-erro-nas-bordas.md) | Erro nas bordas (REST, listener, publisher) | `ERR` | 8 | 3 | Aceita |
| [ADR-TIME-0005](0005-padrao-mensageria.md) | Mensageria (Kafka, SQS, SNS) | `MSG` | 17 | 8 | Aceita |
| [ADR-TIME-0006](0006-padrao-cache.md) | Cache | `CCH` | 7 | 1 | Aceita |
| [ADR-TIME-0007](0007-padrao-resiliencia.md) | Resiliência | `RES` | 14 | 6 | Aceita |
| [ADR-TIME-0008](0008-padrao-concorrencia.md) | Concorrência | `CON` | 4 | 1 | Aceita |
| [ADR-TIME-0009](0009-padrao-runtime-jvm-em-container.md) | Runtime JVM em container | `JVM` | 16 | 2 | Aceita |
| [ADR-TIME-0010](0010-padrao-dados.md) | Dados (PostgreSQL e DynamoDB) | `DAD` | 18 | 6 | Aceita |
| [ADR-TIME-0011](0011-padrao-aws.md) | AWS | `AWS` | 11 | 4 | Aceita |
| [ADR-TIME-0012](0012-padrao-observabilidade.md) | Observabilidade | `OBS` | 9 | 1 | Aceita |
| [ADR-TIME-0013](0013-padrao-seguranca.md) | Segurança de aplicação | `SEG` | 14 | 10 | Aceita |
| [ADR-TIME-0014](0014-padrao-testes.md) | Testes | `TST` | 8 | 4 | Aceita |
| [ADR-TIME-0015](0015-padrao-carga-e-performance.md) | Carga e performance | `CRG` | 7 | 0 | Aceita |
| [ADR-TIME-0016](0016-padrao-reducao-de-custo.md) | Redução de custo | `CUS` | 7 | 0 | Aceita |

Total: 175 regras em 16 ADRs.
