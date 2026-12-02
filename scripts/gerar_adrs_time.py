# Gera docs/ADrsTeam a partir do registro de regras (checklist-*.md) e sincroniza a cópia embutida na skill de review.
# Uso: python scripts/gerar_adrs_time.py  (reescreve as ADRs de time: edite o registro ou este script, não os .md gerados)
import re
from pathlib import Path

R = Path(__file__).resolve().parent.parent
SAIDA = R / "docs" / "ADrsTeam"
REG = R / "skills" / "revisao-de-codigo-java" / "references"
DATA = "2026-12-02"

# ---- 1) lê o registro: prefixo -> lista de regras (ordem de aparição) ----
regras = {}
for f in sorted(REG.glob("checklist-*.md")):
    for linha in f.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n"):
        m = re.match(r"\| `([A-Z]{2,4})-([A-Z0-9]{2,4}-\d{2})`", linha) or re.match(r"\| `([A-Z]{2,4})-([A-Z0-9]{2,4}-[A-Z0-9]{2}-?\d*)`", linha)
        m = re.match(r"\| `(([A-Z]{2,4})(?:-[A-Z0-9]{2,4})+-\d{2})` \|(.*)", linha)
        if not m:
            continue
        celulas = [c.strip() for c in ("|" + m.group(3)).split("|")][1:]
        # colunas: Regra | Nível | Severidade | Ajustável | ...
        regras.setdefault(m.group(2), []).append({
            "id": m.group(1), "regra": celulas[0], "nivel": celulas[1], "sev": celulas[2], "ajust": celulas[3],
            "fonte": f.name})

