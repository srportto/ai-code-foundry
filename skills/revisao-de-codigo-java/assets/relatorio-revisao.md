# Modelo de relatório de revisão

Use este modelo ao entregar uma revisão de código: primeiro os achados individuais, depois o agrupamento por severidade.

**Achados individuais** (um bloco por smell) seguem o padrão abaixo — mesmo formato usado pela
skill `qualidade-codigo-java`, garantindo leitura uniforme entre autor e revisor:

````markdown
**[❌ Código Não Aderente]:**
```java
// (trecho original contendo o code smell)
```

**[🚨 Violação e Explicação]:** `<ID da regra>` (`ADR-NNNN` do projeto ou `ADR-TIME-NNNN`, quando houver)
- qual principio foi quebrado (Refactoring Guru, Object Calisthenics, Clean Code for AI)
- impacto tecnico/financeiro (custo de janela de contexto do LLM, manutencao, etc.)

**[✅ Exemplo de Refatoração]:**
```java
// (versao corrigida, aplicando Extract Method / Replace Magic Number / Guard Clauses / etc.)
```
````

**Agrupamento por severidade** (o relatório final entrega os achados acima dentro desta
estrutura):

````markdown
## Revisão de Código: <componente/PR>

### Crítico
- **<título curto>** · `MSG-SQS-01` (ADR-TIME-0005) · `Arquivo.java:42` — descrição do problema e por que bloqueia o merge.

### Importante
- **<título curto>** · `<ID>` · `Arquivo.java:17` — descrição e sugestão objetiva de correção.

### Menor
- **<título curto>** · `<ID>` · `Arquivo.java:5` — descrição (estilo/nomenclatura/preferência).
- **<título curto>** · sem regra registrada · `Arquivo.java:9` — achado fora do registro de regras.

### Pontos positivos
- <prática correta observada, para reforçar>

### Conformidade com ADRs
| ADR | Regras/decisão tocadas | Resultado | Observação |
|---|---|---|---|
| ADR-TIME-0005 (padrão mensageria) | `MSG-SQS-01` | ❌ violada | `infra/sqs.tf:12` sem `redrive_policy` |
| ADR-0003 (projeto, decisão: Postgres + outbox) | decisão | ✅ cumprida | |
| ADR-TIME-0007 (padrão resiliência) | `RES-PAG-01` | ⚙️ ajustada | ajuste da ADR-0021 do projeto (`Ajustável: sim`) |

Resultado ∈ ✅ cumprida · ❌ violada · ⚙️ ajustada · ➖ não tocada (só quando valer a menção). Liste as ADRs cujos
prefixos o diff tocou. Decisão arquitetural no diff sem ADR vira achado Importante "decisão sem ADR" (recomendar
registrar a ADR com `arquiteto-sistemas`). Regras em [revisao-guiada-por-adr](../references/revisao-guiada-por-adr.md).

### Gate de PR (ADR de time)
Linhas de `assets/adrs-time/checklist-pr.md` cujo prefixo o diff tocou e que se aplicam à stack (regra de tecnologia
ausente não entra). `tempestivo`: informativo. `auditoria`: linha ❌ é achado Crítico e reprova.

- [x] `MSG-ACK-01` — DEVE: ack/commit só após efeito durável (ADR-TIME-0005)
- [ ] `MSG-SQS-01` — DEVE: toda fila SQS com DLQ e `RedrivePolicy` (ADR-TIME-0005) ❌

### Evidência
| Verificação | Comando | Resultado |
|---|---|---|
| Compilação | `mvn -q compile` | ok / falhou |
| Testes unitários | `mvn test` | N passaram, M falharam, K pulados |
| Integração | `mvn -Pintegracao verify` | executado / **pendente** (motivo) |
| Carga | `mvn -Pcarga verify` | executado / **pendente** / não aplicável |

### Veredicto (modo auditoria)
APROVADO | REPROVADO (há Crítico) | **PENDENTE** (falta evidência executada para um risco relevante)
````

O ID vem da tabela "Regras verificáveis" do checklist; o número da ADR, do índice `docs/ADRs/README.md` do
projeto alvo. Ajuste aplicado de uma ADR do projeto é citado no achado ("ajustado pela ADR-NNNN").

Omita uma seção inteira se não houver achados nela (não escreva "nenhum encontrado") — exceto
"Pontos positivos", que deve sempre trazer ao menos um item quando algo no código merece ser
reforçado.

