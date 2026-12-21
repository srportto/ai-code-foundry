---
name: pix-automatico-regras
description: "Valida se um fluxo, mensagem, prazo, limite, conta ou código de erro do Pix Automático está conforme as regras PXA-* vigentes numa data de referência. Cita a regra, a ADR e a seção da documentação, e dá veredicto CONFORME, NÃO CONFORME ou INDETERMINADO. Use quando perguntarem se algo do Pix Automático pode, deve ou não deve ser feito, se um prazo ou limite está certo, ou se uma regra já vale. Não explica fluxo (use pix-automatico-fluxos) nem compara produtos (use pix-automatico-comparativo)."
license: MIT
metadata:
  author: https://github.com/srportto/srportto
  version: "1.0.0"
  domain: payments
  triggers: pix automático, PXA, regra do pix automático, pode cobrar, prazo de autorização, janela de envio, limite do pix automático, código de erro do pix automático, débito automático, validar operação, conforme, vigência
  role: reviewer
  scope: knowledge
  output-format: verdict
  related-skills: pix-automatico-fluxos, pix-automatico-comparativo, adr-padroes-java
---

# Validação de regras do Pix Automático

Responde se uma operação ou um desenho está conforme as regras `PXA-*`. A fonte é a cópia embutida em
[assets/](assets/), gerada de `docs/` pelo sincronizador. As regras estão nas tabelas das ADRs em
[assets/adrs-pixauto/](assets/adrs-pixauto/README.md). A documentação dos fluxos está em
[assets/documentacao/](assets/documentacao/README.md).

## Quando usar

- Dizer se uma cobrança, autorização, agendamento, cancelamento, devolução ou comunicação está correta.
- Dizer se um caso concreto **pode** usar um produto, como débito automático ou Pix Automático, na data de referência.
- Conferir um prazo, uma janela de envio, um limite de valor ou de quantidade, ou uma regra de conta.
- Dizer se uma regra já vale numa data, ou se vai valer depois.
- Revisar uma tabela de regras ou um checklist de implementação contra o material.

## Quando NÃO usar

- Explicar como um fluxo funciona, com desenho e sequência: use `pix-automatico-fluxos`.
- Comparar Pix Automático, Pix na hora, Pix Agendado e débito automático: use `pix-automatico-comparativo`.
- Revisar código Java ou API REST: use `revisao-de-codigo-java` ou `api-rest-design`.
- Criar ou alterar uma norma ou a documentação: edite em `docs/`, rode o sincronizador e o validador.

## Procedimento

1. **Fixe a data de referência.** Use a data que o usuário der. Se ele não der, use `normas_conferidas_em`
   do README da documentação. Diga a data na resposta. Ver [vigencia-e-atualizacao](references/vigencia-e-atualizacao.md).
2. **Identifique o fluxo e a variante.** Direto, indireto ou Open Finance, e qual dos fluxos 01 a 05 (autorização,
   gestão da autorização, agendamento, gestão do agendamento, efetivação e devolução). Use
   [matriz-validacao](references/matriz-validacao.md).
3. **Selecione as regras candidatas.** Escolha as regras da área do fluxo cuja `Variante` inclui a variante
   (ou `todas`) e cuja `Vigência` cobre a data de referência. Regra com vigência futura não se aplica ainda.
4. **Verifique cada regra** pela coluna `Como detectar`. Ela diz o que procurar. A coluna `Não é violação`
   diz o que parece violação e não é.
5. **Dê o veredicto** com as regras de cada resultado, seguindo a tabela abaixo.
6. **Cite.** Em cada achado: ID da regra, ADR, fonte normativa e a seção da documentação (`Explicação`).

### Veredicto

| Veredicto | Quando |
|---|---|
| **CONFORME** | Nenhuma regra `DEVE`/`NÃO DEVE` aplicável foi violada, e a operação foi conferida contra as candidatas. |
| **NÃO CONFORME** | Uma regra `Crítico` (`DEVE`/`NÃO DEVE`) aplicável e não ajustável foi violada. Diga qual e o trecho. |
| **INDETERMINADO** | A conclusão depende de uma regra `Ajustável: sim` com divergência (`D*`) ou lacuna (`L*`) em aberto, ou falta dado para verificar. |

Regra `Importante` (`DEVERIA`/`NÃO DEVERIA`) violada não muda o veredicto. Aponte como alerta.
Regra `Menor` (`RECOMENDADO`) só entra como observação.

## Regras de citação

- Toda afirmação sobre o Pix Automático leva o ID `PXA-<AREA>-<NN>` e a ADR. Ex.: `PXA-AGD-02 (ADR-PIXAUTO-0005)`.
- Se a regra é `Ajustável: sim`, diga que é uma interpretação ou divergência, e não norma fechada.
- Se a fonte é só NotebookLM, trate como pista. Nunca como norma. Isso não ocorre hoje, mas o validador checa.
- Se a resposta citar um ID que não existe em `assets/adrs-pixauto/`, pare e diga que não encontrou a regra.
- Não invente artigo, prazo ou código que não esteja na documentação.

## Gotchas

- **Data de referência não é a data de hoje.** Uma regra com `a partir de 2027-07-01` não vale em 2026-12-20.
- **Débito automático e Pix Automático não são alternativas livres** para recebedor PJ ou entidade não autorizada
  (art. 2º-A, desde 13/10/2025). A abrangência é a lacuna L15, e fica `INDETERMINADO`.
- **Conta-salário:** até 30/06/2027, o PSP do pagador não deve autorizar débito (recusa com SA01,
  `PXA-CTA-02`). A partir de 01/07/2027, a conta-salário só pode pagar por Pix Automático e não deve receber
  outros Pix, exceto Tesouro Nacional e devoluções (`PXA-CTA-03`, Res. BCB 587).
- **Tributos, convênios e planos de saúde** em conta de depósito: prazo de 01/01/2027 para adequar contratos.
  O que vale depois de 01/07/2027 é a lacuna L16.
- **Cancelamento de NTAG pelo cliente** (D2): a IN 513 (art. 8º, I) manda cancelar até 23h59 da véspera, e o
  Manual de Padrões 2.11.0 (Anexo IV, 3.3.7) proíbe. Fica `INDETERMINADO` (`PXA-GAG-03`, `Ajustável: sim`).
- **Código de erro** pode mudar de sentido. Ver a seção "Códigos que mudam de sentido" de `codigos-de-erro.md`.
- **Não some regra de outra variante.** Regra `Variante: direto` não vale para o Open Finance.

## Guia de references

- [matriz-validacao](references/matriz-validacao.md): quando ler, para mapear fluxo × variante → ADR, regras e seções.
- [vigencia-e-atualizacao](references/vigencia-e-atualizacao.md): quando ler, para aplicar a data de referência, a
  agenda de vigência e o que fazer quando sai norma nova.

## Entradas e saídas

- **Entrada:** a operação, a mensagem, o trecho de código ou o desenho a conferir; a data de referência, se houver;
  a variante, se não for óbvia.
- **Saída:** veredicto, data de referência, variante, regras candidatas com resultado, achados com citação e
  as lacunas que impediram uma conclusão.

## Validação

Depois de mudar esta skill ou a cópia embutida, rode `python scripts/sincronizar_pixauto.py` e
`python scripts/validar.py`. Os casos de teste estão em [evals/evals.json](evals/evals.json).
