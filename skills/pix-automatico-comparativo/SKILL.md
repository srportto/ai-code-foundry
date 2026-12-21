---
name: pix-automatico-comparativo
description: "Explica as diferenças entre Pix Automático, Pix na hora, Pix Agendado (Pix comum) e débito automático, em eixos como quem inicia, quando o cliente confirma, mensagens, janelas de envio, nova tentativa, base normativa e vigência. Use quando perguntarem qual a diferença entre eles, qual deles usar para uma cobrança recorrente, ou se um produto substitui o outro em termos gerais. Se a pergunta for se um caso concreto pode usar um produto (ex.: se uma empresa PJ pode usar débito automático), é validação: use pix-automatico-regras. Não explica o fluxo passo a passo (use pix-automatico-fluxos)."
license: MIT
metadata:
  author: https://github.com/srportto/srportto
  version: "1.0.0"
  domain: payments
  triggers: diferença entre pix automático e débito automático, pix automático ou pix agendado, pix na hora, pix padrão, qual usar para cobrança recorrente, comparação de pix
  role: explainer
  scope: knowledge
  output-format: comparison-table
  related-skills: pix-automatico-regras, pix-automatico-fluxos
---

# Comparação: Pix Automático, Pix na hora, Pix Agendado e débito automático

Compara os quatro produtos eixo a eixo. A fonte é a cópia embutida em
[../pix-automatico-regras/assets/documentacao/](../pix-automatico-regras/assets/documentacao/README.md).
Os eixos e a ordem estão em [eixos-comparacao](references/eixos-comparacao.md).

## Quando usar

- Dizer a diferença entre dois ou mais produtos.
- Escolher um produto para um tipo de cobrança recorrente, em termos gerais.
- Explicar, em termos gerais, a regra de convivência entre débito automático e Pix Automático (art. 2º-A).

## Quando NÃO usar

- Dizer se uma operação está conforme a regra: use `pix-automatico-regras`.
- Explicar o fluxo passo a passo, com desenho: use `pix-automatico-fluxos`.
- Recomendar um produto sem o caso concreto. Pergunte o caso antes.
- Dizer se um caso concreto **pode** usar débito automático ou Pix Automático. Isso é validação: encaminhe para `pix-automatico-regras`.

## Procedimento

1. **Identifique quem paga e quem inicia.** Essa pergunta separa os produtos: no Pix na hora e no Pix Agendado, é o
   cliente. No Pix Automático e no débito automático, é a empresa, com base na autorização.
2. **Compare pelos eixos** de [eixos-comparacao](references/eixos-comparacao.md). Use a tabela principal de
   [variantes.md](../pix-automatico-regras/assets/documentacao/00-referencias/variantes.md) (seção "Comparação com o Pix comum").
3. **Se o caso envolve débito automático**, leia [debito-automatico](../pix-automatico-regras/assets/documentacao/00-referencias/debito-automatico.md)
   antes de responder. A regra de convivência (art. 2º-A) define quando ele ainda pode ser usado.
4. **Se o caso envolve agendamento**, a seção 10 de `03-agendamento/direto.md` compara as variantes entre si.
5. **Diga a data.** Parte da comparação muda em 01/01/2027, 01/02/2027, 01/07/2027 e 01/01/2028. Diga qual data
   está sendo considerada.

## Regras de resposta

- Tabela com os eixos relevantes para a pergunta, não todos.
- Marque em "—" o que não se aplica, e diga por que, como no material.
- Se a resposta depender de uma lacuna (ex.: L15 sobre o alcance do art. 2º-A), diga que está em aberto e cite a lacuna.
- Não recomende um produto como se fosse regra. A escolha é do negócio, dentro do que a norma permite.

## Gotchas

- **Débito automático e Pix Automático não são alternativas livres** para recebedor PJ ou entidade não autorizada
  pelo BCB, desde 13/10/2025 (art. 2º-A da Res. CMN 4.790). Para esses casos, só o Pix Automático vale.
- **Débito automático tem data de revogação.** A Res. CMN 4.790 é revogada em 01/07/2027. A partir daí, a Res. BCB 565 reescreve a Res. BCB 51, com autorização prévia e expressa.
- **Pix Agendado não é Pix Automático.** No Pix Agendado, o cliente agenda cada pagamento. No Pix Automático, a
  empresa inicia cada cobrança com base na autorização que o cliente deu uma vez.
- **Janelas de envio** (0h às 8h e 18h às 21h) valem para o Pix Automático e para o Pix Agendado. O Pix na hora
  não tem janela, porque é enviado na hora. O débito automático não tem janela definida nas normas.
- **Data que não existe no mês** tem regra diferente em cada produto. No Pix Automático, o ciclo começa no dia
  existente anterior. No Pix Agendado, o pagamento sai no primeiro dia do mês seguinte.

## Guia de references

- [eixos-comparacao](references/eixos-comparacao.md): quando ler, para escolher os eixos e a ordem da resposta.

## Validação

Casos de teste em [evals/evals.json](evals/evals.json). Depois de mudar esta skill, rode `python scripts/validar.py`.
