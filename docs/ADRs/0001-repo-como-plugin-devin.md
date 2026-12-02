# ADR-0001: Distribuir o repositório como plugin do Devin CLI

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-02
- **Responsáveis:** mantenedores do ai-code-foundry

## Contexto

O repositório nasceu como catálogo de uma stack específica (comandos `/exj:*`, plugin Claude/Codex, módulos Maven). O objetivo passou a ser disponibilizar skills, agents, hooks e rules para o Devin CLI corporativo.

## Decisão

O repositório é um **plugin Devin** (`.devin-plugin/plugin.json`, `name: foundry`) com `skills/`, `agents/`, `rules/`, `hooks.json` e `AGENTS.md` na raiz. Instalação: `devin plugins install <owner>/ai-code-foundry` ou `devin plugins install --local .`. Skills ficam disponíveis como `/foundry:<skill>` e agents como `foundry:<agent>`. Sem vínculo com o catálogo anterior.

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Manter `.claude-plugin` + `.codex-plugin` | Compatível com outras ferramentas | Fora do foco; Devin lê `.claude-plugin/plugin.json` só como fallback | Escopo agora é Devin |
| Copiar arquivos para `.devin/` de cada projeto | Sem plugin | Sem versionamento nem atualização | Plugin resolve distribuição e governança |

## Consequências

- **Ganhos:** Distribuição versionada e governável pela organização.
- **Perdas aceitas:** Hooks de plugin são best-effort; o plugin depende da versão do CLI.

## Evidência e verificação

`python scripts/validar.py` verifica a parte automatizável desta decisão.

## Gatilhos de revisão

Mudança de formato do manifesto do plugin no Devin CLI, ou necessidade de suportar outra ferramenta.

## Referências

- https://docs.devin.ai/cli/extensibility
