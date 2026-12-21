# Checklist de validação do Pix Automático

Lista exata das regras **DEVE** e **NÃO DEVE** vigentes na data de referência. O validador falha se a lista divergir do conjunto de regras críticas das ADRs. Regra com vigência futura entra quando a data chegar.

- Data de referência: 2026-12-20
- Gerado a partir das tabelas das ADRs em `ADR-PIXAUTO-*.md`. Cada linha cita o ID e a ADR.

## Variantes (`PXA-VAR-*`)

- [ ] PXA-VAR-01 (NÃO DEVE): Dois PSPs diretos não compartilham liquidante: cada um liquida na própria Conta PI. (ADR-PIXAUTO-0002)
- [ ] PXA-VAR-02 (DEVE): PSP indireto liquida por meio de um liquidante direto, na Conta PI deste, conforme o contrato entre os dois. (ADR-PIXAUTO-0002)
- [ ] PXA-VAR-03 (NÃO DEVE): No Open Finance, o PSI dá a ordem pela API e NÃO DEVE receber, guardar ou liquidar o dinheiro do cliente. (ADR-PIXAUTO-0002)

## Autorização (`PXA-AUT-*`)

- [ ] PXA-AUT-01 (DEVE): PSP do pagador DEVE recusar a autorização com AC01 quando a conta informada não existe. (ADR-PIXAUTO-0003)
- [ ] PXA-AUT-02 (DEVE): PSP do pagador DEVE conferir o CPF ou CNPJ do pagador e o idRecorrencia, e recusar com AP02 ou AP04 se não conferirem. (ADR-PIXAUTO-0003)
- [ ] PXA-AUT-05 (NÃO DEVE): PSP do pagador NÃO DEVE usar, para a cobrança, conta diferente da informada na autorização, pois a pain.013 não traz o número da conta do pagador. (ADR-PIXAUTO-0003)

## Gestão da autorização (`PXA-GAU-*`)

- [ ] PXA-GAU-01 (DEVE): Cancelamento da autorização pelo cliente DEVE derrubar os agendamentos a partir do dia seguinte. O agendamento do próprio dia segue. (ADR-PIXAUTO-0004)
- [ ] PXA-GAU-02 (DEVE): Cancelamento da recorrência pela empresa, feito até as 22h, DEVE derrubar os agendamentos a partir do dia seguinte. (ADR-PIXAUTO-0004)
- [ ] PXA-GAU-03 (DEVE): Cancelamento da recorrência pela empresa entre 22h e 23h59 DEVE manter também o agendamento do dia seguinte. (ADR-PIXAUTO-0004)
- [ ] PXA-GAU-04 (DEVE): PSP que recebe o cancelamento DEVE checar quem pediu e a qual PSP a autorização pertence, e recusar com AP10 ou AP11 se não conferir. (ADR-PIXAUTO-0004)

## Agendamento (`PXA-AGD-*`)

- [ ] PXA-AGD-01 (DEVE): PSP do recebedor DEVE enviar a primeira cobrança (AGND) de 10 a 2 dias corridos antes da data prevista. (ADR-PIXAUTO-0005)
- [ ] PXA-AGD-02 (DEVE): PSP do pagador DEVE agendar a cobrança em até 2 horas após receber a pain.013. (ADR-PIXAUTO-0005)
- [ ] PXA-AGD-03 (NÃO DEVE): PSP do pagador NÃO DEVE agendar cobrança com valor diferente do fixo (AM09) ou acima do valor máximo do cliente (AM02). (ADR-PIXAUTO-0005)
- [ ] PXA-AGD-04 (DEVE): PSP do recebedor DEVE reenviar a cobrança recusada até 2 dias antes da data prevista. Depois disso, a recusa é FCD2. (ADR-PIXAUTO-0005)
- [ ] PXA-AGD-05 (DEVE): Cobrança por NTAG DEVE ocorrer até 7 dias corridos após a data prevista original, em no máximo 3 datas, sem passar do próximo ciclo. (ADR-PIXAUTO-0005)
- [ ] PXA-AGD-07 (DEVE): PSP do recebedor DEVE enviar a RIFL até as 21h do dia previsto. Depois disso, o PSP do pagador não aceita mais. (ADR-PIXAUTO-0005)

## Gestão do agendamento (`PXA-GAG-*`)

- [ ] PXA-GAG-01 (DEVE): Cliente pode cancelar um agendamento até 23h59 da véspera. Depois disso, o pagamento segue. (ADR-PIXAUTO-0006)
- [ ] PXA-GAG-02 (DEVE): PSP do recebedor DEVE enviar o pedido de cancelamento da empresa ao PSP do pagador até as 22h da véspera. Depois disso, o PSP do pagador recusa com FBRD. (ADR-PIXAUTO-0006)
- [ ] PXA-GAG-03 (NÃO DEVE): NTAG cancelada pelo cliente: a norma é divergente. Pelo art. 8º, I, da IN 513, o cancelamento é obrigatório até 23h59; pelo Manual de Padrões 2.11.0, o cliente não pode cancelar NTAG. Valor em aberto: INDETERMINADO até confirmação do BCB. (ADR-PIXAUTO-0006)

