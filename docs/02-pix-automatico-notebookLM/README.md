# Pix Automático: base de conhecimento

> **Pista de baixa confiança, não norma.** Este material foi gerado a partir de um notebook e pode conter erros ou
> imprecisões. Não é fonte normativa: nenhuma regra `PXA-*` pode depender só dele. Para a ordem de confiança das
> fontes, veja [divergências e lacunas](../01-pix-auto-documentacao-vigente/00-referencias/divergencias-e-lacunas.md).

Conteúdo extraído do notebook [Pix-automatico_tudo](https://notebook.google.com/notebook/f9398e63-e78d-4af6-81d8-d652a3d317ec) em 20/12/2026.

| Arquivo | Conteúdo |
|---|---|
| [01-regras-de-negocio.md](01-regras-de-negocio.md) | Prazos, janelas, retentativas, cancelamentos, limites, notificações e devoluções |
| [02-jornadas-de-autorizacao.md](02-jornadas-de-autorizacao.md) | As 4 jornadas, com diagramas de sequência |
| [03-mensageria-e-codigos.md](03-mensageria-e-codigos.md) | Mensagens ISO 20022, finalidades, status e códigos de erro |
| [04-api-pix.md](04-api-pix.md) | Entidades, estados, endpoints e formatos de identificador |
| [05-open-finance-e-provedores.md](05-open-finance-e-provedores.md) | Particularidades do Open Finance, da Celcoin e do Banco Inter |
| [06-divergencias.md](06-divergencias.md) | **Pontos em que as fontes se contradizem.** Leia antes de implementar |
| [conversas.md](conversas.md) | Perguntas e respostas do chat do notebook |
| [estudio.md](estudio.md) | Relatório técnico, mapa mental e inventário do Estúdio |
| [fontes.md](fontes.md) | As 43 fontes, com descrição, e as 7 removidas |

## Como este material foi produzido

- Os códigos de mensagens foram conferidos em 20/12/2026 no Catálogo do SPI 5.13.2, que não faz parte do notebook.
- As regras dos arquivos 01 a 04 vêm da leitura direta dos documentos do Banco Central (BCB) presentes no notebook, não das respostas do chat.
- O texto está sintetizado. As fontes não foram copiadas na íntegra: consulte os originais em [fontes.md](fontes.md).
- Cada regra cita a fonte pelas siglas abaixo.

| Sigla | Documento | Versão usada |
|---|---|---|
| Guia | Guia de implementação do Pix Automático (BCB) | 1.2, de 29/05/2025 |
| FAQ | FAQ Pix Automático para participantes (BCB) | sem versão indicada |
| MPI | Manual de Padrões para Iniciação do Pix (BCB) | não verificada |
| MF | Manual de Fluxos do Processo de Efetivação do Pix (BCB) | 2.1, de 05/06/2025 |
| CAT | Catálogo de Mensagens do SPI (BCB), em `docs/01-todos-books-spi` | 5.13.2, de 02/10/2026 (fora do notebook) |
| OFB | Tentativas Intradia e Extradia, API Pagamentos Automáticos (Open Finance Brasil) | 2.2.0 |

> Fora o CAT, as versões acima são as que estão no notebook e podem não ser as vigentes. Confirme no site do BCB antes de usar como requisito.

## Glossário

| Termo | Significado |
|---|---|
| PSP pagador / recebedor | Instituição da conta de quem paga / de quem recebe |
| Recorrência (Rec) | Parâmetros da série de cobranças: periodicidade, início, recebedor |
| Autorização | Aceite do pagador junto ao seu PSP. Inclui parâmetros privados, como o valor máximo |
| SolicRec | Solicitação de confirmação de recorrência, usada só na jornada 1 |
| CobR | Cobrança recorrente de um ciclo |
| Ciclo | Período de uma cobrança, calculado pela data inicial e pela periodicidade |
| Instrução de pagamento | Mensagem `pain.013`, que pede o agendamento |
| Intradia / extradia | Nova tentativa no mesmo dia / em dias posteriores ao vencimento |
| PSI ou ITP | Iniciador de pagamento, no Open Finance |
| ICOM | Infraestrutura que transporta as mensagens entre os PSPs |
| E2EId | Identificador fim a fim (`idFimAFim`) |
