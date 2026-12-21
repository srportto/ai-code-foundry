# Evidências dos evals das skills Pix Automático

Data de referência: 2026-12-20.

## Escopo

Casos de `skills/*/evals/evals.json` das três skills Pix Automático. Gatilho e saída são verificados em separado.

- **Gatilho:** decidido pela leitura da `description` de cada skill contra cada prompt. Não houve roteamento real no Devin CLI.
- **Saída:** cada expectativa foi conferida contra a documentação. As respostas e a conferência estão em `respostas-evals.md`.

## Gatilhos

| Skill | should_trigger | should_not_trigger | Resultado |
|---|---|---|---|
| pix-automatico-regras | 4/4 pela descrição | 4/4 não disparam | Passou com ressalva |
| pix-automatico-fluxos | 4/4 pela descrição | 4/4 não disparam | Passou |
| pix-automatico-comparativo | 4/4 pela descrição | 4/4 não disparam | Passou com ressalva |

Sobreposição encontrada: perguntas de "pode / ainda vale" para um caso concreto cabiam nas duas skills.
**Resolvida:** `pix-automatico-regras` responde "pode neste caso"; `pix-automatico-comparativo` responde só diferenças
e encaminha casos concretos para regras. Os casos de gatilho foram atualizados nos dois `evals.json`.
Não foi rerodado o roteamento real, só a análise das descrições.

## Saída (fatos verificados na fonte; resposta da skill não executada)

| Skill | Caso | Fato da expectativa | Fonte | Situação |
|---|---|---|---|---|
| regras 1 | janela 9h | PXA-EFT-01: janelas 0h–8h e 18h–21h | ADR-PIXAUTO-0007 | Fato verificado; saída não executada |
| regras 2 | conta-salário hoje | CTA-02 (SA01 até 30/06/2027) e CTA-03 (a partir de 01/07/2027) | ADR-PIXAUTO-0009 | Fato verificado; saída não executada |
| regras 3 | NTAG cancelada | GAG-03, D2, INDETERMINADO | ADR-PIXAUTO-0006 | Fato verificado; saída não executada |
| regras 4 | PJ com débito | DEB-01, art. 2º-A, 13/10/2025 | ADR-PIXAUTO-0011 | Fato verificado; saída não executada |
| regras 5 | cartão | fora do material | — | Saída não executada |
| regras 6 | SA01 em novembro/2026 | CTA-02, recusa é o esperado | ADR-PIXAUTO-0009 | Fato verificado; saída não executada |
| fluxos 1 | desenho de agendamento direto | 5 flowcharts e 3 sequências em 03-agendamento/direto.md | arquivo | Estrutura verificada; saída não executada |
| fluxos 2 | NTAG e RIFL | AGD-05 e AGD-07; retry 12h no Open Finance | ADR-0005, tabela de 03 | Fato verificado; saída não executada |
| fluxos 3 | E2E no Open Finance | PSI gera E2E, sem txid | 03-agendamento/direto.md, seção 10 | Corrigido nesta rodada (ver abaixo); saída não executada |
| fluxos 4 | dinheiro no SPI | tabela de cenários | 00-referencias/variantes.md | Saída não executada |
| fluxos 5 | devolução | 5 mermaid e legenda | 05-efetivacao/devolucao-e-med.md | Estrutura verificada; saída não executada |
| fluxos 6 | janela de envio | direciona para regras | — | Saída não executada |
| comparativo 1–5 | diferenças e PJ | desde 13/10/2025; janelas 0h–8h e 18h–21h | 00-referencias/variantes.md | Fatos verificados; saída não executada |

## Corrigido nesta rodada

- `pix-automatico-fluxos` eval 3: a expectativa de E2E e txid apontava para `01-autorizacao/open-finance.md`, que não
  contém nenhum dos dois termos. O dado está em `03-agendamento/open-finance.md` e na seção 10 de
  `03-agendamento/direto.md`. O prompt passou a perguntar sobre agendamento, que é o tema certo.

## Pendente

1. Avaliação independente das respostas: quem escreveu as respostas também as conferiu.
2. Rodar o roteamento real no Devin CLI para confirmar os gatilhos.
3. Incluir no `SKILL.md` de fluxos a legenda obrigatória em lista, que falhou nos casos fluxos 1 e 5.
