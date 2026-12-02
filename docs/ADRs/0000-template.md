# ADR-NNNN: {Título no imperativo — ex.: "Persistir pedidos e outbox no PostgreSQL"}

- **Status:** Proposta | Aceita | Substituída por ADR-XXXX | Descontinuada
- **Tipo:** decisão | padrão
- **Data:** AAAA-MM-DD
- **Responsáveis:** {quem decide / quem opera}
- **Assunto/prefixo:** {só para `Tipo: padrão` — ex.: `07 mensageria — MSG`}

> Preencha só com informação real; dado não medido entra como **hipótese** explícita, com dono e forma de
> validar. Uma ADR por decisão relevante. Apague as seções marcadas _(opcional)_ que não se aplicam.

## Contexto

- Operação(ões) afetada(s) e efeito de negócio.
- Requisitos funcionais e não funcionais pertinentes (SLI/SLO, janela, denominador).
- Carga: taxa média e pico (com duração), tamanho de item, retenção e crescimento.
- Restrições: equipe, prazo, custo, compliance, dependências existentes.
- Stack detectada _(Tipo: padrão)_: {dependências e arquivos que acionaram esta ADR}.
- Hipóteses não verificadas: {hipótese} — validar por {teste/medição} até {marco}.

## Decisão

O que será feito, em qual escopo (por instância, serviço, tenant, região) e o que fica explicitamente fora.

### Regras verificáveis _(Tipo: padrão)_

Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-NNNN) · arquivo:linha`.

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| {ID} | {resumo da regra do registro} | {DEVE / NÃO DEVE / DEVERIA} | {Crítico / Importante / Menor} | {sim/não} |

Definição completa (como detectar, o que não é violação, prova): tabela "Regras verificáveis" em
`revisao-de-codigo-java/references/checklist-*.md`.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| {Solução mais simples} | | | |
| {Alternativa 2} | | | |

## Consequências

- **Ganhos:**
- **Perdas aceitas:** (ex.: consistência eventual na leitura por até 30 s)
- **Riscos e dependências novas:**
- **Complexidade operacional:** on-call, runbook, migração, custo mensal estimado e premissas.

## Exemplos neste serviço _(Tipo: padrão)_

Para cada regra DEVE/NÃO DEVE, um par curto com classes **deste** projeto:

**❌ {ID}** — `{Classe.java}`
```java
// trecho real ou mínimo que viola
```

**✅ {ID}**
```java
// correção esperada
```

## Ajustes do projeto _(Tipo: padrão)_

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**.

| ID | Ajuste | Motivo |
|---|---|---|
| {ID} | {novo critério ou escopo excluído} | {justificativa e dono} |

## Proteção e falhas _(opcional — Tipo: decisão)_

| Fluxo | Falha | Limite (unidade, escopo, motivo) | Rejeição / degradação | Retry e idempotência | Recuperação |
|---|---|---|---|---|---|

## Observabilidade _(opcional)_

Métricas (com unidade), SLI/SLO, alertas por consumo de orçamento de erro, dashboard e runbook.

## Evidência e verificação

| Afirmação | Teste/medição | Esperado | Observado | Limitações |
|---|---|---|---|---|

- Code review: checklist de PR (`checklist-pr.md`) e relatório do `java-revisor` em modo `auditoria`.
- Conformidade atual _(Tipo: padrão)_: indícios encontrados na geração (não é veredicto), com `arquivo:linha`.

## Gatilhos de revisão

Indicador e limiar mensuráveis que reabrem a decisão (ex.: "p99 de escrita > 200 ms por 3 dias", "custo mensal
> R$ X", "nova tecnologia de mensageria adotada", "3 ajustes pedidos para a mesma regra em 1 trimestre").

## Migração e rollback _(opcional)_

Compatibilidade (expand/contract), convivência de versões, como reverter sem perder efeitos.

## Referências

Links para documentação oficial, discussões e ADRs relacionadas.