## Efetivação e novas tentativas (`PXA-EFT-*`)

- [ ] PXA-EFT-01 (NÃO DEVE): PSP do pagador NÃO DEVE efetivar a cobrança fora das janelas de 0h às 8h e de 18h às 21h. (ADR-PIXAUTO-0007)
- [ ] PXA-EFT-02 (DEVE): PSP do pagador DEVE verificar o saldo e o limite diário na efetivação. Falta de saldo gera AM04 ou AB10 na tentativa. (ADR-PIXAUTO-0007)
- [ ] PXA-EFT-03 (DEVE): PSP do pagador DEVE liquidar a ordem no canal secundário em até 45 minutos. Passado esse prazo, o SPI rejeita. (ADR-PIXAUTO-0007)

## Devolução e MED (`PXA-DEV-*`)

- [ ] PXA-DEV-01 (DEVE): Na devolução por cobrança indevida (MED), o PSP DEVE devolver ao cliente em 24 horas após o pedido, com recursos próprios. (ADR-PIXAUTO-0008)
- [ ] PXA-DEV-02 (DEVE): Iniciar devolução no MED DEVE acontecer até 90 dias da transação original. Depois disso, não há mais devolução. (ADR-PIXAUTO-0008)
- [ ] PXA-DEV-07 (DEVE): A pacs.004 de devolução DEVE trazer no idFimAFim (OrgnlEndToEndId) o E2E da pacs.008 original, e no idOperacao (RtrId) um identificador único, com 32 caracteres no formato D, ISPB do agente, yyyyMMddHHmm em UTC e sequencial de 11 caracteres. (ADR-PIXAUTO-0008)
- [ ] PXA-DEV-08 (DEVE): Na devolução de golpe (fundada suspeita de fraude, MED de fraude), a pacs.004 DEVE usar o código FR01 em codigoDevolucao. (ADR-PIXAUTO-0008)

## Limites (`PXA-LIM-*`)

- [ ] PXA-LIM-01 (DEVE): PSP do pagador DEVE verificar o limite diário do dia em que o pagamento é feito, e não o do dia do agendamento. (ADR-PIXAUTO-0009)
- [ ] PXA-LIM-02 (DEVE): O valor máximo começa desligado e só vale para agendamentos futuros. O PSP DEVE tratar como sem limite até o cliente ligá-lo. (ADR-PIXAUTO-0009)
- [ ] PXA-LIM-04 (NÃO DEVE): Não DEVE haver mais de uma cobrança por ciclo (sem contar RIFL e NTAG). A recusa do agendamento é a consequência. (ADR-PIXAUTO-0009)
- [ ] PXA-LIM-05 (NÃO DEVE): Uma pain.013 NÃO DEVE conter mais de 500 cobranças. (ADR-PIXAUTO-0009)

## Contas (`PXA-CTA-*`)

- [ ] PXA-CTA-01 (DEVE): O recebedor DEVE ser empresa, com CNPJ ativo há pelo menos 6 meses e sem indícios de fraude. (ADR-PIXAUTO-0009)
- [ ] PXA-CTA-02 (NÃO DEVE): Até 30/06/2027, PSP do pagador NÃO DEVE autorizar débito de conta-salário: a autorização é recusada com SA01. (ADR-PIXAUTO-0009)
- [ ] PXA-CTA-04 (DEVE): Número da conta: até 20 dígitos, com dígito verificador. Agência: até 4 dígitos, sem dígito verificador. Letra vira 0. (ADR-PIXAUTO-0009)

## Comunicações (`PXA-COM-*`)

- [ ] PXA-COM-04 (NÃO DEVE): No Open Finance, o PSI NÃO DEVE dizer à empresa que faltou saldo ou limite, nem informar o valor máximo do cliente. (ADR-PIXAUTO-0010)

## Débito automático (`PXA-DEB-*`)

- [ ] PXA-DEB-01 (DEVE): Recebedor PJ ou entidade não autorizada pelo BCB DEVE cobrar exclusivamente por Pix Automático, e não por débito automático (art. 2º-A). O alcance da expressão é INDETERMINADO (lacuna L15). (ADR-PIXAUTO-0011)
- [ ] PXA-DEB-04 (DEVE): A Res. CMN 4.790/2020 é revogada em 01/07/2027 pela Res. CMN 5.299/2026. Até essa data, a 4.790 continua a reger as contas de depósito e a conta-salário. (ADR-PIXAUTO-0011)

