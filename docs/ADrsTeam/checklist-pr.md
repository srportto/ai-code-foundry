# Checklist de PR — regras obrigatórias do time

Gerado a partir das ADRs de `docs/ADrsTeam`. Contém **só** regras `DEVE` / `NÃO DEVE` (Crítico): qualquer caixa não marcada bloqueia o merge. Regras `DEVERIA` e `RECOMENDADO` ficam nas ADRs.

Em comentário de PR, cite o ID e a ADR: `viola <ID> (ADR-NNNN)`.

## 01 Qualidade de código — ADR-0001

- [ ] `QCJ-OPT-01` — DEVE: `Optional` é consumido com `orElse`/`orElseThrow`/`map`, nunca com `get()` sem checagem (ADR-0001)
- [ ] `QCJ-REC-01` — DEVE: Recurso `AutoCloseable` aberto no método é fechado com try-with-resources (ADR-0001)
- [ ] `QCJ-ENT-01` — DEVE: Classe `@SpringBootApplication` mantém `public static void main(String[] args)` (ADR-0001)

## 02 Configuração e segredos — ADR-0002

- [ ] `CFG-DEF-01` — NÃO DEVE: Placeholder com default em configuração ativa em produção (ADR-0002)
- [ ] `CFG-PRF-01` — NÃO DEVE: Manifest de produção sem `SPRING_PROFILES_ACTIVE` quando há `spring.profiles.default` (ADR-0002)
- [ ] `CFG-ACT-01` — NÃO DEVE: Actuator expondo `env`, `configprops`, `heapdump` ou `*` sem proteção (ADR-0002)

## 03 Estrutura central (camadas e portas) — ADR-0003

- [ ] `EST-DEP-01` — DEVE: Dependência aponta para dentro: `domain` não importa `org.springframework.*` nem `jakarta.persistence.*`; `application` não importa `jakarta.servlet.*` nem Spring Data (ADR-0003)

## 04 Erro nas bordas (REST, listener, publisher) — ADR-0004

- [ ] `ERR-HTTP-01` — DEVE: Status pela origem do erro: 400 sintaxe (JSON ilegível, header ausente, tipo incompatível); 422 validação de campo (`@Valid`, `ConstraintViolation`) e regra de negócio (`BusinessException`); 413 corpo acima do limite; 500 técnico sem vazar causa (ADR-0004)
- [ ] `ERR-CAU-01` — DEVE: Exceção relançada preserva a causa e diz o que estava sendo feito, com id da operação (ADR-0004)
- [ ] `ERR-MSG-01` — DEVE: Falha de consumo passa por um ponto central que decide confirmar, reentregar ou quarentenar (ADR-0004)

## 05 Mensageria (Kafka, SQS, SNS) — ADR-0005

- [ ] `MSG-ACK-01` — DEVE: Ack/commit só depois do efeito durável ou da cópia durável em quarentena — senão há perda silenciosa (ADR-0005)
- [ ] `MSG-SQS-01` — DEVE: Toda fila SQS nasce com DLQ e `RedrivePolicy`, inclusive local (Floci) (ADR-0005)
- [ ] `MSG-VOO-01` — DEVE: Trabalho em voo é limitado e o poll é mantido (`pause`/`resume`) dentro de `max.poll.interval.ms` (ADR-0005)
- [ ] `MSG-DSC-01` — NÃO DEVE: Descartar (confirmar sem destino) mensagem inválida ou não processável sem cópia durável em quarentena (ADR-0005)
- [ ] `MSG-KAF-01` — DEVE: Offset confirmado é só o do último registro concluído em sequência; sem auto-commit quando o processamento é assíncrono (ADR-0005)
- [ ] `MSG-KAF-02` — DEVE: Produtor com `acks=all` e tópico com `replication.factor=3` e `min.insync.replicas` ≥ 2 (ADR-0005)
- [ ] `MSG-OUT-01` — DEVE: Evento de domínio é gravado na outbox na mesma transação do efeito e publicado por um relay (ADR-0005)
- [ ] `MSG-SNS-01` — DEVE: Assinatura SQS de tópico SNS tem DLQ própria (`redrive_policy` na assinatura) (ADR-0005)

## 06 Cache — ADR-0006

- [ ] `CCH-SRC-01` — NÃO DEVE: Usar o cache como fonte de decisão de negócio crítica (saldo, estoque, autorização de pagamento) (ADR-0006)

## 07 Resiliência — ADR-0007

- [ ] `RES-FIL-01` — DEVE: Fila, buffer ou executor tem capacidade explícita — sem limite, o pico vira `OutOfMemoryError` e latência ilimitada (ADR-0007)
- [ ] `RES-ESP-01` — DEVE: Espera e chamada remota têm timeout — dependência lenta prende threads/conexões até esgotar (ADR-0007)
- [ ] `RES-RTY-01` — DEVE: Retry é limitado, com backoff + jitter, só para erro transitório e em uma camada — senão amplifica a carga sobre quem já falha (ADR-0007)
- [ ] `RES-IDP-01` — DEVE: Efeito sujeito a repetição (cobrança, pedido, evento) tem idempotência persistida na transação do efeito (ADR-0007)
- [ ] `RES-FBK-01` — NÃO DEVE: Fallback inventar sucesso de negócio (pagamento "aprovado", estoque "reservado") (ADR-0007)
- [ ] `RES-QTA-01` — DEVE: Quota distribuída usa operação atômica no coordenador, identidade confiável e comportamento definido quando o limitador falha (ADR-0007)

