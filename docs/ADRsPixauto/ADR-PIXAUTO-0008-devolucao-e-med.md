# ADR-PIXAUTO-0008: Devolução e MED

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry
- **Assunto/prefixo:** DEV

## Contexto

- A devolução pode ser pedida pelo cliente (MED) até 80 dias da transação, e iniciada até 90 dias dela. A partir de 01/02/2027, a Res. BCB 587 muda o prazo da cobrança híbrida paga por boleto.

## Decisão

- Os prazos do MED e da devolução seguem a norma. A devolução entre PSPs diferentes segue o SPI. A devolução no mesmo PSP, nos livros dele, fica como lacuna L14 (interpretação do projeto).

### Regras verificáveis

Em revisão, o achado cita o ID e esta ADR. Regra com `Ajustável: não` é normativa, e a de `sim` registra decisão do projeto sobre divergência ou lacuna.

| ID | Regra | Nível | Severidade | Ajustável | Variante | Vigência | Fonte normativa | Como detectar | Não é violação | Explicação |
|---|---|---|---|---|---|---|---|---|---|---|
| PXA-DEV-01 | Na devolução por cobrança indevida (MED), o PSP DEVE devolver ao cliente em 24 horas após o pedido, com recursos próprios. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 15 | Devolução feita depois de 24 horas do pedido, ou com recurso do cliente | Devolução ainda em análise dentro do prazo | [ver](../01-pix-auto-documentacao-vigente/05-efetivacao/devolucao-e-med.md#4-regras-de-tempo) |
| PXA-DEV-02 | Iniciar devolução no MED DEVE acontecer até 90 dias da transação original. Depois disso, não há mais devolução. | DEVE | Crítico | não | todas | desde 2025-06-16 | Regulamento do Pix (Res. BCB 1/2020), art. 41-A, II | Pedido de devolução aceito depois de 90 dias | Pedido dentro de 90 dias, mesmo que a análise dure mais | [ver](../01-pix-auto-documentacao-vigente/05-efetivacao/devolucao-e-med.md#4-regras-de-tempo) |
| PXA-DEV-03 | Contestação no MED NÃO DEVERIA ser aceita depois de 80 dias da transação. | NÃO DEVERIA | Importante | não | todas | desde 2025-06-16 | Requisitos Mínimos para a Experiência do Usuário 7.3, capítulo MED | Contestação aceita depois de 80 dias | Contestação dentro de 80 dias, mesmo que a devolução venha depois | [ver](../01-pix-auto-documentacao-vigente/05-efetivacao/devolucao-e-med.md#4-regras-de-tempo) |
| PXA-DEV-04 | A partir de 01/02/2027, na cobrança híbrida paga por boleto, a devolução DEVE ser feita em 24 horas. | DEVE | Crítico | não | todas | a partir de 2027-02-01 | Res. BCB 587/2026, art. 41-A, § 3º | Devolução de cobrança híbrida paga por boleto feita depois de 24 horas | Cobrança híbrida que não foi paga por boleto | [ver](../01-pix-auto-documentacao-vigente/05-efetivacao/devolucao-e-med.md#mudanças-já-anunciadas) |
| PXA-DEV-05 | Quando cliente e empresa estão no mesmo PSP, o PSP DEVERIA devolver e se ressarcir nos próprios livros (lacuna L14). | DEVERIA | Importante | sim | direto | desde 2025-06-16 | Lacuna L14, registrada em divergencias-e-lacunas.md (as normas não tratam do caso) | Devolução do mesmo PSP feita por SPI quando poderia ser nos livros | Devolução entre PSPs diferentes, que segue o SPI | [ver](../01-pix-auto-documentacao-vigente/00-referencias/divergencias-e-lacunas.md) |
| PXA-DEV-06 | PSP do recebedor DEVERIA concluir a solicitação pix_automatico no DICT em 48 horas, no percentil 95 (indicador da ANS). | DEVERIA | Importante | sim | todas | desde 2025-06-16 | Manual de Tempos 7.0, 4.2.1.9 (lacuna L12) | Percentil 95 das solicitações acima de 48 horas | Solicitação ainda pendente por causa do próprio cliente | [ver](../01-pix-auto-documentacao-vigente/05-efetivacao/devolucao-e-med.md#15-interpretações-e-dúvidas-em-aberto) |
| PXA-DEV-07 | A pacs.004 de devolução DEVE trazer no idFimAFim (OrgnlEndToEndId) o E2E da pacs.008 original, e no idOperacao (RtrId) um identificador único, com 32 caracteres no formato D, ISPB do agente, yyyyMMddHHmm em UTC e sequencial de 11 caracteres. | DEVE | Crítico | não | todas | desde 2025-06-16 | Catálogo do SPI 5.13.2, planilha PACS004 (campos OrgnlEndToEndId e ReturnIdentification); Manual Operacional do DICT 8.5 | pacs.004 sem idFimAFim, com E2E diferente do da pacs.008 original, ou com idOperacao fora do formato ou repetido | idOperacao gerado pelo participante indireto, com o ISPB dele, que é válido | [ver](../01-pix-auto-documentacao-vigente/00-referencias/mensagens-e-campos.md#pacs004-devolução-de-pagamento-liquidado) |
| PXA-DEV-08 | Na devolução de golpe (fundada suspeita de fraude, MED de fraude), a pacs.004 DEVE usar o código FR01 em codigoDevolucao. | DEVE | Crítico | não | todas | desde 2025-06-16 | Catálogo do SPI 5.13.2, planilha PACS004 (domínio FR01); Manual Operacional do DICT 8.5, capítulo 20 (Recuperação de Valores) | pacs.004 de golpe com codigoDevolucao diferente de FR01 | Cobrança indevida por erro do PSP do pagador: segue o fluxo 17.3 do DICT, com pacs.008 e REFU, não pacs.004 | [ver](../01-pix-auto-documentacao-vigente/05-efetivacao/devolucao-e-med.md#13-situação-final) |

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Devolver só pelo SPI | Padronizado | Mesmo PSP não precisa do SPI | Lacuna L14 em aberto |

## Consequências

- Ganhos: prazos verificáveis.
- Perdas aceitas: L14 segue em aberto.

## Gatilhos de revisão

- Resposta do BCB sobre L14 ou L12.

## Referências

- [Devolução e MED](../01-pix-auto-documentacao-vigente/05-efetivacao/devolucao-e-med.md)
