---
titulo: Tipos de conta
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Tipos de conta

**Usado em:** [01-autorizacao/direto-jornada-01.md](../01-autorizacao/direto-jornada-01.md), [03-agendamento/direto.md](../03-agendamento/direto.md), [03-agendamento/open-finance.md](../03-agendamento/open-finance.md) e [05-efetivacao/direto.md](../05-efetivacao/direto.md). Para rever este arquivo, veja [como atualizar](como-atualizar.md).

## Quais contas servem

| Código | Conta | Pagador no Pix Automático | Recebedor no Pix Automático |
|---|---|---|---|
| `CACC` | Corrente | Sim | Sim |
| `SVGS` | Poupança | Sim | Sim |
| `TRAN` | Pagamento | Sim | Sim |
| `SLRY` | Salário | **Não.** A autorização é recusada com `SA01` | **Não** |
| `OTHR` | Conta PI do próprio participante | Não se aplica | Não se aplica |

O recebedor precisa ser empresa, com CNPJ ativo há pelo menos 6 meses e sem indícios de fraude.

## Onde a conta aparece em cada mensagem

| Mensagem | Conta do pagador | Conta do recebedor |
|---|---|---|
| `pain.009`, `pain.011`, `pain.012` | Número e agência, **sem o tipo** | Não vai. Só CNPJ e PSP |
| `pain.013` | **Não vai.** Só CPF ou CNPJ e PSP | Número, agência e tipo |
| `pain.014` | Não vai | Não vai. Só CNPJ e PSP |
| `pacs.008` | Número, agência e tipo | Número, agência e tipo |
| `trck.002` | Número, agência e tipo | Número, agência e tipo |

Por isso, o PSP do pagador precisa **guardar a conta da autorização**: ela não volta na cobrança.

## Como preencher

- **Número:** até 20 dígitos, com o dígito verificador. Letra vira `0`.
- **Agência:** até 4 dígitos, sem o dígito verificador. Só se a conta tiver agência.

## Conta com problema

| Situação da conta do pagador | Na autorização (`pain.012`) | No agendamento (`pain.014`) |
|---|---|---|
| Não localizada | `AC01` | Não há código específico |
| Agência não localizada | `AP03` | Não há código específico |
| Encerrada | `AC04` | `AC05` |
| Bloqueada | `AC06` | `AC06` |
| Conta-salário | `SA01` | Não há código específico |

| Situação da conta do recebedor | Na efetivação (`pacs.002`) |
|---|---|
| Inexistente ou inválida | `AC03` |
| Bloqueada | `AC06` |
| Encerrada | `AC07` |
| Tipo errado | `AC14` |

## Mudanças já anunciadas

Vale o que está nas tabelas acima até a data indicada. Antes dela, a versão atual continua certa.

| Data | O que muda | O que rever aqui |
|---|---|---|
| 01/07/2027 | Res. BCB 587, art. 3º, f, do Regulamento: a conta-salário passa a poder **pagar** só Pix Automático. Continua **vedado** receber outros Pix, salvo os enviados pelo Tesouro Nacional e as devoluções | Linha `SLRY` da tabela "Quais contas servem" e a linha de conta-salário da tabela "Conta com problema" |
| 01/07/2027 | Res. BCB 587, art. 11-S, § 3º: as alíneas c e d do art. 11-Q, § 1º, VII, não se aplicam à conta-salário. A equivalência com as jornadas 3 e 4 é a confirmar (lacuna L18) | [Autorização, jornadas 3 e 4](../01-autorizacao/direto-jornada-03.md) |

## Fontes

- Catálogo do SPI 5.13.2: `pain.009`, `pain.011`, `pain.012`, `pain.013`, `pain.014`, `pacs.008`, `pacs.002` e `trck.002`.
- Regulamento do Pix (Resolução BCB 1/2020), art. 11-T, § 1º.
- Resolução BCB 587/2026, art. 3º, alínea f, art. 11-S, § 3º, e art. 5º (vigência).
