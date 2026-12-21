# ADR-PIXAUTO-0003: Autorização

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry
- **Assunto/prefixo:** AUT

## Contexto

- A autorização é o pedido que o cliente confirma no PSP dele. Passa por prazos curtos entre os PSPs e por validações de conta e de documento.

## Decisão

- As regras de confirmação e de conferência de documento valem para as variantes direta e indireta. No Open Finance, o consentimento segue a API (ver ADR-PIXAUTO-0002).

### Regras verificáveis

Em revisão, o achado cita o ID e esta ADR. Regra com `Ajustável: não` é normativa, e a de `sim` registra decisão do projeto sobre divergência ou lacuna.

| ID | Regra | Nível | Severidade | Ajustável | Variante | Vigência | Fonte normativa | Como detectar | Não é violação | Explicação |
|---|---|---|---|---|---|---|---|---|---|---|
| PXA-AUT-01 | PSP do pagador DEVE recusar a autorização com AC01 quando a conta informada não existe. | DEVE | Crítico | não | direto | desde 2025-06-16 | Catálogo do SPI 5.13.2, pain.012, código AC01 | Autorização recebida sem recusa para conta inexistente | Conta que existe, mas está encerrada (AC04) ou bloqueada (AC06) | [ver](../01-pix-auto-documentacao-vigente/01-autorizacao/direto-jornada-01.md#7-validações) |
| PXA-AUT-02 | PSP do pagador DEVE conferir o CPF ou CNPJ do pagador e o idRecorrencia, e recusar com AP02 ou AP04 se não conferirem. | DEVE | Crítico | não | direto | desde 2025-06-16 | Catálogo do SPI 5.13.2, pain.012, códigos AP02 e AP04 | Autorização aceita com documento ou identificador divergentes | Documento com máscara diferente, mas o mesmo número | [ver](../01-pix-auto-documentacao-vigente/01-autorizacao/direto-jornada-01.md#7-validações) |
| PXA-AUT-03 | PSP do pagador DEVERIA confirmar o recebimento da pain.009 em 1 minuto. Passado esse prazo, o PSP do recebedor cancela o pedido com NRES. | DEVERIA | Importante | não | direto | desde 2025-06-16 | Manual de Tempos 7.0, 3.1 | Confirmação de recebimento depois de 1 minuto sem motivo registrado | Pedido cancelado pela empresa antes da confirmação | [ver](../01-pix-auto-documentacao-vigente/01-autorizacao/direto-jornada-01.md#4-regras-de-tempo) |
| PXA-AUT-04 | PSP do recebedor DEVERIA responder à autorização em 1 hora. Se não responder, o cliente é avisado de que não deu certo. | DEVERIA | Importante | não | direto | desde 2025-06-16 | Manual de Tempos 7.0, 3.2 | Resposta da autorização depois de 1 hora sem aviso ao cliente | Pedido expirado pelo prazo de 30 dias da empresa | [ver](../01-pix-auto-documentacao-vigente/01-autorizacao/direto-jornada-01.md#4-regras-de-tempo) |
| PXA-AUT-05 | PSP do pagador NÃO DEVE usar, para a cobrança, conta diferente da informada na autorização, pois a pain.013 não traz o número da conta do pagador. | NÃO DEVE | Crítico | não | todas | desde 2025-06-16 | Catálogo do SPI 5.13.2, pain.013 (campos do pagador) | Cobrança debitada de conta que não é a da autorização | Troca de conta feita pelo próprio cliente, com nova autorização | [ver](../01-pix-auto-documentacao-vigente/00-referencias/tipos-de-conta.md#onde-a-conta-aparece-em-cada-mensagem) |

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Validar só no agendamento | Menos pontos de recusa | A autorização já pode estar inválida | Validação na autorização é a regra da norma |

## Consequências

- Ganhos: recusa cedo, com código correto.
- Perdas aceitas: prazo de 1 minuto exige infraestrutura de resposta rápida.

## Gatilhos de revisão

- Confirmações acima de 1 minuto em mais de 1% das autorizações no trimestre.

## Referências

- [Autorização direta, jornada 1](../01-pix-auto-documentacao-vigente/01-autorizacao/direto-jornada-01.md)
