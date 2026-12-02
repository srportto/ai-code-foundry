---
name: devops-cicd
description: "Cadeia de deploy de app Java — pipeline CI/CD (GitHub Actions, GitLab CI, Jenkins), Dockerfile multi-stage e manifests Kubernetes (Deployment, Service, ConfigMap, probes, graceful shutdown). Foco no caminho do código ao app rodando, não em provisionamento de cluster/Terraform."
license: MIT
metadata:
  author: https://github.com/srportto/srportto
  version: "1.1.0"
  domain: devops
  triggers: GitHub Actions, pipeline CI, Dockerfile, Kubernetes deployment, k8s manifest, rolling update, graceful shutdown, Maven
  role: devops
  scope: application-deploy
  output-format: code
  related-skills: monitoramento-java, cloud-architect, seguranca-aplicacao-java
---

# DevOps & CI/CD (Java/Maven, Docker, Kubernetes)

Guia de DevOps focado no **caminho do código até a aplicação rodando em produção** em stack
Java/Maven, limitado a **CI/CD + containerização + deployment da aplicação** — não cobre Terraform
de cluster inteiro, rede, IAM de provedor cloud, ou administração de cluster.

## Quando usar / Quando NÃO usar

Use para criar ou ajustar pipeline CI, Dockerfile e manifests Kubernetes de uma app Java.

**Quando NÃO usar:** código de aplicação → `java-construtor`. Auditoria completa de segurança →
`seguranca-aplicacao-java` + agent `engenheiro-seguranca`. Tuning de banco →
`banco-de-dados-performance`. Observabilidade pós-deploy → `monitoramento-java`.

## Entradas

Repositório e artefatos existentes (`.github/workflows/`, `Dockerfile`, `k8s/`), versão do JDK/Boot, porta da
aplicação, dependências externas e como a aplicação degrada sem elas (dependência compartilhada fica fora da
readiness), tempo de shutdown e limites de recursos.

## Decisão — variante e reference

| Variante do agent | O que o pedido cobre | Leia | Asset de partida |
|---|---|---|---|
| `pipeline` | CI/CD, quality gates, versionamento, estratégia de deploy | [pipeline-ci](references/pipeline-ci.md) | `assets/ci.yml` |
| `docker` | Dockerfile multi-stage, usuário não-root, HEALTHCHECK, flags e `ENTRYPOINT` da JVM | [dockerfile-jvm](references/dockerfile-jvm.md) e [runtime-jvm-container](references/runtime-jvm-container.md) | `assets/Dockerfile`, `assets/.dockerignore` |
| `k8s` | Deployment, Service, ConfigMap, Ingress; task definition ECS/Fargate | [kubernetes-manifests](references/kubernetes-manifests.md), [probes-graceful-shutdown](references/probes-graceful-shutdown.md) e [runtime-jvm-container](references/runtime-jvm-container.md) | `assets/k8s-deployment.yaml`, `assets/k8s-service.yaml` |
| `all` | Os três, nesta ordem | todas | todos |

## Passo a passo

1. **Confirme o que já existe** — verifique `.github/workflows/`, `Dockerfile`, `k8s/`,
   `docker-compose.yml` (dependência AWS local no compose: serviço `floci/floci:2.2.0` na porta 4566). Ajuste em vez
   de recriar.
2. **Defina os estágios necessários** — build → test → package → (push) → (deploy).
3. **Escreva o YAML** com quality gates apropriados ao projeto, partindo dos assets (copie e ajuste nomes, imagem e recursos).
4. **Valide** — `docker build`, `kubectl apply --dry-run=client` (se o cluster estiver acessível),
   `mvn clean verify` localmente.
5. **Reporte** o que foi criado/alterado e quais gates foram configurados.

## Saída

Arquivos criados/alterados (pipeline, Dockerfile, manifests), gates configurados, comandos de validação com
resultado e pendências (Secrets, Ingress, credenciais, valores assumidos).

## Validação

```bash
mvn -B clean verify                              # testes vermelhos derrubam o build
docker build -t minha-app:test . && docker run --rm -p 8080:8080 minha-app:test
curl http://localhost:8080/actuator/health/readiness
kubectl apply --dry-run=client -f k8s/
```

O que não puder rodar (sem Docker, sem cluster) fica **pendente** na entrega, nunca verde.

## Gotchas

- `-DskipTests` no `RUN mvn package` do Dockerfile só vale porque o CI já rodou os testes antes (exceção de `TST-EVD-01`); nunca como aprovação.
- A variante `-jre` (Debian/Ubuntu) não traz `wget`/`curl`: o HEALTHCHECK quebra só em runtime. Use `-jre-alpine`.
- Em Kubernetes o HEALTHCHECK do Docker é ignorado; valem as probes.
- Liveness nunca depende de banco/broker/API externa; `/disponibilidade` do esqueleto é smoke test, não probe.
- `terminationGracePeriodSeconds` precisa ser maior que `preStop` + `timeout-per-shutdown-phase` (`JVM-SHD-01`).
- Container abaixo de 2 CPUs ou 1792 MB cai em SerialGC por ergonomia; `ENTRYPOINT` em shell form não entrega o SIGTERM à JVM.

