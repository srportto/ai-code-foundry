---
titulo: ADRs do Pix Automático
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# ADRs do Pix Automático

Registro das decisões sobre o Pix Automático e o débito automático, com as regras verificáveis `PXA-*`. Cada regra liga a norma (ou a divergência e lacuna registrada) à seção do documento que a explica.

- **Data de referência:** 2026-12-20
- **Total de regras:** 55
- **Regras DEVE/NÃO DEVE vigentes:** 36 (ver [checklist](checklist-validacao.md))

## Índice

| ADR | Assunto | Prefixo | Status | Regras |
|---|---|---|---|---|
| [ADR-PIXAUTO-0001](ADR-PIXAUTO-0001-fonte-unica-data-referencia-vigencia.md) | Fonte única, data de referência e ritual de atualização | 0 fonte única | Aceita | 0 |
| [ADR-PIXAUTO-0002](ADR-PIXAUTO-0002-variantes-caminho-do-dinheiro.md) | Variantes e caminho do dinheiro | VAR | Aceita | 3 |
| [ADR-PIXAUTO-0003](ADR-PIXAUTO-0003-autorizacao.md) | Autorização | AUT | Aceita | 5 |
| [ADR-PIXAUTO-0004](ADR-PIXAUTO-0004-gestao-da-autorizacao.md) | Gestão da autorização | GAU | Aceita | 4 |
| [ADR-PIXAUTO-0005](ADR-PIXAUTO-0005-agendamento.md) | Agendamento | AGD | Aceita | 8 |
| [ADR-PIXAUTO-0006](ADR-PIXAUTO-0006-gestao-do-agendamento.md) | Gestão do agendamento | GAG | Aceita | 4 |
| [ADR-PIXAUTO-0007](ADR-PIXAUTO-0007-efetivacao-novas-tentativas.md) | Efetivação e novas tentativas | EFT | Aceita | 5 |
| [ADR-PIXAUTO-0008](ADR-PIXAUTO-0008-devolucao-e-med.md) | Devolução e MED | DEV | Aceita | 8 |
| [ADR-PIXAUTO-0009](ADR-PIXAUTO-0009-limites-prazos-contas.md) | Limites, prazos, tipos de conta | LIM, CTA | Aceita | 9 |
| [ADR-PIXAUTO-0010](ADR-PIXAUTO-0010-comunicacoes-ao-cliente.md) | Comunicações ao cliente | COM | Aceita | 5 |
| [ADR-PIXAUTO-0011](ADR-PIXAUTO-0011-debito-automatico-pix-automatico.md) | Débito automático × Pix Automático | DEB | Aceita | 4 |

## Agenda de vigência

Datas em que uma regra começa ou deixa de valer. Toda regra com `a partir de` ou com fim de vigência aparece aqui.

| Data | O que muda | Regras |
|---|---|---|
| 16/06/2025 | Início de operação do Pix Automático (vigência de base de todas as regras de Pix Automático) | PXA-AGD-01, PXA-AGD-02, PXA-AGD-03, PXA-AGD-04, PXA-AGD-05, PXA-AGD-06, PXA-AGD-07, PXA-AGD-08, PXA-AUT-01, PXA-AUT-02, PXA-AUT-03, PXA-AUT-04, PXA-AUT-05, PXA-COM-01, PXA-COM-02, PXA-COM-03, PXA-COM-04, PXA-COM-05, PXA-CTA-01, PXA-CTA-02, PXA-CTA-04, PXA-DEB-04, PXA-DEV-01, PXA-DEV-02, PXA-DEV-03, PXA-DEV-05, PXA-DEV-06, PXA-DEV-07, PXA-DEV-08, PXA-EFT-01, PXA-EFT-02, PXA-EFT-03, PXA-EFT-04, PXA-GAG-01, PXA-GAG-02, PXA-GAG-03, PXA-GAG-04, PXA-GAU-01, PXA-GAU-02, PXA-GAU-03, PXA-GAU-04, PXA-LIM-01, PXA-LIM-02, PXA-LIM-03, PXA-LIM-04, PXA-LIM-05, PXA-VAR-01, PXA-VAR-02, PXA-VAR-03 |
| 13/10/2025 | Art. 2º-A: recebedor PJ ou entidade não autorizada só usa Pix Automático (Res. CMN 5.251 e Res. BCB 505) | PXA-DEB-01 |
| 20/12/2026 | Data de referência desta revisão; EFT-05 passa a valer (interpretação) | PXA-EFT-05 |
| 01/01/2027 | Fim da exceção de tributos, convênios e planos de saúde em conta de depósito (Res. CMN 5.278 e Res. BCB 544) | PXA-DEB-02 |
| 01/02/2027 | Res. BCB 587: cobrança híbrida e devoluções (arts. 39, 40, 41-A e 11-AA) | PXA-DEV-04 |
| 30/06/2027 | Último dia da Res. CMN 4.790, com a conta-salário recusada (SA01); revogação em 01/07/2027 | PXA-CTA-02, PXA-DEB-04 |
| 01/07/2027 | Res. BCB 587 (conta-salário pagadora só de Pix Automático); Res. BCB 565 (débito automático); revogação da 4.790 (Res. CMN 5.299) | PXA-CTA-03, PXA-DEB-03 |

## Como ler

1. Em cada ADR, a tabela "Regras verificáveis" tem os campos na ordem `ID`, `Regra`, `Nível`, `Severidade`, `Ajustável`, `Variante`, `Vigência`, `Fonte normativa`, `Como detectar`, `Não é violação` e `Explicação`.
2. `Ajustável: não` é norma; `Ajustável: sim` é interpretação ou divergência do projeto. Regra `sim` com decisão INDETERMINADA não deve ser afirmada como fato.
3. Para responder, escolha a regra cuja vigência inclui a data de referência.

## Atualização

Ao mudar uma norma, siga [o ritual de atualização](ADR-PIXAUTO-0001-fonte-unica-data-referencia-vigencia.md). Para regenerar tudo, rode `python scripts/remontar_pixauto.py`, que gera as ADRs, o índice, o checklist e a cópia embutida, e depois valida.