# ---- 2) conteúdo autoral por assunto ----
A = [
 # nº, slug, título, prefixo, contexto, alternativa(descartada, motivo), exemplo(ID, ruim, bom), gatilho, escopo-tecnologia
 ("01", "qualidade-de-codigo", "Qualidade de código", "QCJ",
  "Código legível, imutável e simples reduz o custo de revisão e de manutenção. Os combinados cobrem `Optional`, recursos, imutabilidade, nomes, **classes com um único motivo para mudar (sem God Class)**, **métodos enxutos**, condicionais por tipo, enums no lugar de strings livres, genéricos sem raw types, comentários que explicam o porquê, DRY, subtipos e uso de recursos modernos do Java 25 sem preview.",
  ("Deixar estilo a cargo de cada pessoa", "Revisão vira debate de gosto e o mesmo defeito reaparece em serviços diferentes"),
  [("QCJ-OPT-01", "var nome = repositorio.buscar(id).get(); // explode com NoSuchElementException", "var nome = repositorio.buscar(id).orElseThrow(() -> new PedidoNaoEncontradoException(id));"),
   ("QCJ-SRP-01", "class PedidoService { // God Class: regra + SQL + Kafka no mesmo tipo\n    void processar(Pedido p) { validar(p); jdbc.update(SQL, p.id()); kafka.send(\"pedidos\", p); }\n}", "class ProcessarPedido { // use case: só orquestra portas\n    void executar(Pedido p) { regras.validar(p); repositorio.salvar(p); publicador.publicar(p); }\n}"),
   ("QCJ-MET-01", "void fechar(Pedido p, boolean urgente, String a, String b, String c) {\n    // 1. valida ... 2. calcula ... 3. salva ... (60 linhas num método só)\n}", "void fechar(Pedido p, OpcoesFechamento opcoes) { // cada etapa é um método pequeno\n    validar(p);\n    var total = calcular(p, opcoes);\n    salvar(p, total);\n}")],
  "Equipe adotar nova versão do Java (feature final nova) mudança relevante no registro de regras de qualidade.", None),
 ("02", "configuracao-e-segredos", "Configuração e segredos", "CFG",
  "Configuração errada em produção causa incidente e vazamento. Os combinados definem onde cada valor mora, como perfis são ativados, tipagem das propriedades e proteção do Actuator.",
  ("Defaults permissivos em `application.yml` para facilitar o desenvolvimento", "Produção sobe com valor de desenvolvimento sem ninguém perceber"),
  ("CFG-DEF-01", "url: ${DB_URL:jdbc:postgresql://localhost/dev} # default vaza para produção", "url: ${DB_URL} # sem default: a aplicação falha ao subir se faltar"),
  "Mudança de gestor de segredos ou de plataforma de deploy.", None),
 ("03", "estrutura-central", "Estrutura central (camadas e portas)", "EST",
  "Dependências apontando para dentro e responsabilidades na camada certa mantêm o domínio testável e trocável. Os combinados cobrem camadas, portas, transação e DTOs de borda.",
  ("Camadas clássicas sem portas", "Domínio acopla a framework e a persistência; testes exigem Spring/banco"),
  ("EST-DEP-01", "import jakarta.persistence.Entity; // dentro de domain/model", "// domain/model puro; a entidade JPA (`*JpaEntity`) vive em infrastructure/persistence"),
  "Decisão de migrar de monólito modular para serviços, ou de abandonar hexagonal.", None),
 ("04", "erro-nas-bordas", "Erro nas bordas (REST, listener, publisher)", "ERR",
  "O erro tratado em um ponto central, com causa preservada e contrato HTTP consistente, evita falha engolida e respostas incoerentes. Os combinados cobrem exceções de domínio, status por origem, Problem Details, validação e rejeição por quota/saturação.",
  ("Tratar erro em cada controller/listener", "Respostas divergentes, `catch (Exception)` espalhado e falha engolida"),
  ("ERR-CAT-01", "try { processar(m); ack(m); } catch (Exception e) { log.warn(\"falhou\"); } // engole e segue como sucesso", "// deixe a exceção subir ao ponto central de decisão de erro (retry, DLQ ou quarentena)"),
  "Mudança de padrão de contrato de erro (ex.: nova versão da RFC) ou de plataforma de mensageria.", None),
 ("05", "mensageria", "Mensageria (Kafka, SQS, SNS)", "MSG",
  "Mensagem perdida ou duplicada é incidente silencioso. Os combinados cobrem ack/commit só após efeito durável, DLQ com redrive, trabalho em voo limitado, outbox, replay controlado e fan-out SNS→SQS.",
  ("Ack antes do efeito para simplificar", "Perda silenciosa de mensagem quando o processo cai entre ack e efeito"),
  ("MSG-SQS-01", "resource \"aws_sqs_queue\" \"pagamentos\" {} # sem redrive_policy", "resource \"aws_sqs_queue\" \"pagamentos\" { redrive_policy = jsonencode({ deadLetterTargetArn = aws_sqs_queue.pagamentos_dlq.arn, maxReceiveCount = 5 }) }"),
  "Adoção de novo broker ou mudança de garantia de entrega.", "Aplica-se só quando há Kafka, SQS ou SNS; regras `MSG-SQS-*`, `MSG-KAF-*` e `MSG-SNS-*` valem apenas para a tecnologia correspondente."),
 ("06", "cache", "Cache", "CCH",
  "Cache sem TTL, sem proteção de stampede ou que esconde falha vira fonte de dado errado. Os combinados cobrem TTL, serialização, queda do cache e chave.",
  ("Cache sem política explícita", "Dado velho indefinido e quedas em cascata quando o cache cai"),
  ("CCH-TTL-01", "redis.opsForValue().set(chave, valor); // sem TTL", "redis.opsForValue().set(chave, valor, Duration.ofMinutes(10));"),
  "Troca de tecnologia de cache ou mudança de requisito de frescor.", "Aplica-se só quando há cache (Redis/Valkey, Caffeine etc.)."),
 ("07", "resiliencia", "Resiliência", "RES",
  "Fila, espera e retry sem limite transformam lentidão em queda. Os combinados cobrem limites explícitos, deadline, retry com backoff/jitter, idempotência, fallback honesto e paginação.",
  ("Confiar no timeout padrão das bibliotecas", "Threads e filas crescem sem limite sob dependência lenta"),
  ("RES-PAG-01", "return repositorio.findAll(); // devolve a tabela inteira", "return repositorio.findAll(PageRequest.of(pagina, Math.min(tamanho, 100)));"),
  "Incidente de saturação ou mudança de SLO.", "Aplica-se a serviços com dependência remota, fila ou executor."),
 ("08", "concorrencia", "Concorrência", "CON",
  "Concorrência mal controlada causa estado corrompido e vazamento de recursos. Os combinados cobrem memória compartilhada, threads virtuais e propagação de contexto.",
  ("Concorrência ad hoc por serviço", "Cada serviço reinventa limites e perde contexto entre threads"),
  ("CON-PRM-01", "semaforo.release(); executor.submit(tarefa); // libera a permissão antes do trabalho terminar", "executor.submit(() -> { try { tarefa.run(); } finally { semaforo.release(); } }); // libera só no fim"),
  "Mudança de modelo de execução (ex.: adoção ampla de threads virtuais).", "Aplica-se a código com concorrência explícita."),
 ("09", "runtime-jvm-em-container", "Runtime JVM em container", "JVM",
  "A JVM em container precisa respeitar limites de CPU/memória e receber sinais. Os combinados cobrem coletor, memória, OOM, encerramento gracioso e imagem.",
  ("Imagem e flags por serviço", "JVM mata o pod por OOM ou ignora SIGTERM"),
  ("JVM-SIG-01", "ENTRYPOINT java -jar app.jar # shell form: o shell vira PID 1", "ENTRYPOINT [\"java\", \"-jar\", \"/app/app.jar\"] # exec form"),
  "Mudança de runtime de container ou de versão do JDK.", "Aplica-se a serviços implantados em container."),
 ("10", "dados", "Dados (PostgreSQL e DynamoDB)", "DAD",
  "Persistência é onde defeito vira perda de dado. Os combinados cobrem transação, locking, paginação, N+1, migrations, unicidade e padrões de acesso no DynamoDB.",
  ("Deixar o ORM decidir tudo", "N+1, lost update e migrations destrutivas chegam à produção"),
  ("DAD-DDB-02", "table.query(cond).items().stream().toList(); // carrega todas as páginas em memória", "table.query(r -> r.queryConditional(cond).limit(50).exclusiveStartKey(cursor)); // uma página por vez, com cursor"),
  "Mudança de banco ou de padrão de acesso dominante.", "Aplica-se a serviços com persistência; regras `DAD-DDB-*` só para DynamoDB."),
 ("11", "aws", "AWS", "AWS",
  "Exposição de rede e identidade na AWS têm alto raio de impacto. Os combinados cobrem origem de tráfego, security groups, ownership e endpoints.",
  ("Segurança de rede por serviço, sem padrão", "Serviço exposto à internet sem querer"),
  ("AWS-NET-01", "resource \"aws_lb\" \"pagamentos\" { internal = false } # LB público: contorna o API Gateway", "resource \"aws_lb\" \"pagamentos\" { internal = true } # só o API Gateway (VPC Link) alcança o serviço"),
  "Mudança de conta/landing zone ou de provedor.", "Aplica-se a serviços na AWS."),
 ("12", "observabilidade", "Observabilidade", "OBS",
  "Sem log estruturado, métricas corretas e trace propagado, investigar incidente vira adivinhação. Os combinados cobrem log sem dado sensível, nível coerente, MDC, cardinalidade, Counter vs Gauge e traceparent.",
  ("Logs em texto livre", "Correlação manual entre serviços e vazamento de PII"),
  ("OBS-LOG-01", "log.info(\"login {} senha {}\", email, senha); // dado sensível em log", "log.info(\"login iniciado usuarioId={}\", usuarioId);"),
  "Troca de stack de observabilidade.", None),
 ("13", "seguranca", "Segurança de aplicação", "SEG",
  "Falhas clássicas (injeção, segredo no código, IDOR) se repetem quando não há combinado. Os combinados cobrem SQL, senhas, CORS/CSRF, JWT, SSRF, controle de acesso, desserialização e varredura de dependências.",
  ("Segurança só na auditoria final", "Vulnerabilidade chega ao merge e custa mais para corrigir"),
  ("SEG-SQL-01", "em.createQuery(\"from Pedido where cliente = '\" + cliente + \"'\"); // injeção", "em.createQuery(\"from Pedido where cliente = :cliente\").setParameter(\"cliente\", cliente);"),
  "Nova exigência regulatória ou incidente de segurança.", None),
 ("14", "testes", "Testes", "TST",
  "Teste que só prova o caminho feliz não protege o comportamento. Os combinados cobrem casos de teste, evidência executada (nunca `-DskipTests` como prova), Docker em integração e provas de concorrência, falha e recuperação.",
  ("Cobertura percentual como meta única", "Teste de implementação que passa e não detecta defeito"),
  ("TST-EVD-01", "mvn verify -DskipTests # build verde como evidência", "mvn clean verify # testes executados; pendências declaradas no relatório"),
  "Mudança de ferramenta de testes ou de pipeline.", None),
 ("15", "carga-e-performance", "Carga e performance", "CRG",
  "Capacidade sem medição é palpite. Os combinados cobrem plano de ensaio, malha aberta, limites de entrada (N e N+1) e regressão contra baseline.",
  ("Ensaio de carga ocasional e sem plano", "Resultados não reproduzíveis e regressão sem aviso"),
  ("CRG-GER-01", "// concluir capacidade com gerador em loop fechado (a carga cai quando o serviço desacelera)", "// gerador em malha aberta: taxa oferecida constante, com aquecimento e percentis (p50/p95/p99)"),
  "Mudança de perfil de tráfego ou de SLO.", "Aplica-se a serviços expostos a tráfego."),
 ("16", "reducao-de-custo", "Redução de custo", "CUS",
  "Custo cresce em silêncio: retenção sem fim, escala sem teto, tráfego via NAT. Os combinados cobrem retenção, lifecycle, teto de autoscaling, endpoints e dimensionamento medido.",
  ("Revisar custo só na fatura", "Surpresa mensal e retenção infinita de logs"),
  ("CUS-RET-01", "resource \"aws_cloudwatch_log_group\" \"app\" {} # sem retention_in_days", "resource \"aws_cloudwatch_log_group\" \"app\" { retention_in_days = 30 }"),
  "Mudança de contrato de custo ou de provedor.", "Aplica-se a serviços na AWS."),
]

