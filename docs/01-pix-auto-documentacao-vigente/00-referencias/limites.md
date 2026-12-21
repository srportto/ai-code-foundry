---
titulo: Limites
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Limites

**Usado em:** [01-autorizacao/direto-jornada-01.md](../01-autorizacao/direto-jornada-01.md), [02-gestao-autorizacao/direto.md](../02-gestao-autorizacao/direto.md), [02-gestao-autorizacao/open-finance.md](../02-gestao-autorizacao/open-finance.md), [03-agendamento/direto.md](../03-agendamento/direto.md), [03-agendamento/open-finance.md](../03-agendamento/open-finance.md), [04-gestao-agendamento/direto.md](../04-gestao-agendamento/direto.md), [04-gestao-agendamento/open-finance.md](../04-gestao-agendamento/open-finance.md) e [05-efetivacao/direto.md](../05-efetivacao/direto.md). Para rever este arquivo, veja [como atualizar](como-atualizar.md).

## Limites de valor

| Limite | Quem define | Vale para | Quando é verificado | Se passar |
|---|---|---|---|---|
| **Valor máximo** | Cliente, se quiser | Cada cobrança de uma autorização de valor variável | No **agendamento** | `pain.014` com `AM02`. No Open Finance, `LIMITE_VALOR_TRANSACAO_CONSENTIMENTO_EXCEDIDO` |
| **Piso do valor máximo** | Empresa, se quiser | O menor valor máximo que o cliente pode definir | Quando o cliente define o valor máximo | O app não aceita o valor |
| **Limite diário do Pix Automático** | PSP do pagador | A soma do dia, por conta | Na **efetivação** | Não paga. Avisa e tenta entre 18h e 21h |

### Valor máximo

- Começa **desligado**. O cliente pode ligar, mudar ou desligar a qualquer momento.
- A mudança vale só para **agendamentos futuros**.
- Não se aplica à `RIFL`, nem ao pagamento imediato da jornada 3.

### Limite diário

- É obrigatório para pagador **pessoa física**, com base no perfil de risco e no comportamento dele.
- É independente dos outros limites do Pix.
- Vale o limite do dia em que o pagamento é **feito**, e não o do agendamento.
- O cliente pede aumento ou redução pelo app. A redução é imediata, e o aumento é respondido em até 8 horas.

## Limites de quantidade

| Limite | Valor | Se passar | Fonte |
|---|---|---|---|
| Cobranças por ciclo | 1, sem contar `RIFL` e `NTAG` | Recusa do agendamento | Manual de Padrões, Anexo IV, 4.3.1 |
| Datas de `NTAG` | 3, em 7 dias corridos | `QUNT` ou `DTNT` | IN 513, art. 7º, §§ 6º e 7º |
| Datas de nova tentativa no Open Finance | 3, em 7 dias corridos, ou 5 se for semanal | `LIMITE_TENTATIVAS_EXCEDIDO` ou `FORA_PRAZO_PERMITIDO` | Tentativas, API 2.2.1 |
| Reenvios `RIFL` no dia | A norma **não define um número**. O limite é o horário: 21h | Não aceita mais | IN 513, art. 7º, § 14 |
| Tentativas do PSP do pagador no dia, antes de a ordem ir ao SPI | Mínimo de 2, se a primeira falhar. Sem máximo, até as 21h | | IN 513, art. 7º, § 3º |
| Cobranças em uma `pain.013` | 500 | | Catálogo, `pain.013` |

## Fontes

- IN BCB 512/2024, arts. 9º a 12.
- IN BCB 513/2024, arts. 6º e 7º.
- Requisitos Mínimos para a Experiência do Usuário 7.3, capítulo do Pix Automático, itens 3, 28 a 31 e 37 a 39.
- Catálogo do SPI 5.13.2, `pain.009`, `pain.013` e `pain.014`.
