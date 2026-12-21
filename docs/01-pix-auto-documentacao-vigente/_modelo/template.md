---
fluxo: nome-do-fluxo              # autorizacao | gestao-autorizacao | agendamento | gestao-agendamento | efetivacao
variante: direto                  # direto | indireto | open-finance
subfluxos: []                     # exemplo: [AGND, RIFL, NTAG]
normas_conferidas_em: AAAA-MM-DD
catalogo_spi: 5.13.2
revisar_ate: AAAA-MM-DD
---

# Fluxo: variante

<!--
Como usar este modelo:
1. Mantenha as 17 seções, com estes títulos e nesta ordem.
2. Seção sem conteúdo: "Não se aplica: <motivo>", em uma linha.
3. No indireto e no Open Finance, onde nada muda: "Igual ao direto", com link para a seção.
4. Subfluxos viram subtítulos dentro de cada seção.
5. Cite a fonte de cada regra. Dedução nossa ou fonte não oficial vai para a seção 15.
6. Regra usada por mais de um fluxo fica em 00-referencias. Aqui entra só o que o fluxo usa, com link.
7. Apague estes comentários no documento final.
-->

## 1. Fluxo e variante

<!-- O que o fluxo faz, quem começa e quando termina. Até 5 linhas. Depois, os subfluxos, se houver. -->

## 2. Desenho

### Visão macro

<!--
Sempre o primeiro desenho, e aberto: o flowchart do cenário pag-e-dev_liquidantes-diferentes da variante (bloco Mermaid).
Antes dele, diga em uma ou duas frases onde este fluxo acontece no desenho.
Os demais cenários estão em "Cenários de participantes".
-->

### Caminho das mensagens

<!-- Bloco sequenceDiagram da variante. Diga qual faixa é a deste fluxo.
O desenho sempre mostra o cancelamento e a atualização, pela empresa e pelo cliente. Se um lado não pode fazer algo, o desenho diz isso e mostra a alternativa. -->

### Cenários de participantes

<!--
Todos os cenários da variante, inclusive os impossíveis (um flowchart por cenário).
Primeiro a tabela, com link para cada cenário. Depois, um subtítulo por aba, com uma ou duas frases e o desenho em um bloco que abre com clique.
Na efetivação, os cenários vêm logo depois da visão macro, antes do caminho das mensagens e ficam abertos, porque mostram o próprio fluxo.
-->

| Cenário | Existe? | Como fica este fluxo |
|---|---|---|

#### Cenário 1: nome

<details>
<summary>Ver o desenho</summary>

<!-- Bloco mermaid (flowchart) aqui, com uma linha em branco antes e depois. -->

</details>

## 3. Diagrama de sequência

<!-- Mermaid (sequenceDiagram). Um por subfluxo, se a troca de mensagens mudar. -->

## 4. Regras de tempo

| Evento | Prazo | Quem cumpre | Se estourar | Fonte |
|---|---|---|---|---|

## 5. Comunicações ao cliente

| Evento | Quem avisa | Quando | Conteúdo mínimo | Pode desligar? | Fonte |
|---|---|---|---|---|---|

## 6. Comunicações com o SPI ou fluxo interno

| Ordem | Mensagem ou chamada | De | Para | Canal | Resposta esperada |
|---|---|---|---|---|---|

<!-- Diga também o que muda quando os dois clientes são do mesmo PSP. -->

## 7. Validações

| Validação | Quem faz | Código se falhar |
|---|---|---|

## 8. Preenchimento dos campos

| Campo | Obrigatório? | Regra | Exemplo | Armadilha |
|---|---|---|---|---|

## 9. Tipos de conta

## 10. Diferenças: direto, indireto, Open Finance e Pix comum

| Tema | Direto | Indireto | Open Finance | Pix comum |
|---|---|---|---|---|

## 11. Limites

## 12. Erros e novas tentativas

| Código | Significado | Recusa a cobrança ou só a tentativa? | Tentar no mesmo dia? | Como |
|---|---|---|---|---|

## 13. Situação final

<!-- Sucesso, falha e cancelamento: como fica cada parte. -->

## 14. Experiência nos canais

<!-- Canais do cliente: o que o BCB exige. Canais internos: "a definir pelo PSP". -->

## 15. Interpretações e dúvidas em aberto

| Tipo | Tema | Como tratamos |
|---|---|---|

<!-- Tipos: interpretação, dúvida, a confirmar. -->

## 16. Fontes

## 17. Como manter este documento atualizado

Este documento não se atualiza sozinho. A data da última conferência está no topo, em `normas_conferidas_em`.

O passo a passo para um novo book, uma nova norma ou manual e mudanças nos desenhos está em [como atualizar a documentação](../00-referencias/como-atualizar.md). Abaixo fica só o que é próprio deste documento.

### Mudanças já anunciadas

| Data | O que muda | O que rever aqui |
|---|---|---|

### O que rever, conforme a fonte que mudou

<!-- Na linha do book, liste as mensagens deste fluxo. -->

| Fonte | Versão usada aqui | Seções | Referências comuns |
|---|---|---|---|
