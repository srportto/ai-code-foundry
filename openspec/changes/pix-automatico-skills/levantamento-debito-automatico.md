# Levantamento: débito automático × Pix Automático (conferido em 2026-12-20)

Fontes primárias lidas na API de normativos do BCB (textos salvos em `normas/`):
- Res. CMN 4.790/2020, consolidada v5 (PDF lido) — contas de depósitos e conta-salário. Existe v6 (após CMN 5.278).
- Res. CMN 5.251/2025 e Res. BCB 505/2025 (25/09/2025, vigência 13/10/2025) — incluem art. 2º-A.
- Res. CMN 5.278/2025 e Res. BCB 544/2025 (24/12/2025) — exceção até 01/01/2027.
- Res. BCB 552/2026 (03/03/2026) — Res. BCB 51 passa a cobrir conta de pagamento pré-paga; art. 15 (IP destinatária).
- Res. CMN 5.299/2026 (04/05/2026) — diretrizes da Lei 15.252/2025; art. 4º princípios do débito automático; art. 6º revoga a 4.790 em 01/07/2027.
- Res. BCB 565/2026 (04/05/2026, vigência 01/07/2027) — Res. BCB 51 vira "Dispõe sobre o débito automático" para depósitos, pré-pagas e conta-salário.
- Res. BCB 631/2026 (17/12/2026) — exceção da Res. BCB 51 adiada para 01/01/2028.
- Res. BCB 587/2026 (18/09/2026) — Regulamento do Pix: Pix Automático em conta-salário (01/07/2027), cobrança híbrida (01/02/2027), arts. 39, 40, 41-A (01/02/2027).

## Regra central (art. 2º-A da 4.790 e da Res. BCB 51)
Autorização/cancelamento de débito em conta cujo usuário final recebedor seja **PJ ou entidade não autorizada a funcionar pelo BCB**
→ **exclusivamente** pela regulamentação do Pix Automático.
- §1º exceção: instituição depositária = destinatária (mesma instituição) → segue a norma de débito automático.
- §2º adequação: 01/01/2026; exceção tributos, convênios de serviços públicos e planos de saúde:
  - contas de depósito (CMN 4.790, via 5.278): **01/01/2027**
  - contas de pagamento pré-pagas (BCB 51, via 544 → 631): **01/01/2028**
- Interpretação a registrar: "PJ ou entidade não autorizada" — o qualificador "não autorizada" alcança a PJ? Leitura adotada pelo mercado:
  recebedor que não é instituição autorizada pelo BCB. Débito automático segue para: mesma instituição; recebedor instituição autorizada
  (ex.: crédito de outro banco); recebedor PF (segundo fontes secundárias). Confirmar.
- Dúvida: em 01/07/2027 a 4.790 é revogada e a Res. BCB 51 (prazo 2028) passa a cobrir depósitos. O prazo das exceções em conta de depósito volta a 2028? Confirmar com o BCB.

## Débito automático (4.790, regras vigentes até 30/06/2027)
- Art. 3º: prévia autorização do titular; formalizada na depositária ou por meio da destinatária; finalidade específica, conta discriminada,
  escrita/eletrônica, prazo (pode ser indeterminado); pode especificar datas; mais de uma conta só se formalizada na depositária.
- Art. 4º: operações de crédito/arrendamento: individualizada por contrato; manifestação inequívoca sobre limite de crédito e obrigação
  vencida (inclusive parcial); vedado adiantamento a depositante.
- Art. 5º: via destinatária: comunicação eletrônica com **10 dias** de antecedência; depositária comunica acatamento em **2 dias úteis**.
- Art. 6º–9º: direito de cancelar; via destinatária encaminha em 2 dias úteis, com 1 dia útil de antecedência; acatamento em 2 dias úteis;
  crédito: cancelamento pela destinatária, ou na depositária se o cliente não reconhece a autorização.
- Art. 10: encerrar todas as contas sem substituta = cancelamento.
- Art. 11/11-A: autenticação pela depositária (ou pela destinatária quando via ela); arts. 5,7,9 não se aplicam no mesmo conglomerado/cooperativo.
- Art. 12: listar autorizações vigentes e débitos dos próximos 2 dias úteis; extrato específico para PF/ME/EPP.
- Art. 13: guarda de 5 anos. Art. 14: redutor de juros por débito em conta e sua exclusão no cancelamento.

## Mudanças em 01/07/2027 (Res. BCB 565)
- Abrange depósitos, pré-pagas e conta-salário; "prévia e **expressa**" autorização.
- Crédito: termo específico; data do débito; prazo de validade; opção de débito em data diferente se falhar; vedados débitos simultâneos em várias contas.
- §3º art. 5º: depositária só recusa com justificativa fundamentada em 2 dias úteis.
- Art. 6º: direito de cancelar "com exceção de casos previstos na regulamentação vigente".
- Art. 12 III: informar contrato/parcela e montante com 2 dias úteis; comunicado a cada débito; destinatária também informa.
- Art. 14-A: ressarcimento entre instituições limitado a custo comprovado, sem repasse ao cliente.

## Lacunas da documentação Pix (docs/01-pix-auto-documentacao-vigente)
- Res. BCB 587 não aparece em lugar nenhum: conta-salário passa a admitir Pix Automático (só saída) em 01/07/2027, sem jornadas 3 e 4
  (alíneas c e d); hoje `tipos-de-conta.md` diz "recusa com SA01".
- Arts. 39, 40 e 41-A (devolução, Pix Automático) mudam em 01/02/2027.
- Débito automático: ausente.

## Fontes secundárias (só contexto, não regra)
CNN Brasil, Contabilizei, Cora, Stone, Finsiders, Seu Crédito Digital, letsmoney — ausência de convênio, autorização no app do banco do pagador,
risco de cobrança dupla na migração (empresa deve parar o débito antigo).
