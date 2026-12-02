# ADR-TIME-0003: Padrão de engenharia — Estrutura central (camadas e portas) (EST)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 03 Estrutura central (camadas e portas) — `EST`

## Contexto

Dependências apontando para dentro e responsabilidades na camada certa mantêm o domínio testável e trocável. Os combinados cobrem camadas, portas, transação e DTOs de borda.

- Escopo: vale para todo serviço do time.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-contrato-http.md`, `checklist-logs-arquitetura.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 7 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0003) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `EST-DTO-01` | DTO de request/response da borda é imutável (`record`), sem setters | DEVERIA | Importante | sim |
| `EST-DTO-02` | Entidade JPA ser corpo de request ou response HTTP | NÃO DEVERIA | Importante | não |
| `EST-CAM-01` | Cada classe vive na camada correta: regra em `domain`, orquestração em `application/usecase`, adaptador em `infrastructure` | DEVERIA | Importante | sim |
| `EST-DEP-01` | Dependência aponta para dentro: `domain` não importa `org.springframework.*` nem `jakarta.persistence.*`; `application` não importa `jakarta.servlet.*` nem Spring Data | DEVE | Crítico | não |
| `EST-PRT-01` | Recurso externo (banco, HTTP, broker, cache) é acessado por `port/out` do `domain`, implementada por adapter | DEVERIA | Importante | sim |
| `EST-TRX-01` | `@Transactional` fica no use case (`application`), não em controller, listener nem `domain` | DEVERIA | Importante | sim |
| `EST-PRT-02` | `port/in` declara o que a aplicação oferece (implementada pelo use case); `port/out` o que ela precisa (implementada por adapter) | RECOMENDADO | Menor | sim |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ EST-DEP-01**
```
import jakarta.persistence.Entity; // dentro de domain/model
```

**✅ EST-DEP-01**
```
// domain/model puro; a entidade JPA (`*JpaEntity`) vive em infrastructure/persistence
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Camadas clássicas sem portas | Nenhum esforço inicial | Domínio acopla a framework e a persistência; testes exigem Spring/banco | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 1 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0003)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Decisão de migrar de monólito modular para serviços, ou de abandonar hexagonal. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `EST`.
