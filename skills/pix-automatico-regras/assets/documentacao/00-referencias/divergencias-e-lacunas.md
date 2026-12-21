---
titulo: Divergências e lacunas
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Divergências e lacunas

**Usado em:** [01-autorizacao/open-finance.md](../01-autorizacao/open-finance.md), [02-gestao-autorizacao/open-finance.md](../02-gestao-autorizacao/open-finance.md), [03-agendamento/direto.md](../03-agendamento/direto.md), [03-agendamento/indireto.md](../03-agendamento/indireto.md), [03-agendamento/open-finance.md](../03-agendamento/open-finance.md), [04-gestao-agendamento/open-finance.md](../04-gestao-agendamento/open-finance.md), [05-efetivacao/direto.md](../05-efetivacao/direto.md) e [05-efetivacao/open-finance.md](../05-efetivacao/open-finance.md). Para rever este arquivo, veja [como atualizar](como-atualizar.md).

## Ordem de confiança das fontes

1. Regulamentos e instruções normativas, na redação vigente.
2. Manuais vigentes do BCB.
3. Catálogo do SPI 5.13.2, para campos e códigos.
4. Normas, guias e API do Open Finance, para essa variante.
5. Guia de implementação e FAQ do BCB, de 2025.
6. Notas do NotebookLM, só como pista.

Quando duas fontes discordam, vale a de cima.

## Divergências

| # | Tema | O que cada fonte diz | Adotado |
|---|---|---|---|
| D1 | De quando contar os 7 dias da `NTAG` | IN 513, art. 7º, § 6º: da **data de liquidação prevista** na instrução original. Catálogo, `DTNT`: do **vencimento** | IN 513. Só muda o resultado quando o vencimento foi empurrado para o próximo dia útil |
| D2 | Cliente cancelar uma `NTAG` | IN 513, art. 8º, I: o PSP deve cancelar uma ordem agendada se o cliente pedir até 23h59 da véspera, sem exceção. Manual de Padrões, Anexo IV, 3.3.7: o cliente não pode cancelar uma `NTAG`. A API do Open Finance 2.2.1 diz o mesmo para as novas tentativas | Em aberto. Pela ordem das fontes valeria a IN, mas o manual é mais específico. **Confirmar com o BCB** |
| D3 | CNPJ da empresa na `pain.013` | Catálogo, regra do campo: só CNPJ, com 14 caracteres. Os XMLs de exemplo trazem 11 dígitos | A regra do campo |
| D4 | Horário do E2E na `pain.013` | Catálogo, regra do campo: data agendada e 15:00 UTC. Os XMLs de exemplo trazem 15:59 | A regra do campo |
| D5 | Código para empresa divergente | Guia de 2025: `AB10`. Catálogo 5.13.2: `CRNC` | `CRNC` |
| D6 | Requisito da empresa | Notas do NotebookLM: CNPJ ativo. Regulamento do Pix, art. 11-T, § 1º: ativo há **6 meses** e sem indícios de fraude | Regulamento |
| D7 | Novas tentativas na periodicidade semanal | Pix: 7 dias, sem alcançar o próximo ciclo. Open Finance: 5 dias, na página oficial de tentativas da API 2.2.1 | Cada regra na sua variante |
| D8 | Código `DTED` e `FCD2` por atraso | Catálogo e Manual de Padrões: recusam a cobrança inteira. IN 513, art. 6º, § 2º: permite nova instrução | Compatíveis: cria-se outra **cobrança**, com novo `txid` |
| D9 | Data que não existe no mês | Pix: o contrato define a data, e o ciclo começa no dia **anterior** existente. Open Finance, API 2.2.1: o PSI usa o dia **seguinte** | Cada regra na sua variante |
| D10 | E2E da nova tentativa em outro dia, no Open Finance | Página de tentativas: a regra pede novo E2E, mas o exemplo de falta de saldo diz que o mesmo pode ser usado. API 2.2.1: `endToEndId` é obrigatório no `/retry`, e leva a data | Sempre novo |
| D11 | Guia do Open Finance x API 2.2.1 | Guia, escrito para a 2.1: `MANU` e nova tentativa por `POST /pix/recurring-payments`. API 2.2.1: `AUTO` e `POST .../retry` | API 2.2.1 |
| D12 | `CONSENTIMENTO_REVOGADO` | Páginas de situações e de tentativas: motivo de recusa após a revogação. Especificação 2.2.1: o código não está na lista | O PSI aceita os dois e trata como `CONSENTIMENTO_INVALIDO` |
| D13 | Falha operacional do PSP pagador no Pix Automático: `pacs.004` com `BE08`, ou `pacs.008` com `REFU` | Catálogo 5.13.2, planilha `PACS004`: `BE08` vale para a falha operacional do PSP pagador, devolvida por `pacs.004`. Manual do DICT 8.5, seção 17.1: falha operacional, devolvida por `pacs.004`. Seção 17.3: erro em ordem de Pix Automático, motivo `pix_automatico`, reembolso por `pacs.008` com `REFU`. A 17.1 não exclui o Pix Automático de forma expressa | Em aberto. A documentação mostra os dois caminhos e não escolhe. Confirmar com o BCB qual deles vale para erro do PSP pagador em ordem de Pix Automático |

Outras divergências, sobre material de 2025, estão em 06-divergencias.md (`docs/02-pix-automatico-notebookLM/06-divergencias.md`).

