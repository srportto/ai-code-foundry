"""Gera as ADRs Pix Automático 0001 a 0011, o índice (README) e o checklist em docs/ADRsPixauto.

Cada regra é uma tupla com os 11 campos da anatomia PXA, nesta ordem:
(ID, Regra, Nível, Severidade, Ajustável, Variante, Vigência, Fonte, Como detectar, Não é violação, Explicação)

Uso: python scripts/gerar_adrs_pixauto.py. Para regenerar também a cópia embutida e validar, use remontar_pixauto.py.
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DEST = RAIZ / "docs" / "ADRsPixauto"
DATA = "2026-12-20"
INICIO = "desde 2025-06-16"
DOC = "../01-pix-auto-documentacao-vigente"

# ---------- regras por ADR ----------
R = {}

R["0002"] = [
 ("PXA-VAR-01", "Dois PSPs diretos não compartilham liquidante: cada um liquida na própria Conta PI.", "NÃO DEVE", "Crítico", "não", "direto", INICIO,
  "Regulamento do SPI (Res. BCB 195/2022), arts. 2º, 14 e 20, parágrafo único",
  "Mesmo liquidante em PSPs diretos diferentes, no pagador e no recebedor", "Mesmo PSP direto para pagador e recebedor (cenário 3)",
  f"{DOC}/03-agendamento/direto.md#cenário-2-psps-diferentes-mesmo-liquidante"),
 ("PXA-VAR-02", "PSP indireto liquida por meio de um liquidante direto, na Conta PI deste, conforme o contrato entre os dois.", "DEVE", "Crítico", "não", "indireto", INICIO,
  "Regulamento do SPI (Res. BCB 195/2022), art. 7º, § 2º",
  "Ordem de pagamento de PSP indireto enviada direto ao SPI, sem liquidante", "Liquidante e indireto do mesmo grupo econômico, se o contrato assim disser",
  f"{DOC}/00-referencias/variantes.md"),
 ("PXA-VAR-03", "No Open Finance, o PSI dá a ordem pela API e NÃO DEVE receber, guardar ou liquidar o dinheiro do cliente.", "NÃO DEVE", "Crítico", "não", "open-finance", INICIO,
  "Guia do Pix Automático no Open Finance (API Pagamentos Automáticos 2.2.1), seção 2.2",
  "PSI com Conta PI ou com conta de passagem para o dinheiro do cliente", "PSI que só inicia o consentimento e os pagamentos",
  f"{DOC}/00-referencias/variantes.md"),
]

R["0003"] = [
 ("PXA-AUT-01", "PSP do pagador DEVE recusar a autorização com AC01 quando a conta informada não existe.", "DEVE", "Crítico", "não", "direto", INICIO,
  "Catálogo do SPI 5.13.2, pain.012, código AC01",
  "Autorização recebida sem recusa para conta inexistente", "Conta que existe, mas está encerrada (AC04) ou bloqueada (AC06)",
  f"{DOC}/01-autorizacao/direto-jornada-01.md#7-validações"),
 ("PXA-AUT-02", "PSP do pagador DEVE conferir o CPF ou CNPJ do pagador e o idRecorrencia, e recusar com AP02 ou AP04 se não conferirem.", "DEVE", "Crítico", "não", "direto", INICIO,
  "Catálogo do SPI 5.13.2, pain.012, códigos AP02 e AP04",
  "Autorização aceita com documento ou identificador divergentes", "Documento com máscara diferente, mas o mesmo número",
  f"{DOC}/01-autorizacao/direto-jornada-01.md#7-validações"),
 ("PXA-AUT-03", "PSP do pagador DEVERIA confirmar o recebimento da pain.009 em 1 minuto. Passado esse prazo, o PSP do recebedor cancela o pedido com NRES.", "DEVERIA", "Importante", "não", "direto", INICIO,
  "Manual de Tempos 7.0, 3.1",
  "Confirmação de recebimento depois de 1 minuto sem motivo registrado", "Pedido cancelado pela empresa antes da confirmação",
  f"{DOC}/01-autorizacao/direto-jornada-01.md#4-regras-de-tempo"),
 ("PXA-AUT-04", "PSP do recebedor DEVERIA responder à autorização em 1 hora. Se não responder, o cliente é avisado de que não deu certo.", "DEVERIA", "Importante", "não", "direto", INICIO,
  "Manual de Tempos 7.0, 3.2",
  "Resposta da autorização depois de 1 hora sem aviso ao cliente", "Pedido expirado pelo prazo de 30 dias da empresa",
  f"{DOC}/01-autorizacao/direto-jornada-01.md#4-regras-de-tempo"),
 ("PXA-AUT-05", "PSP do pagador NÃO DEVE usar, para a cobrança, conta diferente da informada na autorização, pois a pain.013 não traz o número da conta do pagador.", "NÃO DEVE", "Crítico", "não", "todas", INICIO,
  "Catálogo do SPI 5.13.2, pain.013 (campos do pagador)",
  "Cobrança debitada de conta que não é a da autorização", "Troca de conta feita pelo próprio cliente, com nova autorização",
  f"{DOC}/00-referencias/tipos-de-conta.md#onde-a-conta-aparece-em-cada-mensagem"),
]

R["0004"] = [
 ("PXA-GAU-01", "Cancelamento da autorização pelo cliente DEVE derrubar os agendamentos a partir do dia seguinte. O agendamento do próprio dia segue.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 9º, § 1º",
  "Agendamento de data futura mantido depois do cancelamento pelo cliente", "Agendamento do próprio dia do cancelamento, que segue",
  f"{DOC}/02-gestao-autorizacao/direto.md#4-regras-de-tempo"),
 ("PXA-GAU-02", "Cancelamento da recorrência pela empresa, feito até as 22h, DEVE derrubar os agendamentos a partir do dia seguinte.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 9º, § 2º",
  "Agendamento a partir do dia seguinte mantido após cancelamento até 22h", "Cancelamento feito depois das 22h (ver PXA-GAU-03)",
  f"{DOC}/02-gestao-autorizacao/direto.md#4-regras-de-tempo"),
 ("PXA-GAU-03", "Cancelamento da recorrência pela empresa entre 22h e 23h59 DEVE manter também o agendamento do dia seguinte.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 9º, § 3º",
  "Agendamento do dia seguinte cancelado nessa janela", "Cancelamento até 22h (ver PXA-GAU-02)",
  f"{DOC}/02-gestao-autorizacao/direto.md#4-regras-de-tempo"),
 ("PXA-GAU-04", "PSP que recebe o cancelamento DEVE checar quem pediu e a qual PSP a autorização pertence, e recusar com AP10 ou AP11 se não conferir.", "DEVE", "Crítico", "não", "todas", INICIO,
  "Catálogo do SPI 5.13.2, códigos AP10 e AP11",
  "Cancelamento aceito de quem não é parte da autorização", "Cancelamento pedido pelo próprio titular",
  f"{DOC}/02-gestao-autorizacao/direto.md#7-validações"),
]

R["0005"] = [
 ("PXA-AGD-01", "PSP do recebedor DEVE enviar a primeira cobrança (AGND) de 10 a 2 dias corridos antes da data prevista.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 5º, § 1º",
  "Envio fora da janela de 10 a 2 dias, com código FCD1 ou FCD2", "Envio com atraso por problema da empresa, dentro do art. 5º, § 2º (PXA-AGD-04)",
  f"{DOC}/03-agendamento/direto.md#4-regras-de-tempo"),
 ("PXA-AGD-02", "PSP do pagador DEVE agendar a cobrança em até 2 horas após receber a pain.013.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 6º",
  "Agendamento feito depois de 2 horas, sem motivo registrado", "Falta de resposta do PSP do pagador: a norma não diz o que fazer (lacuna L5)",
  f"{DOC}/03-agendamento/direto.md#15-interpretações-e-dúvidas-em-aberto"),
 ("PXA-AGD-03", "PSP do pagador NÃO DEVE agendar cobrança com valor diferente do fixo (AM09) ou acima do valor máximo do cliente (AM02).", "NÃO DEVE", "Crítico", "não", "todas", INICIO,
  "Catálogo do SPI 5.13.2, pain.014, códigos AM09 e AM02",
  "Agendamento aceito com valor diferente do fixo ou acima do máximo", "Valor máximo desligado (sem limite), conforme PXA-LIM-02",
  f"{DOC}/03-agendamento/direto.md#7-validações"),
 ("PXA-AGD-04", "PSP do recebedor DEVE reenviar a cobrança recusada até 2 dias antes da data prevista. Depois disso, a recusa é FCD2.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 6º, § 2º",
  "Reenvio depois de 2 dias antes da data prevista", "Reenvio dentro do prazo, mesmo que a primeira tentativa tenha sido FCD1",
  f"{DOC}/03-agendamento/direto.md#4-regras-de-tempo"),
 ("PXA-AGD-05", "Cobrança por NTAG DEVE ocorrer até 7 dias corridos após a data prevista original, em no máximo 3 datas, sem passar do próximo ciclo.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 7º, §§ 6º e 7º",
  "NTAG depois do 7º dia, ou em quarta data, ou dentro do ciclo seguinte", "NTAG dentro dos limites, mesmo que o vencimento tenha sido empurrado para o próximo dia útil",
  f"{DOC}/03-agendamento/direto.md#4-regras-de-tempo"),
 ("PXA-AGD-06", "Para contar os 7 dias de NTAG, o PSP DEVERIA usar a data de liquidação prevista da instrução original, e não o vencimento (divergência D1).", "DEVERIA", "Importante", "sim", "todas", INICIO,
  "IN BCB 513/2024, art. 7º, § 6º (adotada no lugar do campo DTNT do Catálogo, divergência D1)",
  "Contagem de NTAG a partir do vencimento, quando o vencimento foi adiado para o próximo dia útil", "Vencimento igual à data prevista (sem ajuste de dia útil), em que as duas leituras coincidem",
  f"{DOC}/00-referencias/divergencias-e-lacunas.md"),
 ("PXA-AGD-07", "PSP do recebedor DEVE enviar a RIFL até as 21h do dia previsto. Depois disso, o PSP do pagador não aceita mais.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 7º, § 14",
  "RIFL enviada depois das 21h do dia previsto", "RIFL sem limite de número: a norma não define quantidade (lacuna L6)",
  f"{DOC}/03-agendamento/direto.md#4-regras-de-tempo"),
 ("PXA-AGD-08", "PSP do pagador NÃO DEVERIA recusar o agendamento por falta de saldo ou de limite diário: essas verificações ocorrem na efetivação.", "NÃO DEVERIA", "Importante", "sim", "todas", INICIO,
  "Leitura nossa dos arts. 6º e 7º da IN BCB 513/2024 (registrada na seção 7 de agendamento/direto.md)",
  "Agendamento recusado com AM04 ou por limite diário", "Recusa de agendamento por valor ou data (outras regras)",
  f"{DOC}/03-agendamento/direto.md#7-validações"),
]

R["0006"] = [
 ("PXA-GAG-01", "Cliente pode cancelar um agendamento até 23h59 da véspera. Depois disso, o pagamento segue.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 8º, I",
  "Cancelamento aceito depois de 23h59 da véspera", "Cancelamento feito dentro do prazo, mesmo com o pagamento já pedido pelo PSP",
  f"{DOC}/04-gestao-agendamento/direto.md#4-regras-de-tempo"),
 ("PXA-GAG-02", "PSP do recebedor DEVE enviar o pedido de cancelamento da empresa ao PSP do pagador até as 22h da véspera. Depois disso, o PSP do pagador recusa com FBRD.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 8º, II; código FBRD do Catálogo do SPI 5.13.2",
  "Cancelamento da empresa aceito depois das 22h da véspera", "Pedido feito até 22h, mesmo que chegue depois (o prazo vale para a chegada ao PSP do pagador)",
  f"{DOC}/04-gestao-agendamento/direto.md#4-regras-de-tempo"),
 ("PXA-GAG-03", "NTAG cancelada pelo cliente: a norma é divergente. Pelo art. 8º, I, da IN 513, o cancelamento é obrigatório até 23h59; pelo Manual de Padrões 2.11.0, o cliente não pode cancelar NTAG. Valor em aberto: INDETERMINADO até confirmação do BCB.", "NÃO DEVE", "Crítico", "sim", "todas", INICIO,
  "Manual de Padrões 2.11.0, Anexo IV, 3.3.7, contra IN BCB 513/2024, art. 8º, I (divergência D2)",
  "Cancelamento de NTAG pelo cliente aceito, ou recusado sem o código correto", "Cancelamento de agendamento que não é NTAG (ver PXA-GAG-01)",
  f"{DOC}/00-referencias/divergencias-e-lacunas.md"),
 ("PXA-GAG-04", "PSP do pagador DEVERIA responder ao cancelamento (camt.055) em 12 horas. Passado esse prazo, vale como cancelado.", "DEVERIA", "Importante", "não", "todas", INICIO,
  "Manual de Tempos 7.0, 3.4",
  "Resposta a camt.055 depois de 12 horas", "Cancelamento já concluído antes da resposta",
  f"{DOC}/04-gestao-agendamento/direto.md#4-regras-de-tempo"),
]

R["0007"] = [
 ("PXA-EFT-01", "PSP do pagador NÃO DEVE efetivar a cobrança fora das janelas de 0h às 8h e de 18h às 21h.", "NÃO DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 7º, §§ 1º e 4º",
  "Liquidação ou débito registrado fora das duas janelas", "Análise de fraude que atrasa a ordem dentro da janela (ver PXA-EFT-05)",
  f"{DOC}/05-efetivacao/direto.md#4-regras-de-tempo"),
 ("PXA-EFT-02", "PSP do pagador DEVE verificar o saldo e o limite diário na efetivação. Falta de saldo gera AM04 ou AB10 na tentativa.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 512/2024, arts. 9º a 12; Catálogo do SPI 5.13.2, código AM04",
  "Pagamento sem checagem de saldo ou de limite diário", "Pagamento que cabe no limite do dia em que é feito, mesmo que o agendamento tenha sido em outro dia",
  f"{DOC}/05-efetivacao/direto.md#7-validações"),
 ("PXA-EFT-03", "PSP do pagador DEVE liquidar a ordem no canal secundário em até 45 minutos. Passado esse prazo, o SPI rejeita.", "DEVE", "Crítico", "não", "todas", INICIO,
  "Manual de Tempos 7.0, 1.2",
  "Liquidação depois de 45 minutos sem rejeição registrada", "Ordem rejeitada pelo SPI por prazo, que é o resultado esperado",
  f"{DOC}/05-efetivacao/direto.md#4-regras-de-tempo"),
 ("PXA-EFT-04", "PSP do pagador DEVERIA informar ao BCB, em até 30 dias após a liquidação, o pagamento liquidado fora do SPI (trck.002).", "DEVERIA", "Importante", "não", "todas", INICIO,
  "Manual de Tempos 7.0, 1.4",
  "Pagamento fora do SPI sem trck.002 depois de 30 dias", "Pagamento dentro do SPI, que não usa trck.002",
  f"{DOC}/05-efetivacao/direto.md#4-regras-de-tempo"),
 ("PXA-EFT-05", "Com suspeita de fraude, o PSP do pagador DEVERIA concluir a análise em 30 minutos (dias úteis, 8h às 20h) ou 60 minutos (demais horários), avisar o cliente e oferecer o cancelamento durante a análise.", "DEVERIA", "Importante", "sim", "todas", "desde 2026-12-20",
  "Manual de Tempos 7.0, seção 2, aplicado ao Pix Automático por interpretação (lacuna L3)",
  "Análise que passa do prazo sem aviso ao cliente", "Análise dentro do prazo, ainda que o efeito sobre o fim da janela siga em aberto",
  f"{DOC}/05-efetivacao/direto.md#15-interpretações-e-dúvidas-em-aberto"),
]

R["0008"] = [
 ("PXA-DEV-01", "Na devolução por cobrança indevida (MED), o PSP DEVE devolver ao cliente em 24 horas após o pedido, com recursos próprios.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 513/2024, art. 15",
  "Devolução feita depois de 24 horas do pedido, ou com recurso do cliente", "Devolução ainda em análise dentro do prazo",
  f"{DOC}/05-efetivacao/devolucao-e-med.md#4-regras-de-tempo"),
 ("PXA-DEV-02", "Iniciar devolução no MED DEVE acontecer até 90 dias da transação original. Depois disso, não há mais devolução.", "DEVE", "Crítico", "não", "todas", INICIO,
  "Regulamento do Pix (Res. BCB 1/2020), art. 41-A, II",
  "Pedido de devolução aceito depois de 90 dias", "Pedido dentro de 90 dias, mesmo que a análise dure mais",
  f"{DOC}/05-efetivacao/devolucao-e-med.md#4-regras-de-tempo"),
 ("PXA-DEV-03", "Contestação no MED NÃO DEVERIA ser aceita depois de 80 dias da transação.", "NÃO DEVERIA", "Importante", "não", "todas", INICIO,
  "Requisitos Mínimos para a Experiência do Usuário 7.3, capítulo MED",
  "Contestação aceita depois de 80 dias", "Contestação dentro de 80 dias, mesmo que a devolução venha depois",
  f"{DOC}/05-efetivacao/devolucao-e-med.md#4-regras-de-tempo"),
 ("PXA-DEV-04", "A partir de 01/02/2027, na cobrança híbrida paga por boleto, a devolução DEVE ser feita em 24 horas.", "DEVE", "Crítico", "não", "todas", "a partir de 2027-02-01",
  "Res. BCB 587/2026, art. 41-A, § 3º",
  "Devolução de cobrança híbrida paga por boleto feita depois de 24 horas", "Cobrança híbrida que não foi paga por boleto",
  f"{DOC}/05-efetivacao/devolucao-e-med.md#mudanças-já-anunciadas"),
 ("PXA-DEV-05", "Quando cliente e empresa estão no mesmo PSP, o PSP DEVERIA devolver e se ressarcir nos próprios livros (lacuna L14).", "DEVERIA", "Importante", "sim", "direto", INICIO,
  "Lacuna L14, registrada em divergencias-e-lacunas.md (as normas não tratam do caso)",
  "Devolução do mesmo PSP feita por SPI quando poderia ser nos livros", "Devolução entre PSPs diferentes, que segue o SPI",
  f"{DOC}/00-referencias/divergencias-e-lacunas.md"),
 ("PXA-DEV-06", "PSP do recebedor DEVERIA concluir a solicitação pix_automatico no DICT em 48 horas, no percentil 95 (indicador da ANS).", "DEVERIA", "Importante", "sim", "todas", INICIO,
  "Manual de Tempos 7.0, 4.2.1.9 (lacuna L12)",
  "Percentil 95 das solicitações acima de 48 horas", "Solicitação ainda pendente por causa do próprio cliente",
  f"{DOC}/05-efetivacao/devolucao-e-med.md#15-interpretações-e-dúvidas-em-aberto"),
 ("PXA-DEV-07", "A pacs.004 de devolução DEVE trazer no idFimAFim (OrgnlEndToEndId) o E2E da pacs.008 original, e no idOperacao (RtrId) um identificador único, com 32 caracteres no formato D, ISPB do agente, yyyyMMddHHmm em UTC e sequencial de 11 caracteres.", "DEVE", "Crítico", "não", "todas", INICIO,
  "Catálogo do SPI 5.13.2, planilha PACS004 (campos OrgnlEndToEndId e ReturnIdentification); Manual Operacional do DICT 8.5",
  "pacs.004 sem idFimAFim, com E2E diferente do da pacs.008 original, ou com idOperacao fora do formato ou repetido",
  "idOperacao gerado pelo participante indireto, com o ISPB dele, que é válido",
  f"{DOC}/00-referencias/mensagens-e-campos.md#pacs004-devolução-de-pagamento-liquidado"),
 ("PXA-DEV-08", "Na devolução de golpe (fundada suspeita de fraude, MED de fraude), a pacs.004 DEVE usar o código FR01 em codigoDevolucao.", "DEVE", "Crítico", "não", "todas", INICIO,
  "Catálogo do SPI 5.13.2, planilha PACS004 (domínio FR01); Manual Operacional do DICT 8.5, capítulo 20 (Recuperação de Valores)",
  "pacs.004 de golpe com codigoDevolucao diferente de FR01",
  "Cobrança indevida por erro do PSP do pagador: segue o fluxo 17.3 do DICT, com pacs.008 e REFU, não pacs.004",
  f"{DOC}/05-efetivacao/devolucao-e-med.md#13-situação-final"),
]

R["0009"] = [
 ("PXA-LIM-01", "PSP do pagador DEVE verificar o limite diário do dia em que o pagamento é feito, e não o do dia do agendamento.", "DEVE", "Crítico", "não", "todas", INICIO,
  "IN BCB 512/2024, arts. 9º a 12",
  "Limite diário checado no dia do agendamento", "Agendamento em um dia e pagamento em outro, com o limite do dia do pagamento",
  f"{DOC}/00-referencias/limites.md#limites-de-valor"),
 ("PXA-LIM-02", "O valor máximo começa desligado e só vale para agendamentos futuros. O PSP DEVE tratar como sem limite até o cliente ligá-lo.", "DEVE", "Crítico", "não", "todas", INICIO,
  "Requisitos Mínimos para a Experiência do Usuário 7.3, itens 28 a 31",
  "Recusa por valor máximo que o cliente não ligou", "Valor máximo ligado: aí vale a regra de PXA-AGD-03",
  f"{DOC}/00-referencias/limites.md#valor-máximo"),
 ("PXA-LIM-03", "PSP do pagador DEVERIA responder ao pedido de aumento do limite diário em até 8 horas.", "DEVERIA", "Importante", "não", "todas", INICIO,
  "IN BCB 512/2024, art. 12, § 2º",
  "Pedido de aumento sem resposta em 8 horas", "Redução do limite, que é imediata e não tem prazo de resposta",
  f"{DOC}/00-referencias/limites.md#limite-diário"),
 ("PXA-LIM-04", "Não DEVE haver mais de uma cobrança por ciclo (sem contar RIFL e NTAG). A recusa do agendamento é a consequência.", "NÃO DEVE", "Crítico", "não", "todas", INICIO,
  "Manual de Padrões 2.11.0, Anexo IV, 4.3.1",
  "Segunda cobrança agendada no mesmo ciclo", "RIFL ou NTAG no mesmo ciclo",
  f"{DOC}/00-referencias/limites.md#limites-de-quantidade"),
 ("PXA-LIM-05", "Uma pain.013 NÃO DEVE conter mais de 500 cobranças.", "NÃO DEVE", "Crítico", "não", "todas", INICIO,
  "Catálogo do SPI 5.13.2, pain.013",
  "Arquivo ou mensagem com 501 ou mais cobranças", "Mensagens em lote dentro do limite",
  f"{DOC}/00-referencias/limites.md#limites-de-quantidade"),
 ("PXA-CTA-01", "O recebedor DEVE ser empresa, com CNPJ ativo há pelo menos 6 meses e sem indícios de fraude.", "DEVE", "Crítico", "sim", "todas", INICIO,
  "Regulamento do Pix (Res. BCB 1/2020), art. 11-T, § 1º (divergência D6)",
  "Recebedor pessoa física, ou CNPJ com menos de 6 meses", "Empresa com CNPJ antigo, mas sob suspeita de fraude: não é o caso",
  f"{DOC}/00-referencias/tipos-de-conta.md#quais-contas-servem"),
 ("PXA-CTA-02", "Até 30/06/2027, PSP do pagador NÃO DEVE autorizar débito de conta-salário: a autorização é recusada com SA01.", "NÃO DEVE", "Crítico", "não", "todas", "2025-06-16 a 2027-06-30",
  "Catálogo do SPI 5.13.2, pain.012, código SA01",
  "Autorização aceita para conta de salário", "Conta de poupança, corrente ou pagamento (aceitas)",
  f"{DOC}/00-referencias/tipos-de-conta.md#quais-contas-servem"),
 ("PXA-CTA-03", "A partir de 01/07/2027, a conta-salário só PODE pagar por Pix Automático, e NÃO DEVE receber outros Pix (exceto os enviados pelo Tesouro Nacional e as devoluções).", "NÃO DEVE", "Crítico", "não", "todas", "a partir de 2027-07-01",
  "Res. BCB 587/2026, art. 3º, alínea f, do Regulamento do Pix",
  "Conta-salário recebendo Pix que não seja do Tesouro nem devolução", "Pix Automático pago por conta-salário, que passa a ser permitido",
  f"{DOC}/00-referencias/tipos-de-conta.md#mudanças-já-anunciadas"),
 ("PXA-CTA-04", "Número da conta: até 20 dígitos, com dígito verificador. Agência: até 4 dígitos, sem dígito verificador. Letra vira 0.", "DEVE", "Crítico", "não", "todas", INICIO,
  "Catálogo do SPI 5.13.2, campos de conta da pain.013 e pacs.008",
  "Número com mais de 20 dígitos, ou agência com dígito verificador", "Conta sem agência, em que o campo de agência fica vazio",
  f"{DOC}/00-referencias/tipos-de-conta.md#como-preencher"),
]

R["0010"] = [
 ("PXA-COM-01", "Ao cliente pagador, o PSP DEVERIA avisar o agendamento feito, com que é Pix Automático, a empresa, o valor e a data. Só este aviso pode ser desligado pelo cliente.", "DEVERIA", "Importante", "não", "todas", INICIO,
  "Requisitos Mínimos para a Experiência do Usuário 7.3, item 44",
  "Agendamento feito sem aviso ao cliente, com o aviso ainda ligado", "Cliente que desligou o aviso de agendamento feito",
  f"{DOC}/00-referencias/comunicacoes-ao-cliente.md#ao-cliente-pagador"),
 ("PXA-COM-02", "Após falta de saldo, o PSP DEVERIA avisar o motivo, a nova tentativa no mesmo dia e o horário da última tentativa.", "DEVERIA", "Importante", "não", "todas", INICIO,
  "Requisitos Mínimos para a Experiência do Usuário 7.3, item 45",
  "Aviso de falta de saldo sem a hora da última tentativa", "Aviso de falta de saldo após a última tentativa, em que a hora já não se aplica",
  f"{DOC}/00-referencias/comunicacoes-ao-cliente.md#ao-cliente-pagador"),
 ("PXA-COM-03", "Os avisos de não pagamento, de pagamento feito e de cancelamento NÃO DEVERIAM poder ser desligados pelo cliente.", "NÃO DEVERIA", "Importante", "não", "todas", INICIO,
  "Requisitos Mínimos para a Experiência do Usuário 7.3, itens 45 a 52",
  "Opção de desligar um desses avisos", "Desligar o aviso de agendamento feito (PXA-COM-01)",
  f"{DOC}/00-referencias/comunicacoes-ao-cliente.md#ao-cliente-pagador"),
 ("PXA-COM-04", "No Open Finance, o PSI NÃO DEVE dizer à empresa que faltou saldo ou limite, nem informar o valor máximo do cliente.", "NÃO DEVE", "Crítico", "não", "open-finance", INICIO,
  "Guia do Pix Automático no Open Finance, seção 2.2",
  "Aviso à empresa com motivo de saldo ou limite, ou com o valor máximo", "Aviso de cancelamento ou de agendamento feito, que é permitido",
  f"{DOC}/00-referencias/comunicacoes-ao-cliente.md#à-empresa"),
 ("PXA-COM-05", "PSP do recebedor DEVERIA avisar a empresa quando a autorização for confirmada ou cancelada, e quando o agendamento for feito.", "DEVERIA", "Importante", "não", "direto", INICIO,
  "Manual de Fluxos 2.1, seções 5.1 e 5.2.1.1",
  "Autorização confirmada sem aviso à empresa", "Aviso pela API Pix ou pelo arquivo padronizado, conforme o canal",
  f"{DOC}/00-referencias/comunicacoes-ao-cliente.md#à-empresa"),
]

R["0011"] = [
 ("PXA-DEB-01", "Recebedor PJ ou entidade não autorizada pelo BCB DEVE cobrar exclusivamente por Pix Automático, e não por débito automático (art. 2º-A). O alcance da expressão é INDETERMINADO (lacuna L15).", "DEVE", "Crítico", "sim", "todas", "desde 2025-10-13",
  "Res. CMN 5.251/2025 e Res. BCB 505/2025, art. 2º-A (lacuna L15)",
  "Débito automático cobrado de PJ ou de entidade não autorizada, fora da exceção do § 1º", "Mesma instituição depositária da destinatária (art. 2º-A, § 1º)",
  f"{DOC}/00-referencias/debito-automatico.md"),
 ("PXA-DEB-02", "Até 01/01/2027, tributos, convênios de serviços públicos e planos de saúde em conta de depósito PODEM usar débito automático. A partir de 01/01/2027, NÃO DEVEM (lacuna L16 sobre o prazo após 01/07/2027).", "NÃO DEVE", "Crítico", "sim", "todas", "a partir de 2027-01-01",
  "Res. CMN 5.278/2025 e Res. BCB 544/2025 (prazo de 01/01/2027); Res. BCB 631/2026 (pré-pagas até 01/01/2028); lacuna L16 sobre o prazo após 01/07/2027",
  "Débito automático de tributo ou convênio em conta de depósito depois de 01/01/2027", "Mesmos recebedores em conta pré-paga até 01/01/2028 (Res. BCB 631)",
  f"{DOC}/00-referencias/debito-automatico.md"),
 ("PXA-DEB-03", "A partir de 01/07/2027, a Res. BCB 565 reescreve a Res. BCB 51 e exige autorização prévia e expressa para o débito automático, com recusa pela depositária só com justificativa. A permanência do art. 2º-A nessa norma é INDETERMINADA (lacuna L17).", "DEVE", "Crítico", "sim", "todas", "a partir de 2027-07-01",
  "Res. BCB 565/2026, que reescreve a Res. BCB 51/2020, art. 3º, caput e art. 5º, § 3º (lacuna L17)",
  "Autorização de débito automático sem ser prévia e expressa, a partir de 01/07/2027", "Débito automático anterior a 01/07/2027, pela redação da 4.790",
  f"{DOC}/00-referencias/debito-automatico.md"),
 ("PXA-DEB-04", "A Res. CMN 4.790/2020 é revogada em 01/07/2027 pela Res. CMN 5.299/2026. Até essa data, a 4.790 continua a reger as contas de depósito e a conta-salário.", "DEVE", "Crítico", "não", "todas", "2025-06-16 a 2027-06-30",
  "Res. CMN 5.299/2026, art. 6º",
  "Aplicação da 4.790 depois de 30/06/2027", "Aplicação da 4.790 antes de 01/07/2027",
  f"{DOC}/00-referencias/debito-automatico.md"),
]

# ---------- conteúdo das ADRs ----------
ADR = {
 "0001": dict(titulo="Fonte única, data de referência e ritual de atualização", assunto="0 fonte única",
  contexto=["A documentação do Pix Automático está em `docs/01-pix-auto-documentacao-vigente`, e as normas, os books e a agenda de vigência em `docs/00-normas-gerais-vigentes`, `docs/01-todos-books-spi` e `docs/02-pix-automatico-notebookLM`.",
            "As skills do plugin só recebem `skills/`. Sem uma fonte única, cada resposta poderia usar uma cópia de data diferente."],
  decisao=["A fonte é `docs/`. A cópia que as skills leem é gerada por `scripts/sincronizar_pixauto.py` (ADR-0010 do repositório) e verificada pelo `validar.py`.",
           "Toda resposta sobre regra declara a **data de referência**, que é `normas_conferidas_em` do README da documentação (hoje 2026-12-20). A regra válida é a que tem vigência nessa data.",
           "Publicado não é valendo: uma regra com `a partir de` só entra em vigor na data indicada. Até lá, a versão atual continua certa.",
           "**Ritual de atualização**: (1) conferir a norma na página oficial; (2) atualizar o doc de fluxo e a referência comum; (3) atualizar as ADRs afetadas e o índice; (4) rodar o sincronizador; (5) rodar o validador; (6) conferir `revisar_ate` e a agenda."],
  alternativas=[("Apontar as skills para `docs/`", "Uma fonte só", "Não chega ao projeto alvo", "Plugin só distribui `skills/` (ADR-0010)"),
                ("Cópia manual", "Sem ferramenta", "Diverge sem aviso", "Sem verificação automática")],
  consequencias=["Ganhos: uma fonte, com cópia verificada e data explícita.", "Perdas aceitas: a cópia precisa ser regenerada a cada mudança.", "Complexidade: rodar o sincronizador e o validador a cada atualização."],
  gatilhos=["Uma norma alterada sem atualização da agenda por mais de 30 dias.", "A cópia embutida passar de 1 MB sem o material ser revisto."],
  refs=["[ADR-0010](../ADRs/0010-adrs-de-time-embutidas-no-review.md)", "[Como atualizar](../01-pix-auto-documentacao-vigente/00-referencias/como-atualizar.md)"]),
 "0002": dict(titulo="Variantes e caminho do dinheiro", assunto="VAR",
  contexto=["O Pix Automático tem três variantes: direto (PSP com Conta PI própria), indireto (PSP que liquida por meio de um liquidante) e Open Finance (iniciador PSI, pela API)."],
  decisao=["Cada regra declara a variante a que se aplica. Regra sem variante declarada vale para todas."],
  alternativas=[("Uma regra por fluxo, sem variante", "Menos linhas", "Mistura regras de caminhos diferentes", "Regra certa, mas a variante é necessária para julgar")],
  consequencias=["Ganhos: a regra certa para cada caso.", "Perdas aceitas: mais linhas na tabela."],
  gatilhos=["Uma nova variante de participação, ou uma mudança no caminho do dinheiro."],
  refs=["[Variantes](../01-pix-auto-documentacao-vigente/00-referencias/variantes.md)"]),
 "0003": dict(titulo="Autorização", assunto="AUT",
  contexto=["A autorização é o pedido que o cliente confirma no PSP dele. Passa por prazos curtos entre os PSPs e por validações de conta e de documento."],
  decisao=["As regras de confirmação e de conferência de documento valem para as variantes direta e indireta. No Open Finance, o consentimento segue a API (ver ADR-PIXAUTO-0002)."],
  alternativas=[("Validar só no agendamento", "Menos pontos de recusa", "A autorização já pode estar inválida", "Validação na autorização é a regra da norma")],
  consequencias=["Ganhos: recusa cedo, com código correto.", "Perdas aceitas: prazo de 1 minuto exige infraestrutura de resposta rápida."],
  gatilhos=["Confirmações acima de 1 minuto em mais de 1% das autorizações no trimestre."],
  refs=["[Autorização direta, jornada 1](../01-pix-auto-documentacao-vigente/01-autorizacao/direto-jornada-01.md)"]),
 "0004": dict(titulo="Gestão da autorização", assunto="GAU",
  contexto=["Depois de confirmada, a autorização pode ser cancelada pelo cliente ou pela empresa. O cancelamento derruba agendamentos futuros conforme o horário."],
  decisao=["O cancelamento até 22h derruba os agendamentos a partir do dia seguinte. Entre 22h e 23h59, mantém o do dia seguinte (IN BCB 513, art. 9º)."],
  alternativas=[("Cancelamento imediato de todos os agendamentos", "Simples", "Contraria o art. 9º", "A norma define o corte")],
  consequencias=["Ganhos: regra por horário, sem ambiguidade.", "Perdas aceitas: o cliente pode ver o agendamento do dia seguinte cancelado de manhã."],
  gatilhos=["Reclamação recorrente sobre o corte das 22h."],
  refs=["[Gestão da autorização, direto](../01-pix-auto-documentacao-vigente/02-gestao-autorizacao/direto.md)"]),
 "0005": dict(titulo="Agendamento", assunto="AGD",
  contexto=["O agendamento é a cobrança enviada pela empresa e aceita pelo PSP do pagador, entre 10 e 2 dias antes da data prevista.",
            "O agendamento não verifica saldo nem limite diário: essas verificações ficam para a efetivação."],
  decisao=["A janela de envio é de 10 a 2 dias corridos (IN BCB 513, art. 5º). A contagem dos 7 dias de NTAG segue a data de liquidação prevista (IN BCB 513, art. 7º, § 6º), registrada como divergência D1."],
  alternativas=[("Contar a NTAG pelo vencimento", "Mais simples", "Diverge da IN 513 quando o vencimento muda de dia", "A IN 513 prevalece pela ordem de confiança")],
  consequencias=["Ganhos: regras de tempo verificáveis.", "Perdas aceitas: D1 pode gerar diferença de um dia em casos de ajuste de dia útil."],
  gatilhos=["O Catálogo ou a IN 513 mudarem a base da contagem da NTAG."],
  refs=["[Agendamento, direto](../01-pix-auto-documentacao-vigente/03-agendamento/direto.md)"]),
 "0006": dict(titulo="Gestão do agendamento", assunto="GAG",
  contexto=["O cliente pode cancelar um agendamento até 23h59 da véspera. A empresa pode cancelar até 22h. Depois, o pagamento segue."],
  decisao=["Os prazos da IN 513 valem. A possibilidade de o cliente cancelar uma NTAG é **divergência D2**, e a resposta é **INDETERMINADO** até a confirmação do BCB. Não se afirma nenhum dos dois lados."],
  alternativas=[("Permitir sempre o cancelamento de NTAG", "Atende o cliente", "Pode contrariar o Manual de Padrões", "Divergência em aberto")],
  consequencias=["Ganhos: a incerteza fica registrada e rastreável.", "Perdas aceitas: a regra PXA-GAG-03 fica INDETERMINADA até a resposta do BCB."],
  gatilhos=["Resposta do BCB sobre D2.", "Nova versão do Manual de Padrões."],
  refs=["[Gestão do agendamento, direto](../01-pix-auto-documentacao-vigente/04-gestao-agendamento/direto.md)"]),
 "0007": dict(titulo="Efetivação e novas tentativas", assunto="EFT",
  contexto=["A efetivação ocorre nas janelas de 0h às 8h e de 18h às 21h, no canal secundário. Há análise de fraude que pode adiar a ordem."],
  decisao=["A efetivação segue as janelas da IN 513, art. 7º. A análise de fraude de 30 e 60 minutos (Manual de Tempos 7.0, seção 2) é aplicada ao Pix Automático por interpretação (lacuna L3)."],
  alternativas=[("Efetivar fora das janelas", "Mais chances de pagamento", "Contraria a norma", "Janelas são obrigatórias")],
  consequencias=["Ganhos: a regra de janela é verificável.", "Perdas aceitas: o efeito da análise sobre o fim da janela segue em aberto."],
  gatilhos=["Nova versão do Manual de Tempos, na seção 2."],
  refs=["[Efetivação, direto](../01-pix-auto-documentacao-vigente/05-efetivacao/direto.md)"]),
 "0008": dict(titulo="Devolução e MED", assunto="DEV",
  contexto=["A devolução pode ser pedida pelo cliente (MED) até 80 dias da transação, e iniciada até 90 dias dela. A partir de 01/02/2027, a Res. BCB 587 muda o prazo da cobrança híbrida paga por boleto."],
  decisao=["Os prazos do MED e da devolução seguem a norma. A devolução entre PSPs diferentes segue o SPI. A devolução no mesmo PSP, nos livros dele, fica como lacuna L14 (interpretação do projeto)."],
  alternativas=[("Devolver só pelo SPI", "Padronizado", "Mesmo PSP não precisa do SPI", "Lacuna L14 em aberto")],
  consequencias=["Ganhos: prazos verificáveis.", "Perdas aceitas: L14 segue em aberto."],
  gatilhos=["Resposta do BCB sobre L14 ou L12."],
  refs=["[Devolução e MED](../01-pix-auto-documentacao-vigente/05-efetivacao/devolucao-e-med.md)"]),
 "0009": dict(titulo="Limites, prazos, tipos de conta", assunto="LIM, CTA",
  contexto=["Limites de valor, de quantidade e tipos de conta aceitos ficam em referências comuns. A conta-salário muda a partir de 01/07/2027 pela Res. BCB 587."],
  decisao=["O valor máximo começa desligado. O limite diário é verificado na efetivação. A conta-salário é recusada até 30/06/2027 (SA01), e a partir de 01/07/2027 só pode pagar por Pix Automático."],
  alternativas=[("Manter a conta-salário fora em todo o período", "Mais simples", "Ignora a Res. BCB 587 a partir de 2027", "Regra com vigência explícita")],
  consequencias=["Ganhos: vigência explícita por regra.", "Perdas aceitas: a regra futura depende da agenda."],
  gatilhos=["Confirmação do efeito da Res. BCB 587 na conta-salário (lacuna L18)."],
  refs=["[Limites](../01-pix-auto-documentacao-vigente/00-referencias/limites.md)", "[Tipos de conta](../01-pix-auto-documentacao-vigente/00-referencias/tipos-de-conta.md)"]),
 "0010": dict(titulo="Comunicações ao cliente", assunto="COM",
  contexto=["O PSP avisa o cliente pagador de agendamento, de falta de saldo ou de limite, de pagamento e de cancelamento. No Open Finance, o aviso de consentimento é do PSI."],
  decisao=["O cliente só pode desligar o aviso de agendamento feito. Os demais avisos são obrigatórios."],
  alternativas=[("Permitir desligar todos os avisos", "Menos ruído", "Contraria o item 44 e os seguintes", "Requisito de experiência")],
  consequencias=["Ganhos: aviso obrigatório rastreável.", "Perdas aceitas: mais notificações ao cliente."],
  gatilhos=["Nova versão dos Requisitos Mínimos 7.3."],
  refs=["[Comunicações ao cliente](../01-pix-auto-documentacao-vigente/00-referencias/comunicacoes-ao-cliente.md)"]),
 "0011": dict(titulo="Débito automático × Pix Automático", assunto="DEB",
  contexto=["O débito automático é regido por norma própria (Res. CMN 4.790/2020 e Res. BCB 51/2020), e não é mensagem do SPI. O art. 2º-A (Res. CMN 5.251/2025 e Res. BCB 505/2025) exige Pix Automático para PJ ou entidade não autorizada, a partir de 13/10/2025.",
            "Há quatro marcos: 01/01/2027 (fim da exceção de tributos e convênios em conta de depósito), 01/02/2027 e 01/07/2027 (Res. BCB 587 e 565) e 01/01/2028 (pré-pagas, Res. BCB 631)."],
  decisao=["O alcance de 'PJ ou entidade não autorizada' é **INDETERMINADO** (L15). A permanência do art. 2º-A na Res. BCB 51 a partir de 01/07/2027 é **INDETERMINADA** (L17). O prazo de 01/01/2028 em conta de depósito após a revogação da 4.790 é **INDETERMINADO** (L16)."],
  alternativas=[("Afirmar o alcance mais amplo do art. 2º-A", "Regra simples", "Pode obrigar instituição autorizada a mudar a cobrança", "Ambiguidade registrada")],
  consequencias=["Ganhos: a regra de convivência fica explícita.", "Perdas aceitas: três regras ficam INDETERMINADAS até a confirmação do BCB."],
  gatilhos=["Antes de 01/01/2027: conferir a 4.790 e a Res. BCB 51 na redação vigente, e a publicação de qualquer prorrogação.",
            "Publicação de resposta do BCB sobre L15, L16 ou L17."],
  refs=["[Débito automático](../01-pix-auto-documentacao-vigente/00-referencias/debito-automatico.md)", "[Normas: débito automático](../00-normas-gerais-vigentes/13-debito-automatico/README.md)"]),
}

SLUG = {"0001": "fonte-unica-data-referencia-vigencia", "0002": "variantes-caminho-do-dinheiro", "0003": "autorizacao", "0004": "gestao-da-autorizacao", "0005": "agendamento", "0006": "gestao-do-agendamento", "0007": "efetivacao-novas-tentativas", "0008": "devolucao-e-med", "0009": "limites-prazos-contas", "0010": "comunicacoes-ao-cliente", "0011": "debito-automatico-pix-automatico"}
ORDEM_AREA = {"0002": "VAR", "0003": "AUT", "0004": "GAU", "0005": "AGD", "0006": "GAG", "0007": "EFT", "0008": "DEV", "0009": "LIM, CTA", "0010": "COM", "0011": "DEB"}
TITULOS_ADR = {"0001": "Fonte única, data de referência e ritual de atualização"}


def linhas_tabela(regras):
    cab = ["ID", "Regra", "Nível", "Severidade", "Ajustável", "Variante", "Vigência", "Fonte normativa", "Como detectar", "Não é violação", "Explicação"]
    out = ["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)]
    for r in regras:
        cel = []
        for i, c in enumerate(r):
            if i == 10:
                cel.append(f"[ver]({c})")
            else:
                cel.append(c.replace("|", "/"))
        out.append("| " + " | ".join(cel) + " |")
    return out


def escreve_adr(num):
    a = ADR[num]
    regras = R.get(num, [])
    arq = DEST / f"ADR-PIXAUTO-{num}-{SLUG[num]}.md"
    t = []
    t.append(f"# ADR-PIXAUTO-{num}: {a['titulo']}\n")
    t.append("- **Status:** Aceita")
    t.append("- **Tipo:** decisão")
    t.append(f"- **Data:** {DATA}")
    t.append("- **Responsáveis:** mantenedores do ai-code-foundry")
    t.append(f"- **Assunto/prefixo:** {a['assunto']}\n")
    t.append("## Contexto\n")
    t += [f"- {c}" for c in a["contexto"]]
    t.append("\n## Decisão\n")
    t += [f"- {d}" for d in a["decisao"]]
    if regras:
        t.append("\n### Regras verificáveis\n")
        t.append("Em revisão, o achado cita o ID e esta ADR. Regra com `Ajustável: não` é normativa, e a de `sim` registra decisão do projeto sobre divergência ou lacuna.\n")
        t += linhas_tabela(regras)
    t.append("\n## Alternativas consideradas\n")
    t.append("| Alternativa | Ganho | Custo / risco | Por que foi descartada |")
    t.append("|---|---|---|---|")
    t += [f"| {x[0]} | {x[1]} | {x[2]} | {x[3]} |" for x in a["alternativas"]]
    t.append("\n## Consequências\n")
    t += [f"- {c}" for c in a["consequencias"]]
    t.append("\n## Gatilhos de revisão\n")
    t += [f"- {g}" for g in a["gatilhos"]]
    t.append("\n## Referências\n")
    t += [f"- {x}" for x in a["refs"]]
    arq.write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    return arq.name


# ---------- índice (README) e checklist, gerados a partir das mesmas tuplas ----------
REF = DATA  # data de referência: normas_conferidas_em do README da documentação
AREA = {"VAR": "Variantes", "AUT": "Autorização", "GAU": "Gestão da autorização", "AGD": "Agendamento",
        "GAG": "Gestão do agendamento", "EFT": "Efetivação e novas tentativas", "DEV": "Devolução e MED",
        "LIM": "Limites", "CTA": "Contas", "COM": "Comunicações", "DEB": "Débito automático"}
# O que muda em cada data da agenda. Datas sem descrição aqui caem no texto genérico.
AGENDA_DESC = {
    "2025-06-16": "Início de operação do Pix Automático (vigência de base de todas as regras de Pix Automático)",
    "2025-10-13": "Art. 2º-A: recebedor PJ ou entidade não autorizada só usa Pix Automático (Res. CMN 5.251 e Res. BCB 505)",
    "2026-12-20": "Data de referência desta revisão; EFT-05 passa a valer (interpretação)",
    "2027-01-01": "Fim da exceção de tributos, convênios e planos de saúde em conta de depósito (Res. CMN 5.278 e Res. BCB 544)",
    "2027-02-01": "Res. BCB 587: cobrança híbrida e devoluções (arts. 39, 40, 41-A e 11-AA)",
    "2027-06-30": "Último dia da Res. CMN 4.790, com a conta-salário recusada (SA01); revogação em 01/07/2027",
    "2027-07-01": "Res. BCB 587 (conta-salário pagadora só de Pix Automático); Res. BCB 565 (débito automático); revogação da 4.790 (Res. CMN 5.299)",
}


def inicio_fim(v):
    """'desde X' e 'a partir de X' dão (X, None); 'X a Y' dá (X, Y). Vigência malformada levanta erro."""
    if v.startswith("desde "):
        return v[6:], None
    if v.startswith("a partir de "):
        return v[12:], None
    if " a " in v:
        a, b = v.split(" a ")
        return a, b
    raise ValueError("vigência malformada: " + v)


def _vigente(v, ref=REF):
    ini, fim = inicio_fim(v)
    return ini <= ref and (fim is None or ref <= fim)


def _fmt(d):
    a, m, dd = d.split("-")
    return f"{dd}/{m}/{a}"


def escreve_indice_e_checklist():
    """Grava README.md (índice, total, agenda) e checklist-validacao.md a partir de R e ADR."""
    rows = [(num, r) for num in sorted(R) for r in R[num]]
    criticas = [(n, r) for n, r in rows if r[2] in ("DEVE", "NÃO DEVE")]
    vigentes = [(n, r) for n, r in criticas if _vigente(r[6])]

    # checklist: só DEVE/NÃO DEVE vigentes na data de referência
    ck = ["# Checklist de validação do Pix Automático", "",
          "Lista exata das regras **DEVE** e **NÃO DEVE** vigentes na data de referência. O validador falha se a lista divergir do conjunto de regras críticas das ADRs. Regra com vigência futura entra quando a data chegar.", "",
          f"- Data de referência: {REF}",
          "- Gerado a partir das tabelas das ADRs em `ADR-PIXAUTO-*.md`. Cada linha cita o ID e a ADR.", ""]
    for area, nome in AREA.items():
        itens = [(n, r) for n, r in vigentes if r[0].split("-")[1] == area]
        if not itens:
            continue
        ck.append(f"## {nome} (`PXA-{area}-*`)\n")
        for n, r in itens:
            ck.append(f"- [ ] {r[0]} ({r[2]}): {r[1]} (ADR-PIXAUTO-{n})")
        ck.append("")
    (DEST / "checklist-validacao.md").write_text("\n".join(ck) + "\n", encoding="utf-8", newline="\n")

    # agenda: toda data de início ou fim de vigência, com o que muda
    datas = {}
    for n, r in rows:
        ini, fim = inicio_fim(r[6])
        for d in (ini, fim):
            if d:
                datas.setdefault(d, []).append(r[0])
    agenda = []
    for d in sorted(datas):
        oq = AGENDA_DESC.get(d, "Vigência de regra")
        agenda.append(f"| {_fmt(d)} | {oq} | {', '.join(sorted(set(datas[d])))} |")

    # índice de ADRs com contagem de regras
    tab = ["| ADR | Assunto | Prefixo | Status | Regras |", "|---|---|---|---|---|"]
    for num in sorted(ADR):
        arq = f"ADR-PIXAUTO-{num}-{SLUG[num]}.md"
        tab.append(f"| [ADR-PIXAUTO-{num}]({arq}) | {ADR[num]['titulo']} | {ADR[num]['assunto']} | Aceita | {len(R.get(num, []))} |")

    readme = f"""---
