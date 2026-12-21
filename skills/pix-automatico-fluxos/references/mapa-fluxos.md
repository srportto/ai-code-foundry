# Mapa de fluxos: pergunta → documento e seções

Quando ler: antes de escolher o documento que responde a uma pergunta sobre um fluxo.

Os caminhos são relativos a esta pasta e apontam para `../../pix-automatico-regras/assets/documentacao/`.

## Sumário

- Como usar o mapa
- Perguntas por fluxo
- Perguntas transversais
- Seções de cada documento

## Como usar o mapa

1. Identifique o fluxo (1 a 5) e a variante (direto, indireto, Open Finance). Se a pergunta não disser a variante,
   pergunte, ou explique as três em uma frase cada.
2. Abra o documento da célula. A seção 2 tem o desenho, a 3 tem a sequência, a 6 tem as mensagens e a 13 tem a
   situação final.
3. Se a pergunta cruzar dois fluxos (ex.: autorização e primeira cobrança), leia o fim do primeiro e o início do segundo.

## Perguntas por fluxo

### 1. Autorização

| Pergunta | Documento |
|---|---|
| Como o cliente autoriza, no direto? | [Jornada 1](../../pix-automatico-regras/assets/documentacao/01-autorizacao/direto-jornada-01.md), [Jornada 2](../../pix-automatico-regras/assets/documentacao/01-autorizacao/direto-jornada-02.md), [Jornada 3](../../pix-automatico-regras/assets/documentacao/01-autorizacao/direto-jornada-03.md), [Jornada 4](../../pix-automatico-regras/assets/documentacao/01-autorizacao/direto-jornada-04.md) |
| Como funciona no indireto? | [Indireto](../../pix-automatico-regras/assets/documentacao/01-autorizacao/indireto.md) |
| Como funciona no Open Finance? | [Open Finance](../../pix-automatico-regras/assets/documentacao/01-autorizacao/open-finance.md) |
| Qual é o pedido e a resposta da autorização (pain.009 e pain.012)? | [Mensagens e campos](../../pix-automatico-regras/assets/documentacao/00-referencias/mensagens-e-campos.md) |

### 2. Gestão da autorização

| Pergunta | Documento |
|---|---|
| Como o cliente altera ou cancela a autorização, no direto? | [Direto](../../pix-automatico-regras/assets/documentacao/02-gestao-autorizacao/direto.md) |
| No indireto? | [Indireto](../../pix-automatico-regras/assets/documentacao/02-gestao-autorizacao/indireto.md) |
| No Open Finance? | [Open Finance](../../pix-automatico-regras/assets/documentacao/02-gestao-autorizacao/open-finance.md) |

### 3. Agendamento

| Pergunta | Documento |
|---|---|
| Como a empresa agenda cada cobrança, no direto? | [Direto](../../pix-automatico-regras/assets/documentacao/03-agendamento/direto.md) |
| No indireto? | [Indireto](../../pix-automatico-regras/assets/documentacao/03-agendamento/indireto.md) |
| No Open Finance? | [Open Finance](../../pix-automatico-regras/assets/documentacao/03-agendamento/open-finance.md) |

### 4. Gestão do agendamento

| Pergunta | Documento |
|---|---|
| Como se cancela ou altera uma cobrança agendada, no direto? | [Direto](../../pix-automatico-regras/assets/documentacao/04-gestao-agendamento/direto.md) |
| No indireto? | [Indireto](../../pix-automatico-regras/assets/documentacao/04-gestao-agendamento/indireto.md) |
| No Open Finance? | [Open Finance](../../pix-automatico-regras/assets/documentacao/04-gestao-agendamento/open-finance.md) |

### 5. Efetivação e devolução

| Pergunta | Documento |
|---|---|
| Como o dinheiro é efetivado, no direto? | [Direto](../../pix-automatico-regras/assets/documentacao/05-efetivacao/direto.md) |
| No indireto? | [Indireto](../../pix-automatico-regras/assets/documentacao/05-efetivacao/indireto.md) |
| No Open Finance? | [Open Finance](../../pix-automatico-regras/assets/documentacao/05-efetivacao/open-finance.md) |
| Como funciona a devolução e o MED? | [Devolução e MED](../../pix-automatico-regras/assets/documentacao/05-efetivacao/devolucao-e-med.md) |

## Perguntas transversais

| Pergunta | Documento |
|---|---|
| O que cada entidade faz (cliente, empresa, PSP, ICOM, SPI, DICT)? | [Entidades e fluxos](../../pix-automatico-regras/assets/documentacao/01-entidades-e-fluxos.md) |
| Qual conta serve, e em qual mensagem ela aparece? | [Tipos de conta](../../pix-automatico-regras/assets/documentacao/00-referencias/tipos-de-conta.md) |
| Quanto tempo leva cada etapa? | [Prazos](../../pix-automatico-regras/assets/documentacao/00-referencias/prazos.md) |
| Qual o limite de valor e de quantidade? | [Limites](../../pix-automatico-regras/assets/documentacao/00-referencias/limites.md) |
| O que significa um código de erro? | [Códigos de erro](../../pix-automatico-regras/assets/documentacao/00-referencias/codigos-de-erro.md) |
| O que é a `pacs.004`, quais campos e códigos (`BE08`, `FR01`)? | [Mensagens e campos](../../pix-automatico-regras/assets/documentacao/00-referencias/mensagens-e-campos.md#pacs004-devolução-de-pagamento-liquidado) |
| Como se formam `txid` e `EndToEndId`? | [Identificadores](../../pix-automatico-regras/assets/documentacao/00-referencias/identificadores.md) |
| Quais são as divergências e lacunas abertas? | [Divergências e lacunas](../../pix-automatico-regras/assets/documentacao/00-referencias/divergencias-e-lacunas.md) |
| O que o cliente e a empresa são avisados? | [Comunicações ao cliente](../../pix-automatico-regras/assets/documentacao/00-referencias/comunicacoes-ao-cliente.md) |

## Seções de cada documento de fluxo

| Seção | Conteúdo | Use para |
|---|---|---|
| 1 | Fluxo e variante | Situar o caso |
| 2 | Desenho (`flowchart`) | Mostrar os cenários e as decisões |
| 3 | Diagrama de sequência | Mostrar a ordem das mensagens entre atores |
| 6 | Comunicações com o SPI ou fluxo interno | Dizer qual mensagem ou API |
| 13 | Situação final | Dizer o estado terminal |
| 15 | Interpretações e dúvidas em aberto | Dizer o que ainda não está fechado |

As seções 4, 5, 7 a 12 e 14 respondem a outras perguntas: prazo, comunicação, regra, campo, conta, limite, erro e canal.
Elas são usadas pela skill `pix-automatico-regras` ou por um resumo mais detalhado.
