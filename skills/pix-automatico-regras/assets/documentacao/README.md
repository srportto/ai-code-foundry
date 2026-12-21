---
titulo: Documentação vigente do Pix Automático
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Documentação vigente do Pix Automático

Esta pasta documenta o Pix Automático por **fluxo** (o que acontece em cada etapa) e por **variante** (quem participa: direto, indireto ou Open Finance). Cada documento segue o mesmo modelo de 17 seções, e a seção 17 ensina como manter o texto em dia.

Para atualizar qualquer documento, comece por [como atualizar a documentação](00-referencias/como-atualizar.md).

## Matriz de fluxos e variantes

| Fluxo | Direto | Indireto | Open Finance | Referências comuns |
|---|---|---|---|---|
| 1. Autorização | [Jornada 1](01-autorizacao/direto-jornada-01.md), [Jornada 2](01-autorizacao/direto-jornada-02.md), [Jornada 3](01-autorizacao/direto-jornada-03.md), [Jornada 4](01-autorizacao/direto-jornada-04.md) | [Indireto](01-autorizacao/indireto.md) | [Open Finance](01-autorizacao/open-finance.md) | [README da autorização](01-autorizacao/README.md) |
| 2. Gestão da autorização | [Direto](02-gestao-autorizacao/direto.md) | [Indireto](02-gestao-autorizacao/indireto.md) | [Open Finance](02-gestao-autorizacao/open-finance.md) | [README da gestão](02-gestao-autorizacao/README.md) |
| 3. Agendamento | [Direto](03-agendamento/direto.md) | [Indireto](03-agendamento/indireto.md) | [Open Finance](03-agendamento/open-finance.md) | [README do agendamento](03-agendamento/README.md) |
| 4. Gestão do agendamento | [Direto](04-gestao-agendamento/direto.md) | [Indireto](04-gestao-agendamento/indireto.md) | [Open Finance](04-gestao-agendamento/open-finance.md) | [README da gestão do agendamento](04-gestao-agendamento/README.md) |
| 5. Efetivação | [Direto](05-efetivacao/direto.md) | [Indireto](05-efetivacao/indireto.md) | [Open Finance](05-efetivacao/open-finance.md) | [README da efetivação](05-efetivacao/README.md) |
| 5. Devolução e MED | [Devolução e MED](05-efetivacao/devolucao-e-med.md) | Igual ao direto | Igual ao direto | Ver a seção 10 do documento |

A **variante** muda quem envia as mensagens e por qual canal. O **fluxo** muda o que acontece em cada etapa. Os PSPs diretos têm Conta PI própria. Os indiretos usam o liquidante. No Open Finance, quem inicia é o PSI, pela API.

## Como ler

1. Comece pelo README do fluxo que interessa.
2. Escolha a variante no quadro acima.
3. Em cada documento, a seção 2 mostra primeiro a **visão macro** do fluxo, e depois o caminho das mensagens e os cenários de participantes.

## Desenhos

Os desenhos são blocos [Mermaid](https://mermaid.js.org/) dentro de cada documento, na seção 2:

- **Visão macro** e **cenários de participantes**: `flowchart`. Cada cenário é um bloco, inclusive os impossíveis.
- **Caminho das mensagens**: `sequenceDiagram`, com uma coluna por participante e uma nota por faixa.

Os desenhos foram convertidos dos arquivos `.drawio` e `.svg` que existiam antes, e esses arquivos foram removidos. As legendas do desenho original (passos, observações e fontes) aparecem em uma lista logo abaixo de cada bloco, na tela. O `%%` no início do bloco guarda só a descrição do desenho, para leitura do código.

## Referências comuns

As tabelas que valem para todos os fluxos estão em 00-referencias (`docs/01-pix-auto-documentacao-vigente/00-referencias`). Cada uma lista, no topo, os documentos que a usam.

| Referência | O que tem |
|---|---|
| [Variantes](00-referencias/variantes.md) | Direto, indireto e Open Finance |
| [Prazos](00-referencias/prazos.md) | Janelas, tempos de resposta e cancelamento |
| [Limites](00-referencias/limites.md) | Valores máximos e limites diários |
| [Mensagens e campos](00-referencias/mensagens-e-campos.md) | Mensagens do SPI e campos obrigatórios |
| [Códigos de erro](00-referencias/codigos-de-erro.md) | Códigos de recusa por mensagem e por API |
| [Identificadores](00-referencias/identificadores.md) | `idRecorrencia`, `txid`, `idFimAFim` e outros |
| [Tipos de conta](00-referencias/tipos-de-conta.md) | Contas aceitas por lado |
| [Comunicações ao cliente](00-referencias/comunicacoes-ao-cliente.md) | Quem avisa, quando e o que é obrigatório |
| [Divergências e lacunas](00-referencias/divergencias-e-lacunas.md) | O que as fontes dizem diferente, e o que não foi encontrado |
| [Como atualizar](00-referencias/como-atualizar.md) | Passo a passo para manter tudo em dia |

## Fontes principais

- Regulamento do Pix (Resolução BCB 1/2020) e Resolução BCB 195/2022 (Regulamento do SPI).
- IN BCB 513/2024, sobre o Pix Automático.
- Manual de Fluxos do Pix 2.1.
- Manual de Padrões para Iniciação do Pix 2.11.0.
- Manual de Tempos do Pix 7.0.
- Catálogo do SPI 5.13.2 (mensagens `pain`, `pacs`, `camt` e `trck`).
- Requisitos Mínimos para a Experiência do Usuário 7.3.
- API Pagamentos Automáticos 2.2.1, do Open Finance Brasil, e o Guia do Pix Automático no Open Finance.

Os documentos citam a seção de cada fonte. Quando a fonte for revista, a seção 17 de cada documento diz o que rever.

## Limitações

- Esta documentação não substitui as normas do Banco Central. Em caso de dúvida, vale o texto publicado.
- Algumas regras estão marcadas como **dúvida** ou **a confirmar** na seção 15 de cada documento, e o texto não as trata como fato.
- O limitador de transações não faz parte da documentação, por decisão do projeto.
- Os canais internos de cada PSP ficam **a definir pelo PSP**.
