---
titulo: Variantes e cenários
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Variantes e cenários

**Usado em:** [01-autorizacao/direto-jornada-01.md](../01-autorizacao/direto-jornada-01.md), [01-autorizacao/direto-jornada-02.md](../01-autorizacao/direto-jornada-02.md), [01-autorizacao/direto-jornada-03.md](../01-autorizacao/direto-jornada-03.md), [01-autorizacao/direto-jornada-04.md](../01-autorizacao/direto-jornada-04.md), [01-autorizacao/indireto.md](../01-autorizacao/indireto.md), [02-gestao-autorizacao/direto.md](../02-gestao-autorizacao/direto.md), [02-gestao-autorizacao/indireto.md](../02-gestao-autorizacao/indireto.md), [02-gestao-autorizacao/open-finance.md](../02-gestao-autorizacao/open-finance.md), [03-agendamento/direto.md](../03-agendamento/direto.md), [03-agendamento/indireto.md](../03-agendamento/indireto.md), [03-agendamento/open-finance.md](../03-agendamento/open-finance.md), [04-gestao-agendamento/direto.md](../04-gestao-agendamento/direto.md), [04-gestao-agendamento/indireto.md](../04-gestao-agendamento/indireto.md), [04-gestao-agendamento/open-finance.md](../04-gestao-agendamento/open-finance.md), [05-efetivacao/devolucao-e-med.md](../05-efetivacao/devolucao-e-med.md), [05-efetivacao/direto.md](../05-efetivacao/direto.md), [05-efetivacao/indireto.md](../05-efetivacao/indireto.md) e [05-efetivacao/open-finance.md](../05-efetivacao/open-finance.md). Para rever este arquivo, veja [como atualizar](como-atualizar.md).

## As três variantes

| Variante | O que é | Quem fala com o BCB |
|---|---|---|
| **Direto** | O PSP tem Conta PI e se conecta ao SPI | O próprio PSP |
| **Indireto** | O PSP não tem Conta PI. Usa a de um participante direto, o **liquidante** | O liquidante, em nome dele |
| **Open Finance** | Um iniciador (PSI) pede a autorização e envia as cobranças por API. Ele nunca guarda o dinheiro | O PSP do pagador, só na hora de pagar |

- As variantes se misturam: o pagador pode estar em um PSP direto, e o recebedor, em um indireto.
- O PSP indireto tem **um só liquidante** por vez.
- O PSI faz o papel do PSP do recebedor até o pagamento. A API substitui as mensagens `pain` e `camt`.

## Para onde vai o dinheiro

Só a efetivação move dinheiro. O caminho depende de duas perguntas: os clientes são do mesmo PSP? Os PSPs têm o mesmo liquidante?

| Cenário | Caminho do pagamento | Direto | Indireto | Open Finance |
|---|---|---|---|---|
| PSPs diferentes, liquidantes diferentes | SPI | Sim | Sim | Sim |
| PSPs diferentes, mesmo liquidante | Livros do liquidante, fora do SPI | Não existe: cada direto é o próprio liquidante | Sim | Sim |
| Mesmo PSP, mesmo liquidante | Livros do PSP, fora do SPI | Sim | Sim | Sim |
| Mesmo PSP, liquidantes diferentes | Não existe | Não | Não | Não |

Também vai por fora do SPI o pagamento entre um indireto e o próprio liquidante dele. Se a ordem for ao SPI nesses casos, ele recusa com `AG12`.

O pagamento feito fora do SPI precisa ser informado ao BCB pela `trck.002`.

## Comparação com o Pix comum

"Pix comum" aqui é o Pix feito pelo próprio cliente, na hora ou agendado.

