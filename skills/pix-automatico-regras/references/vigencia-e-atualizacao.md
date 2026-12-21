# Vigência e atualização

Quando ler: ao fixar a data de referência, ao decidir se uma regra vale, ou quando sair uma norma, book ou manual novo.

## Sumário

- Data de referência
- Como ler a vigência
- Agenda de datas-chave
- Quando a documentação pode estar velha
- O que fazer quando sai norma nova

## Data de referência

- Padrão: `normas_conferidas_em` do README da documentação (`assets/documentacao/README.md`). Na cópia atual, é 2026-12-20.
- Se o usuário disser uma data, use essa. Diga na resposta qual data foi usada.
- Nunca use a data do sistema sem confirmar com o usuário. A data de referência é a da última conferência das normas, não a de hoje.

## Como ler a vigência

Cada regra tem uma coluna `Vigência` com uma destas formas:

| Forma | Significa | Vale na data de referência se |
|---|---|---|
| `desde AAAA-MM-DD` | Começou nessa data e não tem fim | data ≥ início |
| `a partir de AAAA-MM-DD` | Começa nessa data (ainda pode não valer) | data ≥ início |
| `AAAA-MM-DD a AAAA-MM-DD` | Vale só no intervalo | início ≤ data ≤ fim |

Exemplo: `PXA-CTA-02`, `2025-06-16 a 2027-06-30`, vale em 2026-12-20 e deixa de valer em 01/07/2027.
`PXA-CTA-03`, `a partir de 2027-07-01`, não vale ainda.

Regra que não vale na data não entra na conclusão, mesmo que seja `DEVE`. Diga que ela começa depois, e em que data.

## Agenda de datas-chave

A agenda completa está em [ADRs do Pix Automático](../assets/adrs-pixauto/README.md). Os marcos principais:

| Data | Marco |
|---|---|
| 16/06/2025 | Início de operação do Pix Automático |
| 13/10/2025 | Art. 2º-A: recebedor PJ ou entidade não autorizada usa só Pix Automático (`PXA-DEB-01`) |
| 01/01/2027 | Fim da exceção de tributos, convênios e planos de saúde em conta de depósito (`PXA-DEB-02`) |
| 01/02/2027 | Res. BCB 587: cobrança híbrida e devoluções (`PXA-DEV-04`) |
| 30/06/2027 | Último dia da Res. CMN 4.790 para a conta-salário (`PXA-CTA-02`) |
| 01/07/2027 | Res. BCB 565 reescreve a Res. BCB 51; Res. CMN 5.299 revoga a 4.790; conta-salário só paga por Pix Automático (`PXA-CTA-03`, `PXA-DEB-03`) |
| 01/01/2028 | Exceção das contas pré-pagas (Res. BCB 631), registrada no README das normas |

## Quando a documentação pode estar velha

A documentação tem `revisar_ate` no front matter (hoje 2027-02-01 nas ADRs e nos fluxos). Se a data de
referência passar desse prazo, ou se o validador der aviso de `revisar_ate` ou de `proxima_revisao_obrigatoria`
vencida, diga isso antes de responder. Peça para confirmar a norma na fonte oficial antes de dar veredicto de
CONFORME.

Também diga se o `catalogo_spi` dos documentos divergir. Os fluxos usam a versão 5.13.2.

## O que fazer quando sai norma nova

Siga o ritual de [como-atualizar](../assets/documentacao/00-referencias/como-atualizar.md). Em resumo:

1. Coloque a norma ou o book na pasta de origem (`docs/00-normas-gerais-vigentes` ou `docs/01-todos-books-spi`), sem zip.
2. Atualize o resumo da norma e a documentação de fluxo afetada, com o link para a fonte.
3. Se a mudança cria, altera ou revoga uma regra, atualize a tabela da ADR e a agenda. Se for uma decisão nova,
   registre uma ADR nova no fim da lista.
4. Rode `python scripts/sincronizar_pixauto.py` para atualizar a cópia embutida nesta skill.
5. Rode `python scripts/validar.py` e corrija os erros. O validador confere a cópia, os links, a agenda e o checklist.
6. Atualize `normas_conferidas_em` e `revisar_ate` no front matter, somente depois de conferir a norma.

Não mude `Ajustável` de `sim` para `não` só porque a norma nova parece fechar o assunto. Primeiro confira o texto
oficial, e depois registre a decisão na ADR.