SLUG_ARQ = {a[0]: f"{a[0].zfill(4)}-padrao-{a[1]}.md" for a in A}
assert set(regras) == {a[3] for a in A}, set(regras) ^ {a[3] for a in A}

# valida os IDs usados nos exemplos
for a in A:
    for e in (a[6] if isinstance(a[6], list) else [a[6]]):
        assert e[0] in {r["id"] for r in regras[a[3]]}, f"ID de exemplo inexistente: {e[0]}"

SAIDA.mkdir(parents=True, exist_ok=True)
cl_pr = ["# Checklist de PR — regras obrigatórias do time", "",
         "Gerado a partir das ADRs de time (`Aceita`) de `docs/ADrsTeam`. Contém **só** regras `DEVE` / `NÃO DEVE` (Crítico): qualquer caixa não marcada bloqueia o merge. Regras `DEVERIA` e `RECOMENDADO` ficam nas ADRs. Regra de tecnologia que o serviço não usa (ex.: `MSG-SQS-*` sem SQS) não se aplica.", "",
         "Em comentário de PR, cite o ID e a ADR: `viola <ID> (ADR-TIME-NNNN)`.", ""]
indice = ["# ADRs de time — padrões de codificação", "",
          "Combinados do time derivados do registro de regras verificáveis do foundry (`skills/revisao-de-codigo-java/references/checklist-*.md`). Cada ADR é do tipo `padrão`, adota os níveis e severidades do registro **sem ajustes** e traz só ID, resumo, nível, severidade e ajustável; a definição completa (como detectar, o que não é violação, prova) fica no checklist de origem.", "",
          "## Como funciona", "",
          "- **Status `Aceita`:** as ADRs estão em vigor. O `java-revisor` e o hook de sessão só tratam como regra ADR `Aceita`; ADR `Substituída` ou `Descontinuada` é ignorada.",
          "- **Ajustes:** só regras `Ajustável: sim` podem ser ajustadas, **por uma ADR do projeto** que cite `ID (ADR-TIME-NNNN)` (seção \"Ajustes do projeto\"), com motivo e dono. Regra `não` (perda de dado, efeito duplicado, segurança, custo sem teto) nunca é ajustada. Precedência: ADR do projeto > ADR de time > registro.",
          "- **Code review:** achados citam `ID (ADR-TIME-NNNN)` (ADR de time) ou `ID (ADR-NNNN)` (ADR do projeto); o gate de PR é [checklist-pr.md](checklist-pr.md). Uma cópia destas ADRs vai embutida na skill `revisao-de-codigo-java` (`assets/adrs-time/`).",
          "- **Tecnologia ausente:** regra de tecnologia que o serviço não usa (ex.: `MSG-SQS-*` sem SQS) não se aplica.", "",
          "## ADRs", "", "| ADR | Assunto | Prefixo | Regras | DEVE/NÃO DEVE | Status |", "|---|---|---|---|---|---|"]

