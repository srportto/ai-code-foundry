# ADR-PIXAUTO-0010: Comunicações ao cliente

- **Status:** Aceita
- **Tipo:** decisão
- **Data:** 2026-12-20
- **Responsáveis:** mantenedores do ai-code-foundry
- **Assunto/prefixo:** COM

## Contexto

- O PSP avisa o cliente pagador de agendamento, de falta de saldo ou de limite, de pagamento e de cancelamento. No Open Finance, o aviso de consentimento é do PSI.

## Decisão

- O cliente só pode desligar o aviso de agendamento feito. Os demais avisos são obrigatórios.

### Regras verificáveis

Em revisão, o achado cita o ID e esta ADR. Regra com `Ajustável: não` é normativa, e a de `sim` registra decisão do projeto sobre divergência ou lacuna.

| ID | Regra | Nível | Severidade | Ajustável | Variante | Vigência | Fonte normativa | Como detectar | Não é violação | Explicação |
|---|---|---|---|---|---|---|---|---|---|---|
| PXA-COM-01 | Ao cliente pagador, o PSP DEVERIA avisar o agendamento feito, com que é Pix Automático, a empresa, o valor e a data. Só este aviso pode ser desligado pelo cliente. | DEVERIA | Importante | não | todas | desde 2025-06-16 | Requisitos Mínimos para a Experiência do Usuário 7.3, item 44 | Agendamento feito sem aviso ao cliente, com o aviso ainda ligado | Cliente que desligou o aviso de agendamento feito | [ver](../01-pix-auto-documentacao-vigente/00-referencias/comunicacoes-ao-cliente.md#ao-cliente-pagador) |
| PXA-COM-02 | Após falta de saldo, o PSP DEVERIA avisar o motivo, a nova tentativa no mesmo dia e o horário da última tentativa. | DEVERIA | Importante | não | todas | desde 2025-06-16 | Requisitos Mínimos para a Experiência do Usuário 7.3, item 45 | Aviso de falta de saldo sem a hora da última tentativa | Aviso de falta de saldo após a última tentativa, em que a hora já não se aplica | [ver](../01-pix-auto-documentacao-vigente/00-referencias/comunicacoes-ao-cliente.md#ao-cliente-pagador) |
| PXA-COM-03 | Os avisos de não pagamento, de pagamento feito e de cancelamento NÃO DEVERIAM poder ser desligados pelo cliente. | NÃO DEVERIA | Importante | não | todas | desde 2025-06-16 | Requisitos Mínimos para a Experiência do Usuário 7.3, itens 45 a 52 | Opção de desligar um desses avisos | Desligar o aviso de agendamento feito (PXA-COM-01) | [ver](../01-pix-auto-documentacao-vigente/00-referencias/comunicacoes-ao-cliente.md#ao-cliente-pagador) |
| PXA-COM-04 | No Open Finance, o PSI NÃO DEVE dizer à empresa que faltou saldo ou limite, nem informar o valor máximo do cliente. | NÃO DEVE | Crítico | não | open-finance | desde 2025-06-16 | Guia do Pix Automático no Open Finance, seção 2.2 | Aviso à empresa com motivo de saldo ou limite, ou com o valor máximo | Aviso de cancelamento ou de agendamento feito, que é permitido | [ver](../01-pix-auto-documentacao-vigente/00-referencias/comunicacoes-ao-cliente.md#à-empresa) |
| PXA-COM-05 | PSP do recebedor DEVERIA avisar a empresa quando a autorização for confirmada ou cancelada, e quando o agendamento for feito. | DEVERIA | Importante | não | direto | desde 2025-06-16 | Manual de Fluxos 2.1, seções 5.1 e 5.2.1.1 | Autorização confirmada sem aviso à empresa | Aviso pela API Pix ou pelo arquivo padronizado, conforme o canal | [ver](../01-pix-auto-documentacao-vigente/00-referencias/comunicacoes-ao-cliente.md#à-empresa) |

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Permitir desligar todos os avisos | Menos ruído | Contraria o item 44 e os seguintes | Requisito de experiência |

## Consequências

- Ganhos: aviso obrigatório rastreável.
- Perdas aceitas: mais notificações ao cliente.

## Gatilhos de revisão

- Nova versão dos Requisitos Mínimos 7.3.

## Referências

- [Comunicações ao cliente](../01-pix-auto-documentacao-vigente/00-referencias/comunicacoes-ao-cliente.md)
