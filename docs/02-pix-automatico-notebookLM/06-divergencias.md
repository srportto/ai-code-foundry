# Divergências entre as fontes

Contradições encontradas ao comparar o chat, os relatórios e os documentos do notebook. A coluna "Adotado" indica o que foi usado nesta base.

## Afetam a implementação

| # | Tema | O que as fontes dizem | Adotado |
|---|---|---|---|
| 1 | Prazo para o **pagador** cancelar um agendamento | Chat (05/08): 22h para pagador e recebedor. Guia 4.1 e FAQ 5.12: 23h59 para o pagador, 22h para o recebedor | Guia e FAQ |
| 2 | Motivos da `pain.011` | CAT: `NRES` é falta de resposta à `pain.009`, `PCFD` é confirmação por outra jornada, `SLCR` é pedido do recebedor e `SLDB` é pedido do pagador. O FAQ 3.15 concorda quanto ao `PCFD`. A documentação do Banco Inter dá outro sentido aos quatro: `NRES` é pedido do pagador, `PCFD` é falta de resposta, `SLCR` é confirmação por outra jornada e `SLDB` é pedido do recebedor | CAT. Em integração com o Inter, confirmar com o banco |
| 3 | Prazo de retentativa em periodicidade semanal | Open Finance: 5 dias. Guia 5.1: 7 dias, sem alcançar o ciclo seguinte. O documento "Arquitetura, Fluxos e Mensageria" aplica os 5 dias de forma geral | Guia no Pix; 5 dias só no Open Finance |
| 4 | Mensagem que leva o motivo `FAIL` | "Arquitetura, Fluxos e Mensageria": `camt.029`. Guia 5.2, FAQ 4.12 e CAT: `camt.055` | Guia, FAQ e CAT |
| 5 | Formato do agente no `idRec` | Guia 3.1: 8 dígitos numéricos. MPI 2.1.1: 8 caracteres alfanuméricos | MPI, por ser o mais abrangente em uma validação |
| 6 | Status de pagamento para o recebedor | Chat (26/10): `PAYMENT_SETTLED` e `PAYMENT_FAILURE` seriam da API Pix. Na verdade são do webhook da Celcoin. Na API Pix, a CobR fica `CONCLUIDA` ou `EXPIRADA` | MPI |
| 7 | Alteração da location após a confirmação | FAQ 2.5: não é possível. FAQ 2.4, Guia 3.8.1 e MPI 4.1.1: é possível | Guia e MPI |

## Erros conceituais em material secundário

| # | Tema | Problema |
|---|---|---|
| 8 | Jornadas 3 e 4 no relatório "Fluxos e Regras do Pix Automático (Atualização 2025)" | Descreve a jornada 3 como oferta após o pagamento, que é a jornada 4, e a 4 como leitura de QR Code só com a recorrência, que é a 2 |
| 9 | "Pausar" a autorização | Citado no mesmo relatório e em matérias. O FAQ 6.12 diz que não há suspensão temporária |
| 10 | Pagador só pessoa física | Dito pela Agência Brasil. O Guia 12 prevê pagador PJ, com possibilidade de dispensa de oferta |
| 11 | "Cinco jornadas" de adesão | Material comercial da Woovi. O BCB define quatro |

## Fontes desatualizadas

| # | Tema | Observação |
|---|---|---|
| 12 | Lançamento em outubro de 2024 | Fórum Pix de 12/2023 e Cantarino Brasileiro. O início ocorreu em 16/06/2025 |
| 13 | Duas versões do Guia | Resolvido em 20/12/2026: a versão 1.0 foi removida do notebook e ficou só a 1.2 |
| 14 | Data da IN BCB 511 | O FAQ e o LegisWeb indicam 30/08/2024. O título da Editora Roncarati indica 30/09/2024 |
| 15 | Códigos da `pain.014` no Guia e no MPI | O Guia usa `AB10` para divergência de recebedor, hoje `CRNC`. O MPI lista `FBRD`, hoje `FCD1` e `FCD2`, além de `DS27` e `RC09`, já excluídos. Ver [03-mensageria-e-codigos.md](03-mensageria-e-codigos.md) |

## Lacunas

O notebook não contém estes documentos, citados pelo Guia como referência obrigatória:

- Catálogo de Mensagens do SPI (o notebook tem só as notas de versão). Está no projeto, em `docs/01-todos-books-spi`;
- Manual de Tempos do Pix;
- Requisitos Mínimos para a Experiência do Usuário;
- Manual Operacional do DICT;
- Instruções Normativas BCB 508, 512, 513 e 766.
