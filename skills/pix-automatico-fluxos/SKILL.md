---
name: pix-automatico-fluxos
description: "Explica os fluxos do Pix Automático (autorização, gestão da autorização, agendamento, gestão do agendamento, efetivação e devolução) nas variantes direto, indireto e Open Finance, com diagrama de cenários em Mermaid (flowchart) e diagrama de sequência entre PSPs, ICOM e SPI. Use quando perguntarem como o fluxo funciona, quem fala com quem, em que ordem as mensagens passam, o que acontece num cenário ou o que significa um subfluxo (AGND, NTAG, RIFL). Não valida regra (use pix-automatico-regras) nem compara produtos (use pix-automatico-comparativo)."
license: MIT
metadata:
  author: https://github.com/srportto/srportto
  version: "1.0.0"
  domain: payments
  triggers: fluxo do pix automático, como funciona a autorização, diagrama de sequência, quem manda a mensagem, pain.009, pain.013, camt.055, AGND, NTAG, RIFL, open finance pix automático, liquidante, PSI, desenho do fluxo
  role: explainer
  scope: knowledge
  output-format: diagram-and-text
  related-skills: pix-automatico-regras, pix-automatico-comparativo
---

# Explicação dos fluxos do Pix Automático

Explica o que acontece em cada fluxo, com o desenho e a sequência de mensagens. O conteúdo vem da cópia
embutida em [../pix-automatico-regras/assets/documentacao/](../pix-automatico-regras/assets/documentacao/README.md),
que é gerada de `docs/01-pix-auto-documentacao-vigente`. Não escreva um fluxo de memória.

## Quando usar

- Explicar um fluxo de ponta a ponta, ou uma etapa dele, com desenho.
- Mostrar a sequência de mensagens entre cliente, empresa, PSPs, liquidante, ICOM e SPI.
- Dizer o que acontece num cenário (ex.: PSPs diferentes, mesmo liquidante) ou o que é um subfluxo.
- Montar uma apresentação ou um roteiro de teste a partir do fluxo.

## Quando NÃO usar

- Dizer se uma operação está conforme: use `pix-automatico-regras`.
- Comparar Pix Automático, Pix na hora, Pix Agendado e débito automático: use `pix-automatico-comparativo`.
- Explicar um código de erro isolado: a resposta sai de `00-referencias/codigos-de-erro.md`, mas o veredicto
  sobre a regra é do `pix-automatico-regras`.

## Procedimento

1. **Localize o fluxo e a variante.** Use [mapa-fluxos](references/mapa-fluxos.md). Ele liga a pergunta ao documento
   e às seções 1, 2, 3, 6 e 13.
2. **Leia a seção 2 (Desenho) e a seção 3 (Diagrama de sequência)** do documento. Copie o diagrama de lá quando
   for pedido um desenho, e não invente um.
3. **Entregue a legenda junto do desenho (obrigatório).** Todo desenho vai com a legenda em lista logo abaixo dele, com
   os passos numerados e as fontes. Resposta com desenho e sem legenda está **incompleta**; não a entregue assim.
4. **Explique em texto** o que o diagrama mostra: as etapas, quem decide cada uma e o resultado (seção 13).
5. **Use o glossário** para os termos, os códigos e os subfluxos. Ver [glossario](references/glossario.md).
6. **Diga o limite.** Se o fluxo tem interpretação em aberto (seção 15 do documento), diga que a etapa está em aberto
   e cite o ID da divergência ou lacuna (D* ou L*), sem decidir por conta própria.

## Formato dos desenhos

Regra obrigatória: **todo desenho tem legenda**, e a legenda vem logo abaixo do bloco Mermaid. Modelo:

```markdown
```mermaid
sequenceDiagram
    ...
```

**Legenda do desenho**

1. Empresa cobra; PSP recebedor confere com a recorrência.
2. PSP recebedor envia a `pain.013` pela ICOM.
3. PSP pagador responde com `pain.014`, aceita (`ACSP`) ou recusa (`RJCT`).

Fonte: `03-agendamento/direto.md`, seção 3.
```

- Cenários e caminhos de decisão: `flowchart LR`, como nos documentos.
- Ordem das mensagens entre atores: `sequenceDiagram`.
- Use o desenho **específico do tema** da pergunta. A primeira figura da seção 2 costuma ser a visão macro. Se for
  só ela, diga isso na resposta, em vez de apresentá-la como o desenho do fluxo.
- Não use ASCII art. Se o usuário pedir imagem, entregue o código Mermaid e diga como renderizar.
- Renderize e confira a sintaxe antes de entregar um desenho novo. Desenho que não compila não serve.

## Gotchas

- **Variante muda o canal, não o objetivo.** No direto, o PSP fala com a ICOM. No indireto, o liquidante fala em
  nome do PSP. No Open Finance, o PSI chama a API e não guarda o dinheiro.
- **Open Finance não usa `txid`.** Ele é gerado pelo PSI. Ver a seção 10 de `03-agendamento/direto.md`, que compara as quatro situações.
- **Cobrança, nova tentativa e reenvio são coisas diferentes.** AGND é a cobrança na data agendada, NTAG é a nova tentativa em outra data
  (em até 7 dias) e RIFL é o reenvio no mesmo dia (até as 21h).
- **Um desenho por cenário.** Os cenários de agendamento e de efetivação têm desenho próprio. Não misture dois cenários
  num só diagrama.
- **Não afirme quem recebe o dinheiro sem o cenário.** Só a efetivação move dinheiro, e o caminho depende de os PSPs
  terem o mesmo liquidante (ver `00-referencias/variantes.md`).

## Guia de references

- [mapa-fluxos](references/mapa-fluxos.md): quando ler, para escolher o documento e as seções de cada pergunta.
- [glossario](references/glossario.md): quando ler, para termos, códigos de mensagem e subfluxos.

## Validação

Casos de teste em [evals/evals.json](evals/evals.json). Depois de mudar esta skill, rode
`python scripts/validar.py`.
