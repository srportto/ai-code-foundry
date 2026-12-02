# ADR-TIME-0002: Padrão de engenharia — Configuração e segredos (CFG)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 02 Configuração e segredos — `CFG`

## Contexto

Configuração errada em produção causa incidente e vazamento. Os combinados definem onde cada valor mora, como perfis são ativados, tipagem das propriedades e proteção do Actuator.

- Escopo: vale para todo serviço do time.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-configuracao.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 6 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0002) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `CFG-DEF-01` | Placeholder com default em configuração ativa em produção | NÃO DEVE | Crítico | não |
| `CFG-PRF-01` | Manifest de produção sem `SPRING_PROFILES_ACTIVE` quando há `spring.profiles.default` | NÃO DEVE | Crítico | não |
| `CFG-LOC-01` | Valor de desenvolvimento fora de perfil local/test | DEVERIA | Importante; Crítico se credencial | não |
| `CFG-PRP-01` | Configuração da aplicação em `@ConfigurationProperties` (record) com `@Validated`; sem `@Value` espalhado | DEVERIA | Importante | sim |
| `CFG-IMP-01` | `spring.config.import` remoto sem `optional:` em produção | NÃO DEVERIA | Importante | não |
| `CFG-ACT-01` | Actuator expondo `env`, `configprops`, `heapdump` ou `*` sem proteção | NÃO DEVE | Crítico | não |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ CFG-DEF-01**
```
url: ${DB_URL:jdbc:postgresql://localhost/dev} # default vaza para produção
```

**✅ CFG-DEF-01**
```
url: ${DB_URL} # sem default: a aplicação falha ao subir se faltar
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Defaults permissivos em `application.yml` para facilitar o desenvolvimento | Nenhum esforço inicial | Produção sobe com valor de desenvolvimento sem ninguém perceber | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 3 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0002)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Mudança de gestor de segredos ou de plataforma de deploy. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `CFG`.
