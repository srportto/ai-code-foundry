# Matriz de validação: fluxo × variante → ADR, regras e seções

Quando ler: antes de selecionar as regras candidatas (procedimento, passo 2 e 3 do `SKILL.md`).

Os caminhos são relativos a esta pasta e apontam para a cópia embutida em `../assets/`.

## Sumário

- Como usar esta matriz
- Fluxos e documentos
- Variantes e ADRs
- Seções úteis por tipo de pergunta
- Regras por área

## Como usar esta matriz

1. Pegue o fluxo (1 a 5, mais devolução) e a variante (direto, indireto, Open Finance).
2. Abra o documento do fluxo e variante na tabela abaixo. Em cada um, a seção 7 (Validações) e a seção 4
   (Regras de tempo) são as principais. A seção 15 registra as interpretações em aberto.
3. Monte as candidatas: as regras da área da tabela cuja `Variante` inclui a variante ou `todas`.
4. Para débito automático, o fluxo é `PXA-DEB-*`, e a ADR é a 0011 (ver a linha "Débito automático" abaixo).

## Fluxos e documentos

| Fluxo | Direto | Indireto | Open Finance |
|---|---|---|---|
| 1. Autorização | [Jornada 1](../assets/documentacao/01-autorizacao/direto-jornada-01.md), [Jornada 2](../assets/documentacao/01-autorizacao/direto-jornada-02.md), [Jornada 3](../assets/documentacao/01-autorizacao/direto-jornada-03.md), [Jornada 4](../assets/documentacao/01-autorizacao/direto-jornada-04.md) | [Indireto](../assets/documentacao/01-autorizacao/indireto.md) | [Open Finance](../assets/documentacao/01-autorizacao/open-finance.md) |
| 2. Gestão da autorização | [Direto](../assets/documentacao/02-gestao-autorizacao/direto.md) | [Indireto](../assets/documentacao/02-gestao-autorizacao/indireto.md) | [Open Finance](../assets/documentacao/02-gestao-autorizacao/open-finance.md) |
| 3. Agendamento | [Direto](../assets/documentacao/03-agendamento/direto.md) | [Indireto](../assets/documentacao/03-agendamento/indireto.md) | [Open Finance](../assets/documentacao/03-agendamento/open-finance.md) |
| 4. Gestão do agendamento | [Direto](../assets/documentacao/04-gestao-agendamento/direto.md) | [Indireto](../assets/documentacao/04-gestao-agendamento/indireto.md) | [Open Finance](../assets/documentacao/04-gestao-agendamento/open-finance.md) |
| 5. Efetivação | [Direto](../assets/documentacao/05-efetivacao/direto.md) | [Indireto](../assets/documentacao/05-efetivacao/indireto.md) | [Open Finance](../assets/documentacao/05-efetivacao/open-finance.md) |
| 5. Devolução e MED | [Devolução e MED](../assets/documentacao/05-efetivacao/devolucao-e-med.md) | Igual ao direto | Igual ao direto |

Débito automático não tem fluxo próprio no SPI. Ele é comparado com o Pix Automático em
[debito-automatico](../assets/documentacao/00-referencias/debito-automatico.md).

## Variantes e ADRs

| Área de regra | Prefixo | ADR | Fluxos que a usam |
|---|---|---|---|
| Variantes e caminho do dinheiro | `PXA-VAR-*` | [ADR-PIXAUTO-0002](../assets/adrs-pixauto/ADR-PIXAUTO-0002-variantes-caminho-do-dinheiro.md) | Todos |
| Autorização | `PXA-AUT-*` | [ADR-PIXAUTO-0003](../assets/adrs-pixauto/ADR-PIXAUTO-0003-autorizacao.md) | 1 |
| Gestão da autorização | `PXA-GAU-*` | [ADR-PIXAUTO-0004](../assets/adrs-pixauto/ADR-PIXAUTO-0004-gestao-da-autorizacao.md) | 2 |
| Agendamento | `PXA-AGD-*` | [ADR-PIXAUTO-0005](../assets/adrs-pixauto/ADR-PIXAUTO-0005-agendamento.md) | 3 |
| Gestão do agendamento | `PXA-GAG-*` | [ADR-PIXAUTO-0006](../assets/adrs-pixauto/ADR-PIXAUTO-0006-gestao-do-agendamento.md) | 4 |
| Efetivação e novas tentativas | `PXA-EFT-*` | [ADR-PIXAUTO-0007](../assets/adrs-pixauto/ADR-PIXAUTO-0007-efetivacao-novas-tentativas.md) | 5 |
| Devolução e MED | `PXA-DEV-*` | [ADR-PIXAUTO-0008](../assets/adrs-pixauto/ADR-PIXAUTO-0008-devolucao-e-med.md) | 5 (devolução) |
| Limites, prazos e contas | `PXA-LIM-*`, `PXA-CTA-*` | [ADR-PIXAUTO-0009](../assets/adrs-pixauto/ADR-PIXAUTO-0009-limites-prazos-contas.md) | 1, 3, 5 |
| Comunicações ao cliente | `PXA-COM-*` | [ADR-PIXAUTO-0010](../assets/adrs-pixauto/ADR-PIXAUTO-0010-comunicacoes-ao-cliente.md) | Todos |
| Débito automático × Pix Automático | `PXA-DEB-*` | [ADR-PIXAUTO-0011](../assets/adrs-pixauto/ADR-PIXAUTO-0011-debito-automatico-pix-automatico.md) | Comparação |

A ADR-PIXAUTO-0001 não tem regras. Ela fixa a fonte única, a data de referência e a vigência.

## Seções úteis por tipo de pergunta

Os documentos de fluxo têm a mesma numeração:

| Seção | Conteúdo | Use quando a pergunta for |
|---|---|---|
| 1 | Fluxo e variante | Qual é o caso? |
| 2 | Desenho | Como os blocos se ligam? |
| 3 | Diagrama de sequência | Quem fala com quem, e em que ordem? |
| 4 | Regras de tempo | Prazo, janela, antecedência, horário. |
| 5 | Comunicações ao cliente | O que o cliente recebe? |
| 6 | Comunicações com o SPI ou fluxo interno | Qual mensagem ou API? |
| 7 | Validações | Regra que deve ou não deve ser cumprida. |
| 8 | Preenchimento dos campos | Campo, formato, valor obrigatório. |
| 9 | Tipos de conta | Conta que serve, conta com problema. |
| 10 | Diferenças entre variantes | Direto, indireto, Open Finance ou Pix comum. |
| 11 | Limites | Valor ou quantidade máxima. |
| 12 | Erros e novas tentativas | Código de erro, `RIFL`, `NTAG`. |
| 13 | Situação final | Estado terminal da cobrança ou da autorização. |
| 14 | Experiência nos canais | O que o app mostra. |
| 15 | Interpretações e dúvidas em aberto | Divergência, lacuna, `INDETERMINADO`. |

## Regras por área

Os IDs e os detalhes estão nas tabelas das ADRs. Esta lista só mostra a área e a quantidade, para
você saber onde procurar:

- `PXA-VAR` (3 regras), `PXA-AUT` (5), `PXA-GAU` (4), `PXA-AGD` (8), `PXA-GAG` (4), `PXA-EFT` (5),
  `PXA-DEV` (8), `PXA-LIM` (5) e `PXA-CTA` (4), `PXA-COM` (5), `PXA-DEB` (4).

Total: 55 regras. A ADR de cada área tem a tabela completa, com a coluna `Vigência`.

Para o total atual e a agenda, veja [ADRs do Pix Automático](../assets/adrs-pixauto/README.md).
