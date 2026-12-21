# ADR-PIXAUTO-0005: Agendamento

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry
- **Assunto/prefixo:** AGD

## Contexto

- O agendamento é a cobrança enviada pela empresa e aceita pelo PSP do pagador, entre 10 e 2 dias antes da data prevista.
- O agendamento não verifica saldo nem limite diário: essas verificações ficam para a efetivação.

## Decisão

- A janela de envio é de 10 a 2 dias corridos (IN BCB 513, art. 5º). A contagem dos 7 dias de NTAG segue a data de liquidação prevista (IN BCB 513, art. 7º, § 6º), registrada como divergência D1.

### Regras verificáveis

Em revisão, o achado cita o ID e esta ADR. Regra com `Ajustável: não` é normativa, e a de `sim` registra decisão do projeto sobre divergência ou lacuna.

| ID | Regra | Nível | Severidade | Ajustável | Variante | Vigência | Fonte normativa | Como detectar | Não é violação | Explicação |
|---|---|---|---|---|---|---|---|---|---|---|
| PXA-AGD-01 | PSP do recebedor DEVE enviar a primeira cobrança (AGND) de 10 a 2 dias corridos antes da data prevista. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 5º, § 1º | Envio fora da janela de 10 a 2 dias, com código FCD1 ou FCD2 | Envio com atraso por problema da empresa, dentro do art. 5º, § 2º (PXA-AGD-04) | [ver](../01-pix-auto-documentacao-vigente/03-agendamento/direto.md#4-regras-de-tempo) |
| PXA-AGD-02 | PSP do pagador DEVE agendar a cobrança em até 2 horas após receber a pain.013. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 6º | Agendamento feito depois de 2 horas, sem motivo registrado | Falta de resposta do PSP do pagador: a norma não diz o que fazer (lacuna L5) | [ver](../01-pix-auto-documentacao-vigente/03-agendamento/direto.md#15-interpretações-e-dúvidas-em-aberto) |
| PXA-AGD-03 | PSP do pagador NÃO DEVE agendar cobrança com valor diferente do fixo (AM09) ou acima do valor máximo do cliente (AM02). | NÃO DEVE | Crítico | não | todas | desde 2025-06-16 | Catálogo do SPI 5.13.2, pain.014, códigos AM09 e AM02 | Agendamento aceito com valor diferente do fixo ou acima do máximo | Valor máximo desligado (sem limite), conforme PXA-LIM-02 | [ver](../01-pix-auto-documentacao-vigente/03-agendamento/direto.md#7-validações) |
| PXA-AGD-04 | PSP do recebedor DEVE reenviar a cobrança recusada até 2 dias antes da data prevista. Depois disso, a recusa é FCD2. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 6º, § 2º | Reenvio depois de 2 dias antes da data prevista | Reenvio dentro do prazo, mesmo que a primeira tentativa tenha sido FCD1 | [ver](../01-pix-auto-documentacao-vigente/03-agendamento/direto.md#4-regras-de-tempo) |
| PXA-AGD-05 | Cobrança por NTAG DEVE ocorrer até 7 dias corridos após a data prevista original, em no máximo 3 datas, sem passar do próximo ciclo. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 7º, §§ 6º e 7º | NTAG depois do 7º dia, ou em quarta data, ou dentro do ciclo seguinte | NTAG dentro dos limites, mesmo que o vencimento tenha sido empurrado para o próximo dia útil | [ver](../01-pix-auto-documentacao-vigente/03-agendamento/direto.md#4-regras-de-tempo) |
| PXA-AGD-06 | Para contar os 7 dias de NTAG, o PSP DEVERIA usar a data de liquidação prevista da instrução original, e não o vencimento (divergência D1). | DEVERIA | Importante | sim | todas | desde 2025-06-16 | IN BCB 513/2024, art. 7º, § 6º (adotada no lugar do campo DTNT do Catálogo, divergência D1) | Contagem de NTAG a partir do vencimento, quando o vencimento foi adiado para o próximo dia útil | Vencimento igual à data prevista (sem ajuste de dia útil), em que as duas leituras coincidem | [ver](../01-pix-auto-documentacao-vigente/00-referencias/divergencias-e-lacunas.md) |
| PXA-AGD-07 | PSP do recebedor DEVE enviar a RIFL até as 21h do dia previsto. Depois disso, o PSP do pagador não aceita mais. | DEVE | Crítico | não | todas | desde 2025-06-16 | IN BCB 513/2024, art. 7º, § 14 | RIFL enviada depois das 21h do dia previsto | RIFL sem limite de número: a norma não define quantidade (lacuna L6) | [ver](../01-pix-auto-documentacao-vigente/03-agendamento/direto.md#4-regras-de-tempo) |
| PXA-AGD-08 | PSP do pagador NÃO DEVERIA recusar o agendamento por falta de saldo ou de limite diário: essas verificações ocorrem na efetivação. | NÃO DEVERIA | Importante | sim | todas | desde 2025-06-16 | Leitura nossa dos arts. 6º e 7º da IN BCB 513/2024 (registrada na seção 7 de agendamento/direto.md) | Agendamento recusado com AM04 ou por limite diário | Recusa de agendamento por valor ou data (outras regras) | [ver](../01-pix-auto-documentacao-vigente/03-agendamento/direto.md#7-validações) |

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Contar a NTAG pelo vencimento | Mais simples | Diverge da IN 513 quando o vencimento muda de dia | A IN 513 prevalece pela ordem de confiança |

## Consequências

- Ganhos: regras de tempo verificáveis.
- Perdas aceitas: D1 pode gerar diferença de um dia em casos de ajuste de dia útil.

## Gatilhos de revisão

- O Catálogo ou a IN 513 mudarem a base da contagem da NTAG.

## Referências

- [Agendamento, direto](../01-pix-auto-documentacao-vigente/03-agendamento/direto.md)