titulo: ADRs do Pix Automático
normas_conferidas_em: {REF}
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# ADRs do Pix Automático

Registro das decisões sobre o Pix Automático e o débito automático, com as regras verificáveis `PXA-*`. Cada regra liga a norma (ou a divergência e lacuna registrada) à seção do documento que a explica.

- **Data de referência:** {REF}
- **Total de regras:** {len(rows)}
- **Regras DEVE/NÃO DEVE vigentes:** {len(vigentes)} (ver [checklist](checklist-validacao.md))

## Índice

{chr(10).join(tab)}

## Agenda de vigência

Datas em que uma regra começa ou deixa de valer. Toda regra com `a partir de` ou com fim de vigência aparece aqui.

| Data | O que muda | Regras |
|---|---|---|
{chr(10).join(agenda)}

## Como ler

1. Em cada ADR, a tabela "Regras verificáveis" tem os campos na ordem `ID`, `Regra`, `Nível`, `Severidade`, `Ajustável`, `Variante`, `Vigência`, `Fonte normativa`, `Como detectar`, `Não é violação` e `Explicação`.
2. `Ajustável: não` é norma; `Ajustável: sim` é interpretação ou divergência do projeto. Regra `sim` com decisão INDETERMINADA não deve ser afirmada como fato.
3. Para responder, escolha a regra cuja vigência inclui a data de referência.

## Atualização

Ao mudar uma norma, siga [o ritual de atualização](ADR-PIXAUTO-0001-fonte-unica-data-referencia-vigencia.md). Para regenerar tudo, rode `python scripts/remontar_pixauto.py`, que gera as ADRs, o índice, o checklist e a cópia embutida, e depois valida.
"""
    (DEST / "README.md").write_text(readme, encoding="utf-8", newline="\n")
    return len(rows), len(vigentes)


def gerar_tudo():
    """Ponto único de remontagem das ADRs Pix Automático: ADRs, índice e checklist."""
    DEST.mkdir(parents=True, exist_ok=True)
    for num in sorted(ADR):
        escreve_adr(num)
    return escreve_indice_e_checklist()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    n_regras, n_vig = gerar_tudo()
    print(f"ADRs: {len(ADR)}, regras: {n_regras}, DEVE/NÃO DEVE vigentes: {n_vig}")