## 08 Concorrência — ADR-0008

- [ ] `CON-PRM-01` — DEVE: Permissão/recurso de concorrência só é liberado no fim do trabalho assíncrono (ADR-0008)

## 09 Runtime JVM em container — ADR-0009

- [ ] `JVM-PRB-03` — NÃO DEVE: Deployment sem `livenessProbe` e `readinessProbe` separadas (ADR-0009)
- [ ] `JVM-SIG-01` — NÃO DEVE: `ENTRYPOINT` em exec form ou script com `exec java`, para o SIGTERM chegar à JVM (ADR-0009)

## 10 Dados (PostgreSQL e DynamoDB) — ADR-0010

- [ ] `DAD-UNQ-01` — DEVE: Unicidade é arbitrada por unique constraint na migration, não por `existsBy` seguido de `save` (ADR-0010)
- [ ] `DAD-RPL-01` — NÃO DEVE: Ler de réplica para decisão de negócio ou para read-your-writes (ADR-0010)
- [ ] `DAD-DDB-01` — NÃO DEVE: `Scan` no código da aplicação; acesso só por `GetItem`/`Query` em chave ou GSI (ADR-0010)
- [ ] `DAD-DDB-03` — DEVE: Criação única e atualização concorrente usam escrita condicional (`attribute_not_exists` ou versão) (ADR-0010)
- [ ] `DAD-DDB-04` — DEVE: `BatchWriteItem`/`BatchGetItem` reprocessa `UnprocessedItems`/`UnprocessedKeys` com backoff e limite de tentativas (ADR-0010)

## 11 AWS — ADR-0011

- [ ] `AWS-IAM-01` — NÃO DEVE: Policy da aplicação com `Action` ou `Resource` curinga (ADR-0011)
- [ ] `AWS-S3-01` — NÃO DEVE: Bucket S3 sem bloqueio de acesso público (ADR-0011)
- [ ] `AWS-NET-01` — NÃO DEVE: Serviço atrás de API Gateway exposto por LB ou IP público que contorne o gateway (ADR-0011)
- [ ] `AWS-NET-02` — NÃO DEVE: Security group do serviço aceitando entrada de `0.0.0.0/0` (ou `::/0`) (ADR-0011)

## 12 Observabilidade — ADR-0012

- [ ] `OBS-LOG-01` — NÃO DEVE: Logar dado sensível (senha, token, CPF, cartão, payload com PII), em qualquer nível (ADR-0012)

## 13 Segurança de aplicação — ADR-0013

- [ ] `SEG-SQL-01` — NÃO DEVE: Concatenar entrada em SQL, JPQL ou HQL (ADR-0013)
- [ ] `SEG-SEN-01` — NÃO DEVE: Senha armazenada em texto puro, encriptada de forma reversível ou com hash fraco (MD5, SHA-1, SHA-256 sem custo) (ADR-0013)
- [ ] `SEG-SEC-01` — NÃO DEVE: Segredo ou credencial no código ou em configuração versionada (ADR-0013)
- [ ] `SEG-COR-01` — NÃO DEVE: `allowedOrigins("*")` (ou padrão curinga) com `allowCredentials(true)` (ADR-0013)
- [ ] `SEG-CSR-01` — NÃO DEVE: `csrf.disable()` com autenticação por cookie de sessão (ADR-0013)
- [ ] `SEG-JWT-01` — DEVE: JWT validado por assinatura com algoritmo fixo, `exp`, `iss` e `aud` (ADR-0013)
- [ ] `SEG-SSR-01` — NÃO DEVE: Chamar URL de saída vinda do cliente sem allowlist de destinos (ADR-0013)
- [ ] `SEG-ACL-01` — NÃO DEVE: Acessar recurso pelo id da URL sem verificar o dono pelo usuário do token (IDOR) (ADR-0013)
- [ ] `SEG-DSR-01` — NÃO DEVE: Desserializar dado do cliente com serialização Java (`ObjectInputStream`, `readObject`) (ADR-0013)

## 14 Testes — ADR-0014

- [ ] `TST-EVD-01` — DEVE: Veredicto exige evidência executada por categoria (compilação, unitários, integração, carga) com comando e contagem; `-DskipTests` nunca aprova (ADR-0014)
- [ ] `TST-EVD-02` — DEVE: Proteção de resiliência é provada nas três famílias: concorrência, falha e recuperação (ADR-0014)
- [ ] `TST-EVD-03` — DEVE: Perfil de integração sem Docker termina em falha; ausência de infraestrutura nunca vira verde (ADR-0014)
- [ ] `TST-MCK-01` — DEVE: Teste Spring Boot 4 usa `@MockitoBean`/`@MockitoSpyBean`; `@MockBean`/`@SpyBean` foram removidos (ADR-0014)
