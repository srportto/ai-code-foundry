# ADR-0007: Idioma: português, com inglês técnico onde for natural

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-02
- **Responsáveis:** mantenedores do ai-code-foundry

## Contexto

O público é brasileiro; parte do vocabulário técnico (Java, Spring, nomes de campo) é nativamente inglês.

## Decisão

Prosa, comentários e respostas em PT-BR. Mantém-se em inglês: nomes de campos e comandos, identificadores de código, termos consagrados (backpressure, outbox, rate limiting), mensagens de commit se o projeto assim pedir, e exemplos que ficam melhores no original. Regra ativa via `rules/idioma-ptbr.md`. Exceção consciente: as references de provedores em `skills/cloud-architect/references/` (`aws.md`, `azure.md`, `gcp.md`, `multi-cloud.md`, `cost.md`) permanecem em inglês, por serem catálogos de nomes de serviços e padrões dos provedores.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Tudo em inglês | Padrão da indústria | Fricção para o time | Preferência do usuário |

## Consequências

- **Ganhos:** Leitura natural e termos técnicos precisos.
- **Perdas aceitas:** Mistura exige julgamento; o validador só checa heurística.

## Evidência e verificação

`python scripts/validar.py` verifica a parte automatizável desta decisão.

## Gatilhos de revisão

Time internacionalizado.

## Referências

- https://docs.devin.ai/cli/extensibility
