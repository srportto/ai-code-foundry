# ADR-TIME-0015: Padrão de engenharia — Carga e performance (CRG)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 15 Carga e performance — `CRG`

## Contexto

Capacidade sem medição é palpite. Os combinados cobrem plano de ensaio, malha aberta, limites de entrada (N e N+1) e regressão contra baseline.

- Escopo: aplica-se a serviços expostos a tráfego.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-carga.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 7 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0015) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `CRG-GER-01` | Concluir capacidade a partir de gerador em loop fechado | NÃO DEVERIA | Importante | não |
| `CRG-PCT-01` | Resultado de carga com histograma e contagens por desfecho | DEVERIA | Importante | não |
| `CRG-WRM-01` | Aquecimento excluído da medição | DEVERIA | Importante | sim |
| `CRG-SLO-01` | Critério de aceite derivado do SLO; número de laboratório não vira SLO | DEVERIA | Importante | sim |
| `CRG-PER-01` | Ensaio de serviço exposto cobre pico acima da capacidade com retorno e resistência | DEVERIA | Importante | sim |
| `CRG-BND-01` | Limite de entrada provado no limite e no limite + 1 | DEVERIA | Importante | não |
| `CRG-REG-01` | Mudança em caminho quente comparada a baseline versionado com tolerância | RECOMENDADO | Menor; Importante quando há SLO de latência | sim |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ CRG-GER-01**
```
// concluir capacidade com gerador em loop fechado (a carga cai quando o serviço desacelera)
```

**✅ CRG-GER-01**
```
// gerador em malha aberta: taxa oferecida constante, com aquecimento e percentis (p50/p95/p99)
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Ensaio de carga ocasional e sem plano | Nenhum esforço inicial | Resultados não reproduzíveis e regressão sem aviso | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 0 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0015)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Mudança de perfil de tráfego ou de SLO. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `CRG`.
