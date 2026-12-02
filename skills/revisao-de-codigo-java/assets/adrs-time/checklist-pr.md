# Checklist de PR — regras obrigatórias do time

Gerado a partir das ADRs de time (`Aceita`) de `docs/ADrsTeam`. Contém **só** regras `DEVE` / `NÃO DEVE` (Crítico): qualquer caixa não marcada bloqueia o merge. Regras `DEVERIA` e `RECOMENDADO` ficam nas ADRs. Regra de tecnologia que o serviço não usa (ex.: `MSG-SQS-*` sem SQS) não se aplica.

Em comentário de PR, cite o ID e a ADR: `viola <ID> (ADR-TIME-NNNN)`.

## 01 Qualidade de código — ADR-TIME-0001

- [ ] `QCJ-OPT-01` — DEVE: `Optional` é consumido com `orElse`/`orElseThrow`/`map`, nunca com `get()` sem checagem (ADR-TIME-0001)
- [ ] `QCJ-REC-01` — DEVE: Recurso `AutoCloseable` aberto no método é fechado com try-with-resources (ADR-TIME-0001)
- [ ] `QCJ-ENT-01` — DEVE: Classe `@SpringBootApplication` mantém `public static void main(String[] args)` (ADR-TIME-0001)

## 02 Configuração e segredos — ADR-TIME-0002

- [ ] `CFG-DEF-01` — NÃO DEVE: Placeholder com default em configuração ativa em produção (ADR-TIME-0002)
- [ ] `CFG-PRF-01` — NÃO DEVE: Manifest de produção sem `SPRING_PROFILES_ACTIVE` quando há `spring.profiles.default` (ADR-TIME-0002)
- [ ] `CFG-ACT-01` — NÃO DEVE: Actuator expondo `env`, `configprops`, `heapdump` ou `*` sem proteção (ADR-TIME-0002)

## 03 Estrutura central (camadas e portas) — ADR-TIME-0003

- [ ] `EST-DEP-01` — DEVE: Dependência aponta para dentro: `domain` não importa `org.springframework.*` nem `jakarta.persistence.*`; `application` não importa `jakarta.servlet.*` nem Spring Data (ADR-TIME-0003)

## 04 Erro nas bordas (REST, listener, publisher) — ADR-TIME-0004

- [ ] `ERR-HTTP-01` — DEVE: Status pela origem do erro: 400 sintaxe (JSON ilegível, header ausente, tipo incompatível); 422 validação de campo (`@Valid`, `ConstraintViolation`) e regra de negócio (`BusinessException`); 413 corpo acima do limite; 500 técnico sem vazar causa (ADR-TIME-0004)
- [ ] `ERR-CAU-01` — DEVE: Exceção relançada preserva a causa e diz o que estava sendo feito, com id da operação (ADR-TIME-0004)
- [ ] `ERR-MSG-01` — DEVE: Falha de consumo passa por um ponto central que decide confirmar, reentregar ou quarentenar (ADR-TIME-0004)

## 05 Mensageria (Kafka, SQS, SNS) — ADR-TIME-0005

- [ ] `MSG-ACK-01` — DEVE: Ack/commit só depois do efeito durável ou da cópia durável em quarentena — senão há perda silenciosa (ADR-TIME-0005)
- [ ] `MSG-SQS-01` — DEVE: Toda fila SQS nasce com DLQ e `RedrivePolicy`, inclusive local (Floci) (ADR-TIME-0005)
- [ ] `MSG-VOO-01` — DEVE: Trabalho em voo é limitado e o poll é mantido (`pause`/`resume`) dentro de `max.poll.interval.ms` (ADR-TIME-0005)
- [ ] `MSG-DSC-01` — NÃO DEVE: Descartar (confirmar sem destino) mensagem inválida ou não processável sem cópia durável em quarentena (ADR-TIME-0005)
- [ ] `MSG-KAF-01` — DEVE: Offset confirmado é só o do último registro concluído em sequência; sem auto-commit quando o processamento é assíncrono (ADR-TIME-0005)
- [ ] `MSG-KAF-02` — DEVE: Produtor com `acks=all` e tópico com `replication.factor=3` e `min.insync.replicas` ≥ 2 (ADR-TIME-0005)
- [ ] `MSG-OUT-01` — DEVE: Evento de domínio é gravado na outbox na mesma transação do efeito e publicado por um relay (ADR-TIME-0005)
- [ ] `MSG-SNS-01` — DEVE: Assinatura SQS de tópico SNS tem DLQ própria (`redrive_policy` na assinatura) (ADR-TIME-0005)

