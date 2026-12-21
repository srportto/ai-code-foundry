---
titulo: Débito automático
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-01-01
---

# Débito automático

**Usado em:** [variantes.md](variantes.md), [divergencias-e-lacunas.md](divergencias-e-lacunas.md) e as skills `pix-automatico-comparativo` e `pix-automatico-regras`. Para rever este arquivo, veja [como atualizar](como-atualizar.md).

O débito automático é a **autorização de débito em conta**: o titular autoriza o credor a lançar, na conta dele, cobranças futuras. Nas normas, ele é tratado pelas resoluções abaixo. **Não está no SPI**: não há mensagem `pain` nem `pacs` para ele, e cada banco executa o lançamento em conta.

**Atenção:** desde 13/10/2025, o débito automático **não é mais livre** para a maioria das empresas. Veja a [regra de convivência](#regra-de-convivência-com-o-pix-automático) antes de usar qualquer seção abaixo.

## Normas que regem

| Norma | Assunto | Vigência |
|---|---|---|
| [Resolução CMN 4.790/2020](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50957/Res_4790_v5_L.pdf) | Contas de depósitos e conta-salário | 01/03/2021, com as alterações abaixo |
| [Resolução BCB 51/2020](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=51) | Contas de pagamento pré-pagas (desde a Res. BCB 552/2026). Até 30/06/2027, depósitos e conta-salário ficam na 4.790 | Publicada no DOU de 17/12/2020 |
| Resolução CMN 5.251/2025 e Resolução BCB 505/2025 | Incluem o art. 2º-A (convivência com o Pix Automático) | 13/10/2025 |
| Resolução CMN 5.278/2025 e Resolução BCB 544/2025 | Prazo de adequação para tributos, convênios de serviços públicos e planos de saúde | 24/12/2025 |
| Resolução BCB 552/2026 | Res. BCB 51 passa a tratar de contas de pagamento pré-pagas | 03/03/2026 |
| Resolução CMN 5.299/2026 | Diretrizes da Lei 15.252/2025. Art. 6º revoga a 4.790 | 04/05/2026; revogação em 01/07/2027 |
| Resolução BCB 565/2026 | Reescreve a Res. BCB 51 como "Dispõe sobre o débito automático", com depósitos, pré-pagas e conta-salário | 01/07/2027 |
| Resolução BCB 631/2026 | Prazo de adequação das contas pré-pagas para 01/01/2028 | 17/12/2026 |

A **Resolução BCB 587/2026** não altera o débito automático. Ela trata do Pix Automático (ver [tipos de conta](tipos-de-conta.md)).

## Linha do tempo

| Data | O que acontece |
|---|---|
| 01/03/2021 | 4.790 em vigor |
| 13/10/2025 | Art. 2º-A: recebedor PJ ou entidade não autorizada → **só Pix Automático** |
| 01/01/2026 | Prazo para adequar contratos e autorizações vigentes ao art. 2º-A |
| 03/03/2026 | Res. BCB 552: Res. BCB 51 passa a cobrir contas pré-pagas |
| **01/01/2027** | Fim da exceção de tributos, convênios de serviços públicos e planos de saúde em **contas de depósito** |
| 01/07/2027 | 4.790 revogada (Res. CMN 5.299, art. 6º). Res. BCB 565 em vigor, com regras novas para débito automático |
| **01/01/2028** | Fim da exceção de tributos, convênios de serviços públicos e planos de saúde em **contas pré-pagas** |

## Regra de convivência com o Pix Automático

Texto do **art. 2º-A**, incluído na 4.790 pela Res. CMN 5.251 e na Res. BCB 51 pela Res. BCB 505 (em vigor desde 13/10/2025):

> A autorização e o cancelamento de autorização de débitos nas contas [...] que tenham como usuário final recebedor dos recursos referentes à autorização de débito **pessoa jurídica ou entidade não autorizada a funcionar pelo Banco Central do Brasil** devem observar, **exclusivamente**, a regulamentação específica que disciplina o Pix Automático.

| Situação | Regra aplicável | Fonte |
|---|---|---|
| Recebedor PJ, sem ser instituição autorizada pelo BCB | **Só Pix Automático** | 4.790, art. 2º-A (e Res. BCB 51, art. 2º-A) |
| Recebedor entidade não autorizada pelo BCB | **Só Pix Automático** | Idem |
| Banco do pagador é também o recebedor (mesma instituição) | Débito automático, pela norma própria | 4.790, art. 2º-A, § 1º; Res. BCB 51, art. 2º-A, § 1º |
| Recebedor é instituição autorizada pelo BCB, de outra instituição | **Ver lacuna L15**: a leitura do texto não é unânime | 4.790, art. 2º-A |
| Recebedor pessoa natural | Não se enquadra no caput literalmente; débito automático, pela norma própria | Leitura literal do caput. **A confirmar** |

**Lacuna L15.** A expressão "pessoa jurídica ou entidade não autorizada a funcionar pelo Banco Central do Brasil" admite duas leituras: (a) "não autorizada" qualifica só "entidade", e então toda PJ fica no Pix Automático, inclusive instituições autorizadas; (b) "não autorizada" qualifica as duas, e então instituições autorizadas ficam de fora. Registrada em [divergências e lacunas](divergencias-e-lacunas.md). Até a confirmação com o BCB, não se afirma um lado.

### Adequação dos contratos

| Tipo de conta | Prazo para adequar contratos vigentes | Fonte |
|---|---|---|
| Qualquer tipo, exceto as exceções abaixo | 01/01/2026 | 4.790, art. 2º-A, § 2º (Res. CMN 5.251) |
| Tributos, convênios de serviços públicos e planos de saúde, em **contas de depósito** | 01/01/2027 | Res. CMN 5.278/2025, que dá nova redação ao § 2º |
| Tributos, convênios de serviços públicos e planos de saúde, em **contas pré-pagas** | 01/01/2028 | Res. BCB 631/2026, que dá nova redação ao § 2º do art. 2º-A da Res. BCB 51 |

**Lacuna L16.** Em 01/07/2027, a 4.790 é revogada, e a exceção de contas de depósito passa a estar só no texto da Res. BCB 51 (de 565), cujo prazo era 2028. Não se sabe se o prazo de 01/01/2027 continua valendo para as contas de depósito. Registrada em [divergências e lacunas](divergencias-e-lacunas.md).

**Lacuna L17.** A Res. BCB 565 não menciona o art. 2º-A na redação que entra em vigor em 01/07/2027. Não se sabe se a regra de exclusividade do Pix Automático continua na Res. BCB 51 a partir dessa data. Registrada em [divergências e lacunas](divergencias-e-lacunas.md).

## Regras vigentes até 30/06/2027 (Resolução CMN 4.790)

Válidas para contas de depósito e conta-salário. A pré-paga segue a Res. BCB 51, com o mesmo conteúdo, a partir de 03/03/2026.

### Autorização

| Regra | Fonte |
|---|---|
| Débito em conta exige autorização prévia do titular | Art. 3º, caput |
| A autorização deve ter finalidade específica, discriminar a conta, ser escrita ou eletrônica e ter prazo (pode ser indeterminado) | Art. 3º, § 2º |
| A autorização pode especificar datas dos débitos | Art. 3º, § 3º |
| Mais de uma conta só se a autorização for feita pelo cliente na instituição depositária, com ordem de precedência | Art. 3º, § 4º |
| Pode ser formalizada na depositária ou pela destinatária | Art. 3º, § 1º |
| Crédito (operações de crédito e arrendamento mercantil financeiro): autorização individualizada por contrato, com manifestação sobre limite de crédito e sobre obrigação vencida, inclusive parcial | Art. 4º, I e II |
| Crédito: a opção deve constar de forma destacada no contrato, com livre escolha | Art. 4º, § 2º |
| Vedado débito que gere adiantamento a depositante | Art. 4º, § 1º |

### Autorização pela instituição destinatária

| Regra | Prazo | Fonte |
|---|---|---|
| Comunicação eletrônica entre destinatária e depositária | Com 10 dias de antecedência da data do débito | Art. 5º, I |
| Crédito: a comunicação deve informar a natureza e as opções definidas pelo cliente | — | Art. 5º, II |
| Depositária comunica ao titular e à destinatária o acatamento | 2 dias úteis | Art. 5º, III |

### Cancelamento

| Regra | Prazo | Fonte |
|---|---|---|
| O titular tem direito de cancelar a autorização | — | Art. 6º |
| Cancelamento pode ser pedido na depositária ou pela destinatária | — | Art. 6º, parágrafo único |
| Destinatária encaminha a requisição à depositária | 2 dias úteis do recebimento | Art. 7º, I |
| Comunicação eletrônica, com antecedência mínima para efetivar | 1 dia útil | Art. 7º, II |
| Depositária comunica o acatamento ao titular e à destinatária | 2 dias úteis | Art. 8º |
| Crédito: cancelamento só pelo titular, pela destinatária | — | Art. 9º |
| Crédito: pode ser feito na depositária se o cliente declarar que não reconhece a autorização | — | Art. 9º, parágrafo único |
| Encerrar todas as contas da autorização, sem substituta, equivale a cancelar | — | Art. 10 |

### Controles e informações

| Regra | Fonte |
|---|---|
| Depositária deve confirmar a identidade do titular e a autenticidade da autorização e do cancelamento | Art. 11 |
| Quando a autorização vem pela destinatária, esses controles são dela, inclusive no mesmo conglomerado | Art. 11, parágrafo único |
| Não se aplicam os arts. 5º, 7º e 9º entre instituições do mesmo conglomerado prudencial ou cooperativa | Art. 11-A |
| Depositária informa ao titular, sob consulta: as autorizações vigentes e os débitos dos próximos 2 dias úteis | Art. 12, I e II |
| Para PF, empresário individual, ME e EPP, essas informações vão em extrato ou seção específica | Art. 12, § 2º |
| Guarda dos documentos por 5 anos, a partir do fim da autorização | Art. 13 |

### Redutor de juros em crédito

Em contratos de crédito e arrendamento, pode haver cláusula que dá **redutor na taxa de juros** para quem paga por débito em conta, e **retira** esse redutor se o titular cancelar sem indicar outra autorização. O contrato deve informar as taxas e o CET em cada hipótese. Fonte: art. 14.

## Regras a partir de 01/07/2027 (Resolução BCB 565, que reescreve a Res. BCB 51)

Válidas para contas de depósito, pré-pagas e conta-salário. Na data, a 4.790 deixa de valer.

### Autorização

| Regra | Fonte |
|---|---|
| Débito exige **autorização prévia e expressa** do titular | Res. BCB 51, art. 3º, caput (redação da 565) |
| Pode ser formalizada na depositária ou pela destinatária | Art. 3º, § 1º |
| Mais de uma conta só nos casos de autorização na depositária ou de crédito | Art. 3º, § 4º |
| Crédito: **termo específico**, individualizado por contrato, com data do débito, conta e ordem de precedência, prazo de validade | Art. 4º, I a IV |
| Crédito: manifestações do titular sobre limite de crédito, obrigação vencida e **débito em data diferente**, se o débito não se realizar na data | Art. 4º, V |
| O termo é de livre escolha do titular, inclusive quanto às contas | Art. 4º, § 2º |
| Admite débito em conta não discriminada, por aditamento do termo | Art. 4º, § 3º |
| A opção cobre principal e encargos normais (juros e atualização monetária) | Art. 4º, § 4º |
| Em obrigação vencida: pode haver encargos de inadimplemento (multa e juros de mora) | Art. 4º, § 5º |
| **Vedados débitos simultâneos** em uma ou mais contas, mesmo de valores parciais, na ordem de precedência | Art. 4º, § 6º |
| Vedado débito que gere adiantamento a depositante | Art. 4º, § 1º |

### Recusa pela depositária

| Regra | Prazo | Fonte |
|---|---|---|
| Depositária só pode recusar a autorização com **justificativa fundamentada, clara e objetiva**, comunicada à destinatária | 2 dias úteis do recebimento | Art. 5º, § 3º |

### Cancelamento

| Regra | Fonte |
|---|---|
| Direito de cancelar, **com exceção dos casos previstos na regulamentação vigente** | Art. 6º |
| Cancelamento pode ser feito na depositária ou pela destinatária, observado o art. 9º | Art. 6º, parágrafo único |
| Crédito: cancelamento pelo titular, por meio da destinatária | Art. 9º |
| Depositária comunica o acatamento | 2 dias úteis | Art. 8º |
| Procedimento de cancelamento pela destinatária | — | Art. 7º (texto a conferir na redação consolidada) |

### Informações ao titular

| Regra | Fonte |
|---|---|
| Além das informações do art. 12 atual, para crédito: dados que identifiquem o contrato e a parcela, e o montante a ser lançado, com 2 dias úteis de antecedência, especificando encargos, multas e juros | Art. 12, III |
| Essas informações também vão em **comunicado a cada débito** efetivado | Art. 12, § 3º |
| A destinatária também informa o tomador de crédito | Art. 12, § 4º |

### Custos entre instituições

| Regra | Fonte |
|---|---|
| Ressarcimento entre instituições limitado ao custo **direta e comprovadamente incorrido** | Art. 14-A |
| Esse ressarcimento **não pode ser repassado** ao cliente ou usuário | Art. 14-A, parágrafo único |

## Regras que não mudam

| Regra | Fonte |
|---|---|
| Redutor de juros em contrato de crédito, com exclusão no cancelamento sem substituta | 4.790, art. 14, passa para a Res. BCB 565, art. 13-A |

## Interpretações e cuidados

| Tipo | Tema | Como tratamos |
|---|---|---|
| Interpretação | Recebedor PF: fica fora do art. 2º-A por leitura literal | Tratar como débito automático, com ressalva "a confirmar" |
| Dúvida | Alcance de "PJ ou entidade não autorizada" (L15) | Não afirmar um lado; INDETERMINADO na validação |
| Dúvida | Prazo de contas de depósito depois de 01/07/2027 (L16) | Registrar como lacuna |
| Dúvida | Permanência do art. 2º-A na Res. BCB 51 a partir de 01/07/2027 (L17) | Registrar como lacuna |
| Cuidado | Fontes de imprensa relatam **cobrança em duplicidade** na migração, quando o cliente tem autorização antiga e uma nova no Pix Automático | Não é regra normativa. Usar só como alerta de operação |
| Cuidado | Fontes de imprensa afirmam que a empresa deve interromper o débito antigo ao migrar | Não é regra normativa literal. Usar só como alerta de operação |

## Fontes

- [Resolução CMN 4.790/2020, versão consolidada v5](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/50957/Res_4790_v5_L.pdf) (leitura integral do PDF).
- Textos das demais normas, em [Resolução BCB 51/2020](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=51), [Resolução CMN 5.251](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20CMN&numero=5251), [Resolução BCB 505](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=505), [Resolução CMN 5.278](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20CMN&numero=5278), [Resolução BCB 544](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=544), [Resolução BCB 552](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=552), [Resolução CMN 5.299](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20CMN&numero=5299), [Resolução BCB 565](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=565), [Resolução BCB 631](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=631) e [Resolução BCB 587](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=587), pela API de normativos do BCB, conferidos em 20/12/2026.
- Fontes de imprensa e de bancos citadas em "Cuidados": apenas contexto, não regra.