total = 0
for n, slug, titulo, pref, ctx, alt, ex, gat, esc in A:
    rs = regras[pref]
    total += len(rs)
    criticas = [r for r in rs if r["nivel"] in ("DEVE", "NÃO DEVE")]
    arq = SLUG_ARQ[n]
    num = n.zfill(4)
    tabela = "\n".join(f"| `{r['id']}` | {r['regra']} | {r['nivel']} | {r['sev']} | {r['ajust']} |" for r in rs)
    fontes = ", ".join(f"`{x}`" for x in sorted({r["fonte"] for r in rs}))
    escopo = esc or "vale para todo serviço do time."
    escopo = escopo[0].lower() + escopo[1:]
    exemplos = ex if isinstance(ex, list) else [ex]
    bloco_ex = "\n\n".join(f"**❌ {e[0]}**\n```\n{e[1]}\n```\n\n**✅ {e[0]}**\n```\n{e[2]}\n```" for e in exemplos)
    txt = f"""# ADR-TIME-{num}: Padrão de engenharia — {titulo} ({pref})

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** {DATA}
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** {n} {titulo} — `{pref}`

## Contexto

{ctx}

- Escopo: {escopo}
- Fonte das regras: tabelas "Regras verificáveis" de {fontes} em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as {len(rs)} regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-{num}) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
{tabela}

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

{bloco_ex}

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| {alt[0]} | Nenhum esforço inicial | {alt[1]} | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as {len(criticas)} regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em {DATA}; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-{num})` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

{gat} Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `{pref}`.
"""
    (SAIDA / arq).write_text(txt, encoding="utf-8", newline="")
    indice.append(f"| [ADR-TIME-{num}]({arq}) | {titulo} | `{pref}` | {len(rs)} | {len(criticas)} | Aceita |")
    if criticas:
        cl_pr += [f"## {n} {titulo} — ADR-TIME-{num}", ""] + [f"- [ ] `{r['id']}` — {r['nivel']}: {r['regra']} (ADR-TIME-{num})" for r in criticas] + [""]

indice += ["", f"Total: {total} regras em {len(A)} ADRs.", ""]
(SAIDA / "README.md").write_text("\n".join(indice), encoding="utf-8", newline="")
(SAIDA / "checklist-pr.md").write_text("\n".join(cl_pr), encoding="utf-8", newline="")
print("ADRs", len(A), "regras", total, {a[3]: len(regras[a[3]]) for a in A})

# ---- cópia embutida na skill de review (o plugin instalado não leva docs/) ----
import shutil
EMB = R / "skills" / "revisao-de-codigo-java" / "assets" / "adrs-time"
if EMB.exists():
    shutil.rmtree(EMB)
EMB.mkdir(parents=True)
for f in sorted(SAIDA.glob("*.md")):
    shutil.copyfile(f, EMB / f.name)
print("copia embutida:", len(list(EMB.glob("*.md"))), "arquivos")