## 06 Cache — ADR-TIME-0006

- [ ] `CCH-SRC-01` — NÃO DEVE: Usar o cache como fonte de decisão de negócio crítica (saldo, estoque, autorização de pagamento) (ADR-TIME-0006)

## 07 Resiliência — ADR-TIME-0007

- [ ] `RES-FIL-01` — DEVE: Fila, buffer ou executor tem capacidade explícita — sem limite, o pico vira `OutOfMemoryError` e latência ilimitada (ADR-TIME-0007)
- [ ] `RES-ESP-01` — DEVE: Espera e chamada remota têm timeout — dependência lenta prende threads/conexões até esgotar (ADR-TIME-0007)
- [ ] `RES-RTY-01` — DEVE: Retry é limitado, com backoff + jitter, só para erro transitório e em uma camada — senão amplifica a carga sobre quem já falha (ADR-TIME-0007)
- [ ] `RES-IDP-01` — DEVE: Efeito sujeito a repetição (cobrança, pedido, evento) tem idempotência persistida na transação do efeito (ADR-TIME-0007)
- [ ] `RES-FBK-01` — NÃO DEVE: Fallback inventar sucesso de negócio (pagamento "aprovado", estoque "reservado") (ADR-TIME-0007)
- [ ] `RES-QTA-01` — DEVE: Quota distribuída usa operação atômica no coordenador, identidade confiável e comportamento definido quando o limitador falha (ADR-TIME-0007)

## 08 Concorrência — ADR-TIME-0008

- [ ] `CON-PRM-01` — DEVE: Permissão/recurso de concorrência só é liberado no fim do trabalho assíncrono (ADR-TIME-0008)

## 09 Runtime JVM em container — ADR-TIME-0009

- [ ] `JVM-PRB-03` — NÃO DEVE: Deployment sem `livenessProbe` e `readinessProbe` separadas (ADR-TIME-0009)
- [ ] `JVM-SIG-01` — NÃO DEVE: `ENTRYPOINT` em shell form ou script sem `exec java` (o shell vira PID 1 e o SIGTERM não chega à JVM) (ADR-TIME-0009)

## 10 Dados (PostgreSQL e DynamoDB) — ADR-TIME-0010

- [ ] `DAD-UNQ-01` — DEVE: Unicidade é arbitrada por unique constraint na migration, não por `existsBy` seguido de `save` (ADR-TIME-0010)
- [ ] `DAD-RPL-01` — NÃO DEVE: Ler de réplica para decisão de negócio ou para read-your-writes (ADR-TIME-0010)
- [ ] `DAD-DDB-01` — NÃO DEVE: `Scan` no código da aplicação; acesso só por `GetItem`/`Query` em chave ou GSI (ADR-TIME-0010)
- [ ] `DAD-DDB-03` — DEVE: Criação única e atualização concorrente usam escrita condicional (`attribute_not_exists` ou versão) (ADR-TIME-0010)
- [ ] `DAD-DDB-04` — DEVE: `BatchWriteItem`/`BatchGetItem` reprocessa `UnprocessedItems`/`UnprocessedKeys` com backoff e limite de tentativas (ADR-TIME-0010)
- [ ] `DAD-DDL-01` — NÃO DEVE: Schema em produção só por migration versionada: sem `spring.jpa.hibernate.ddl-auto` `update`/`create`/`create-drop` fora de perfil local/test (ADR-TIME-0010)