| Tema | Pix Automático | Pix na hora | Pix Agendado | Débito automático |
|---|---|---|---|---|
| Quem começa cada pagamento | A empresa, com base na autorização | O cliente | O cliente | O credor, com base na autorização |
| Quando o cliente confirma | Uma vez, na autorização | A cada pagamento | Ao agendar | Uma vez, na autorização (prévia e expressa a partir de 01/07/2027) |
| Mensagens antes do pagamento | `pain.013` e `pain.014` | Nenhuma | Nenhuma | Comunicação eletrônica entre as instituições, fora do SPI (4.790, art. 5º, I) |
| Usa chave Pix? | Não | Pode usar | Pode usar | Não |
| Quem recebe | Só empresa (CNPJ) | Qualquer pessoa | Qualquer pessoa | Depende do art. 2º-A, com a lacuna L15 |
| Janelas de envio | 0h às 8h e 18h às 21h | Na hora | 0h às 8h e 18h às 21h | Sem janela definida nas normas. A data pode vir na autorização (art. 3º, § 3º) |
| Falta de limite na primeira janela | Avisa e tenta de novo entre 18h e 21h | Não se aplica | Só avisa | Não previsto na 4.790 |
| Nova tentativa após o vencimento | Sim, se a autorização permitir | Não | Não | Não previsto na 4.790. Débito em data diferente, por opção do titular, só a partir de 01/07/2027 (565, art. 4º, V, c) |
| Data que não existe no mês | O ciclo começa no dia existente **anterior** | Não se aplica | Paga no **primeiro dia do mês seguinte** | Não previsto |
| `formaDeIniciacao` | `AUTO` | `QRDN`, `QRES`, `DICT`, `MANU` e outras | As mesmas do Pix na hora | Não se aplica |
| `tipoPrioridadePagamento` | `PAGAGD` | `PAGPRI` | `PAGAGD` | Não se aplica |
| Convênio entre os bancos | Não se aplica: as mensagens passam pelo SPI | Não se aplica | Não se aplica | Não há regra de convênio na 4.790 |
| Quem autoriza e onde | O cliente, no app do PSP do pagador, pelas jornadas da [autorização](../01-autorizacao/README.md) | Não se aplica | Não se aplica | O titular, na depositária ou pela destinatária (4.790, art. 3º, § 1º) |
| Cancelamento | Pelo cliente, no PSP do pagador. Ver a [gestão da autorização](../02-gestao-autorizacao/README.md) | Não se aplica | Não se aplica | Pelo titular, na depositária ou pela destinatária (4.790, art. 6º). Acatamento em 2 dias úteis (art. 8º) |
| Base normativa | Regulamento do Pix (Resolução BCB 1/2020) | Regulamento do Pix | Regulamento do Pix | Res. CMN 4.790/2020 (depósitos e conta-salário); Res. BCB 51/2020 (pré-paga). Ver [débito automático](debito-automatico.md) |
| Vigência | Em operação desde 16/06/2025 | — | — | 4.790 desde 01/03/2021. Revogada em 01/07/2027 (Res. CMN 5.299) |

Em "—", o tema está fora do escopo desta comparação ou não tem dado neste material.

**Débito automático e Pix Automático não são alternativas livres.** Desde 13/10/2025, quando o recebedor é pessoa jurídica ou entidade não autorizada pelo BCB, a autorização segue **exclusivamente** o Pix Automático (4.790, art. 2º-A). A leitura do alcance dessa regra ainda não é unânime (lacuna L15, em [divergências e lacunas](divergencias-e-lacunas.md)).

## Fontes

- Regulamento do Pix (Resolução BCB 1/2020), arts. 11-Q a 11-T e 34.
- Regulamento do SPI (Resolução BCB 195/2022), art. 7º, § 2º, e art. 14, § 4º.
- IN BCB 513/2024, arts. 7º, 12 e 13.
- Catálogo do SPI 5.13.2, `pacs.008`, `pacs.002` (`AG12`) e `trck.002`.
- IN BCB 32/2020, art. 2º-A.
- Resolução CMN 4.790/2020, arts. 2º-A a 14, e Resolução BCB 51/2020, art. 2º-A, para o débito automático. Detalhes em [débito automático](debito-automatico.md).