## Lacunas

| # | Tema | Situação | Como tratamos |
|---|---|---|---|
| L1 | Conversa entre indireto e liquidante | Definida em contrato (Regulamento do SPI, art. 7º, § 2º) | Mostramos o que precisa ser trocado, sem inventar formato |
| L2 | Telas internas e atendimento | Não achamos regra do BCB para elas | "A definir pelo PSP" |
| L3 | Retenção por fraude nas janelas do Pix Automático | **Resolvida em 20/12/2026.** O Manual de Tempos 7.0, seção 2, traz os prazos de 30 e 60 minutos, o aviso ao cliente e a opção de cancelamento. Aplicar ao Pix Automático é interpretação nossa, e o efeito sobre o fim da janela segue em aberto | Ver [efetivação, seção 15](../05-efetivacao/direto.md#15-interpretações-e-dúvidas-em-aberto) |
| L4 | Versão da API do Open Finance em produção | **Resolvida em 20/12/2026.** No [Diretório de Participantes](https://data.directory.openbankingbrasil.org.br/participants), 72 instituições têm a API: 70 na 2.2.1 e 3 na 2.2.0 (uma tem as duas). A 2.2.1 foi publicada em 08/09/2026 e adiada em 15/09. A publicação foi retomada em 07/10 | Usar a 2.2.1. Conferir de novo a cada revisão |
| L5 | `pain.014` que não chega em 2 horas | O Manual de Tempos não traz prazo de espera nem o que fazer | Ver [agendamento, seção 15](../03-agendamento/direto.md#15-interpretações-e-dúvidas-em-aberto) |
| L6 | Número máximo de `RIFL` | Não há. O limite é o horário, 21h | Definir um controle interno |
| L7 | Código para `RIFL` depois das 21h ou `NTAG` depois das 23h59 da véspera | O Catálogo não traz um código próprio | Ver [agendamento, seção 15](../03-agendamento/direto.md#15-interpretações-e-dúvidas-em-aberto) |
| L8 | `NTAG` recusada conta entre as 3? | As fontes não dizem | Ver [agendamento, seção 15](../03-agendamento/direto.md#15-interpretações-e-dúvidas-em-aberto) |
| L9 | Agendamento entre indiretos com o mesmo liquidante | O Manual de Fluxos, seção 3.4, só trata do pagamento | Ver [indireto, seção 15](../03-agendamento/indireto.md#15-interpretações-e-dúvidas-em-aberto) |
| L10 | Falhas entre o indireto e o liquidante | As normas não tratam | Recomendação nossa em [indireto, seção 12](../03-agendamento/indireto.md#12-erros-e-novas-tentativas) |
| L11 | Códigos da API para segunda cobrança no ciclo e para nova tentativa não permitida | A API 2.2.1 não indica | O PSI barra antes. Ver [Open Finance, seção 15](../03-agendamento/open-finance.md#15-interpretações-e-dúvidas-em-aberto) |
| L12 | Prazo para o PSP do recebedor concluir uma solicitação `pix_automatico` no DICT | Só há o indicador de 48 horas, no percentil 95 (Manual de Tempos 7.0, 4.2.1.9) | Ver [devolução e MED, seção 15](../05-efetivacao/devolucao-e-med.md#15-interpretações-e-dúvidas-em-aberto) |
| L13 | A `pacs.008` com `REFU` e os limites de valor | A IN 512 exclui as devoluções do capítulo XI. A `REFU` é um reembolso entre PSPs | Fora dos limites do cliente. Confirmar com o BCB |
| L14 | MED com o mesmo PSP para o cliente e para a empresa | As fontes não tratam | O PSP devolve e se ressarce nos próprios livros |
| L15 | Alcance de "pessoa jurídica ou entidade não autorizada a funcionar pelo BCB" no art. 2º-A da 4.790 e da Res. BCB 51. Uma leitura põe toda PJ no Pix Automático, inclusive instituições autorizadas. A outra deixa instituições autorizadas fora | O texto não resolve a ambiguidade | Não afirmar um lado. Ver [débito automático](debito-automatico.md), regra de convivência. Validação: INDETERMINADO |
| L16 | Prazo de 01/01/2027 para tributos, convênios e planos de saúde em **contas de depósito** depois de 01/07/2027, quando a 4.790 é revogada e a exceção passa à Res. BCB 51 (565), cujo prazo é 01/01/2028 | Res. CMN 5.278 e Res. CMN 5.299 não tratam do tema. Res. BCB 631 mexe só nas pré-pagas | Registrar como lacuna. Confirmar com o BCB antes de 01/01/2027 |
| L17 | Permanência do art. 2º-A (exclusividade do Pix Automático) na Res. BCB 51 a partir de 01/07/2027. O texto da Res. BCB 565 não o reproduz | Redação consolidada da 565 não lida na íntegra | Registrar como lacuna. Confirmar com o BCB |
| L18 | Correspondência entre as **jornadas 3 e 4** deste material e as alíneas c e d do art. 11-Q, § 1º, VII, do Regulamento do Pix. A Res. BCB 587 (art. 11-S, § 3º) diz que essas alíneas não se aplicam à conta-salário | O texto da 587 não diz a correspondência, e o Regulamento consolidado não foi lido aqui | Registrar como lacuna. Confirmar no Regulamento do Pix antes de publicar a regra da conta-salário |