## 11 AWS — ADR-TIME-0011

- [ ] `AWS-IAM-01` — NÃO DEVE: Policy da aplicação com `Action` ou `Resource` curinga (ADR-TIME-0011)
- [ ] `AWS-S3-01` — NÃO DEVE: Bucket S3 sem bloqueio de acesso público (ADR-TIME-0011)
- [ ] `AWS-NET-01` — NÃO DEVE: Serviço atrás de API Gateway exposto por LB ou IP público que contorne o gateway (ADR-TIME-0011)
- [ ] `AWS-NET-02` — NÃO DEVE: Security group do serviço aceitando entrada de `0.0.0.0/0` (ou `::/0`) (ADR-TIME-0011)

## 12 Observabilidade — ADR-TIME-0012

- [ ] `OBS-LOG-01` — NÃO DEVE: Logar dado sensível (senha, token, CPF, cartão, payload com PII), em qualquer nível (ADR-TIME-0012)

## 13 Segurança de aplicação — ADR-TIME-0013

- [ ] `SEG-SQL-01` — NÃO DEVE: Concatenar entrada em SQL, JPQL ou HQL (ADR-TIME-0013)
- [ ] `SEG-SEN-01` — NÃO DEVE: Senha armazenada em texto puro, encriptada de forma reversível ou com hash fraco (MD5, SHA-1, SHA-256 sem custo) (ADR-TIME-0013)
- [ ] `SEG-SEC-01` — NÃO DEVE: Segredo ou credencial no código ou em configuração versionada (ADR-TIME-0013)
- [ ] `SEG-COR-01` — NÃO DEVE: `allowedOrigins("*")` (ou padrão curinga) com `allowCredentials(true)` (ADR-TIME-0013)
- [ ] `SEG-CSR-01` — NÃO DEVE: `csrf.disable()` com autenticação por cookie de sessão (ADR-TIME-0013)
- [ ] `SEG-JWT-01` — DEVE: JWT validado por assinatura com algoritmo fixo, `exp`, `iss` e `aud` (ADR-TIME-0013)
- [ ] `SEG-SSR-01` — NÃO DEVE: Chamar URL de saída vinda do cliente sem allowlist de destinos (ADR-TIME-0013)
- [ ] `SEG-ACL-01` — NÃO DEVE: Acessar recurso pelo id da URL sem verificar o dono pelo usuário do token (IDOR) (ADR-TIME-0013)
- [ ] `SEG-DSR-01` — NÃO DEVE: Desserializar dado do cliente com serialização Java (`ObjectInputStream`, `readObject`) (ADR-TIME-0013)
- [ ] `SEG-TRC-01` — NÃO DEVE: Resposta de erro expõe stack trace, mensagem de exceção ou detalhe de SQL/infraestrutura (ADR-TIME-0013)

## 14 Testes — ADR-TIME-0014

- [ ] `TST-EVD-01` — DEVE: Veredicto exige evidência executada por categoria (compilação, unitários, integração, carga) com comando e contagem; `-DskipTests` nunca aprova (ADR-TIME-0014)
- [ ] `TST-EVD-02` — DEVE: Proteção de resiliência é provada nas três famílias: concorrência, falha e recuperação (ADR-TIME-0014)
- [ ] `TST-EVD-03` — DEVE: Perfil de integração sem Docker termina em falha; ausência de infraestrutura nunca vira verde (ADR-TIME-0014)
- [ ] `TST-MCK-01` — DEVE: Teste Spring Boot 4 usa `@MockitoBean`/`@MockitoSpyBean`; `@MockBean`/`@SpyBean` foram removidos (ADR-TIME-0014)
