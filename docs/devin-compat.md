# Compatibilidade com o Devin CLI

Resumo do que o plugin assume do Devin CLI e como cada item do repositório se encaixa. Fontes: documentação
oficial em <https://docs.devin.ai/cli> (extensibility, configuration, hooks, rules, skills, subagents, plugins,
MCP, models) e <https://docs.devin.ai/onboard-devin/agents-md>. Consultadas em 2026-12-02.

## Mapa

| Recurso | Formato Devin | Neste repositório |
|---|---|---|
| Plugin | `.devin-plugin/plugin.json` (só `name` obrigatório); `skills/`, `agents/`, `rules/`, `hooks.json`, `.mcp.json`, `AGENTS.md` | `.devin-plugin/plugin.json` (`foundry`) |
| Skill | `skills/<nome>/SKILL.md`; frontmatter opcional: `name`, `description`, `argument-hint`, `model`, `subagent`, `agent`, `allowed-tools`, `permissions`, `triggers` | 32 skills |
| Subagent | `agents/<nome>.md`; `name`, `description`, `model`, `allowed-tools`/`tools`, `max-nesting` | 11 agents |
| Rules | `rules/*.md` com `trigger: always_on\|glob\|model_decision\|manual` | 3 rules |
| Hooks | eventos `PreToolUse`, `PostToolUse`, `PermissionRequest`, `UserPromptSubmit`, `Stop`, `PostCompaction`, `SessionStart`, `SessionEnd`; stdin JSON; exit 2 bloqueia | `hooks.json` + `hooks/*.py` |
| AGENTS.md | até 16 KiB injetados | `AGENTS.md` (curto) |
| Comandos | não há pasta `commands/`: slash commands vêm de skills | nenhum (ADR-0009) |

Nomes: skill de plugin = `/<plugin>:<skill>`; subagent de plugin = `<plugin>:<agent>`.

## Campos Claude Code → Devin (agents)

| Claude Code (antes) | Devin (agora) |
|---|---|
| `tools: Read, Write, Edit, Bash, Glob, Grep` | `allowed-tools: [read, grep, glob, edit, exec]` (menor privilégio por agent) |
| `model: opus \| sonnet` | `model: opus \| sonnet` (aliases do Devin) |
| `skills: [...]` | removido; skills citadas em "Skills relevantes" no corpo |
| `permissionMode`, `effort`, `maxTurns`, `memory`, `background`, `isolation`, `color` | removidos (sem equivalente documentado) |

## Pontos a verificar com o CLI real

O Devin CLI não estava instalado ao montar o plugin; estes itens vêm de documentação e precisam de smoke test:

1. Formato de `hooks.json` do plugin (sem wrapper, como `hooks.v1.json`, ou com `{"hooks": {...}}`) e como o
   comando resolve o caminho do script (relativo à raiz do plugin vs. diretório de trabalho).
2. `allowed-tools` em skills/agents: lista YAML (usada aqui) vs. string separada por vírgula.
3. Campo `skills` em `plugin.json` aceitar `"skills"` como pasta.
4. Matchers de hook para a ferramenta de edição (`edit`) e nomes dos campos de `tool_input` (`file_path`).
5. Aliases de `model` (`opus`, `sonnet`) na versão corporativa e eventuais restrições de Team Settings.

6. Hooks usam `python hooks/<script>.py` (caminho relativo): confirmar a resolução pela raiz do plugin; o hook de ADRs localiza as ADRs de time embutidas por `Path(__file__)`, mas só roda se o CLI conseguir executar o comando.

Roteiro de verificação:

```bash
devin plugins install --local .
devin plugins info foundry
# na sessão: /hooks   e   pedir uma revisão ao subagent foundry:java-revisor
echo '{"tool_input":{"command":"git push --force origin main"}}' | python hooks/guarda_exec.py; echo $?   # 2
```

## Limites conhecidos

- Hooks de plugin são *best effort* e falham abertos: nada crítico depende só deles.
- O CLI standalone respeita apenas `.gitignore` (não `.devinignore`).
- Subagents customizados são marcados como experimentais pela documentação do Devin.