## Guia de references

| Arquivo | Quando ler |
|---|---|
| [pipeline-ci](references/pipeline-ci.md) | Montar/ajustar pipeline GitHub Actions, gates, cache, versionamento, estratégias de deploy |
| [dockerfile-jvm](references/dockerfile-jvm.md) | Escrever/revisar Dockerfile multi-stage, `.dockerignore`, flags de memória |
| [kubernetes-manifests](references/kubernetes-manifests.md) | Escrever/revisar Deployment, Service, ConfigMap, Ingress |
| [probes-graceful-shutdown](references/probes-graceful-shutdown.md) | Memória da JVM, orçamento de shutdown, semântica das probes |
| [runtime-jvm-container](references/runtime-jvm-container.md) | Container com pouca CPU/memória, escolha de GC, `OutOfMemoryError`/heap dump, `ENTRYPOINT` e sinal de término, orçamento da `startupProbe`, task definition ECS/Fargate |

Assets prontos: `assets/ci.yml`, `assets/Dockerfile`, `assets/.dockerignore`, `assets/k8s-deployment.yaml`,
`assets/k8s-service.yaml`. O esqueleto de `criar-aplicacao-java` carrega uma cópia do Dockerfile.

## Constraints

Níveis do registro (`revisao-de-codigo-java/references/checklist-runtime-cloud.md`): **DEVE/NÃO DEVE** = Crítico;
**DEVERIA/NÃO DEVERIA** = Importante. A coluna Ajustável vem do registro. Itens sem ID são recomendações do foundry (fora do registro).

### Obrigatório (DEVE / NÃO DEVE — Crítico)
- Deployment com `livenessProbe` e `readinessProbe` **separadas** (`JVM-PRB-03`, NÃO DEVE omitir).
- `ENTRYPOINT` em exec form ou script com `exec java`: shell form não entrega o SIGTERM à JVM (`JVM-SIG-01`, NÃO DEVE).
- Testes não são pulados como aprovação: `-DskipTests` só no estágio de imagem **depois** de gate de CI que executou os testes (`TST-EVD-01`).
- Segredos em secret manager, nunca em código, env files ou configmaps (`SEG-SEC-01`, NÃO DEVE).

### Esperado (DEVERIA / NÃO DEVERIA — Importante)
- `terminationGracePeriodSeconds` maior que `preStop` + `timeout-per-shutdown-phase`, com `server.shutdown: graceful` (`JVM-SHD-01`).
- Limite de memória acima do heap, dimensionado por `MaxRAMPercentage`, sem `-Xmx` acima do limite (`JVM-MEM-01`).
- Declarar o GC (`-XX:+UseG1GC`) em container com menos de 2 CPUs ou 1792 MB (`JVM-GC-01`).
- CPU efetiva coerente: `limits.cpu` ≥ 1 vCPU ou `-XX:ActiveProcessorCount` (`JVM-CPU-01`).
- `-XX:+ExitOnOutOfMemoryError` (`JVM-OOM-01`); heap dump só em volume gravável pelo não-root (`JVM-OOM-02`).
- `startupProbe` (ou `startPeriod` no ECS) com orçamento ≥ subida medida com a CPU de produção (`JVM-STA-01`).
- Container com `resources.requests` e `limits` (`JVM-RES-01`); tag fixa ou digest, nunca `latest` (`JVM-TAG-01`).
- Porta de management coerente: probes, `HEALTHCHECK` e scrape apontam para a porta em que o Actuator expõe (`JVM-MGT-01`).
- Liveness sem banco/broker/API externa (`JVM-PRB-01`); readiness sem dependência compartilhada (`JVM-PRB-02`).
- Varredura de CVE das dependências no CI com limiar de falha (`SEG-DEP-01`).

### Recomendações do foundry (fora do registro)
- Infrastructure as code; nada de mudança manual em produção.
- Container scanning da imagem no CI (Trivy, Snyk).
- Documente o procedimento de rollback; evite deploy na sexta sem monitoramento no fim de semana.
- Deploy em produção só com aprovação explícita; segredos também fora de variáveis de CI/CD em texto puro.

## Quem aplica o quê

| Situação | Quem | Skill/agent |
|---|---|---|
| Montar/ajustar pipeline CI/CD | session principal ou `engenheiro-devops` | esta skill |
| Escrever Dockerfile | session principal ou `engenheiro-devops` (variante `docker`) | esta skill |
| Escrever manifest Kubernetes | session principal ou `engenheiro-devops` (variante `k8s`) | esta skill |
| Configurar observabilidade pós-deploy | session principal | `monitoramento-java` |
| Validar trabalho DevOps antes de merge | `java-revisor` (modo `auditoria`) | `revisao-de-codigo-java` |
