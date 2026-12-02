# ai-code-foundry

Plugin **`foundry`** para o [Devin CLI](https://docs.devin.ai/cli): skills, subagents, rules e hooks para
engenharia Java/Spring, arquitetura, resiliência e **code review guiado por ADR**.

## Instalação

```bash
# a partir do GitHub
devin plugins install srportto/ai-code-foundry

# a partir de uma cópia local (desenvolvimento)
devin plugins install --local .

devin plugins info foundry
```

Skills ficam disponíveis como `/foundry:<skill>` e subagents como `foundry:<agent>`. Dentro da sessão, `/hooks`
lista os hooks carregados.

## O que vem no plugin

**Skills** (carregadas pelo modelo/agents conforme o assunto): `api-rest-design`,
`arquitetura-limpa-java`, `banco-de-dados-performance`, `chaos-engineer`, `cloud-architect`, `configuracao-java`,
`criar-aplicacao-java`, `design-system-architecture`, `devops-cicd`, `dynamodb-java`, `gerar-diagramas`,
`java-moderno`, `mensageria-sqs-kafka`, `monitoramento-java`, `padroes-de-projeto-java`, `persistencia-jpa`,
`python-pro`, `qualidade-codigo-java`, `refinamento-de-historias`, `remover-imports-nao-usados`,
`resiliencia-controle-fluxo-java`, `revisao-de-codigo-java`, `seguranca-aplicacao-java`, `spring-data-redis`,
`terraform-engineer`, `testes-sistemas-java`, `adr-padroes-java`.

**Subagents:** `java-construtor`, `java-revisor`, `refatorador-java`, `projetista-api`, `arquiteto-sistemas`,
`arquiteto-cloud`, `engenheiro-devops`, `engenheiro-seguranca`, `engenheiro-chaos`,
`especialista-banco-dados`, `especialista-monitoramento`.

**Rules:** idioma PT-BR (sempre ativa), estilo Java (`**/*.java`), ADRs (decisão do modelo).

**Hooks:** contexto de ADRs no início da sessão, bloqueio de comandos destrutivos óbvios, lembrete de que
`-DskipTests` não é evidência e lembrete de revisão após editar `.java`.

## Code review com ADR

O `java-revisor` descobre as ADRs do projeto (`docs/ADRs/`, `docs/adr/`, `adr/`), usa só as `Aceita`, cita
`ID (ADR-NNNN)` em cada achado, entrega a seção **Conformidade com ADRs** e recomenda uma ADR quando o diff
introduz decisão arquitetural sem registro. Detalhes: `skills/revisao-de-codigo-java/references/revisao-guiada-por-adr.md`.

## ADRs de time

`docs/ADrsTeam/` formaliza os combinados de codificação do time: 16 ADRs (uma por assunto), com as 169 regras verificáveis do registro adotadas sem ajustes, e um `checklist-pr.md` com as regras obrigatórias. Nascem `Proposta`; ao aprovar, mude o `Status` para `Aceita` — só então o `java-revisor` e o hook de sessão as tratam como regra. Exceções entram em "Ajustes do projeto" (só regras `Ajustável: sim`). O validador detecta deriva em relação ao registro.

## Desenvolvimento

```bash
python scripts/validar.py                              # skills, agents, hooks, rules, ADRs, plugin
python -m unittest discover -s hooks -p "teste_*.py"   # hooks
```

- Decisões do repositório: [docs/ADRs](docs/ADRs/README.md).
- Compatibilidade com o Devin CLI e pontos a verificar: [docs/devin-compat.md](docs/devin-compat.md).
- Regras de contribuição: [AGENTS.md](AGENTS.md).

## Licença

MIT.
