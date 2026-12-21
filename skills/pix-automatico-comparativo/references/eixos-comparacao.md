# Eixos de comparação

Quando ler: antes de montar a tabela de comparação, para escolher os eixos e a ordem.

Os valores ficam nos documentos. Esta lista só diz **o que comparar e onde está a fonte**. Se a
resposta divergir do documento, o documento vale.

Os caminhos são relativos a esta pasta e apontam para `../../pix-automatico-regras/assets/documentacao/`.

## Sumário

- Como montar a comparação
- Eixos, na ordem
- Eixos fora da tabela principal

## Como montar a comparação

1. Escolha os eixos que respondem à pergunta. Não copie a tabela inteira sem necessidade.
2. Para cada eixo, use a fonte indicada abaixo.
3. Use "—" quando o tema não se aplica, e diga por quê, como no material.
4. Acrescente a data de referência, se a resposta depender de vigência.

## Eixos, na ordem

Os eixos vêm da tabela "Comparação com o Pix comum" de [variantes.md](../../pix-automatico-regras/assets/documentacao/00-referencias/variantes.md).

| # | Eixo | Pergunta que responde | Fonte |
|---|---|---|---|
| 1 | Quem começa cada pagamento | Quem dispara a cobrança? | `variantes.md` |
| 2 | Quando o cliente confirma | O cliente confirma uma vez ou a cada pagamento? | `variantes.md` |
| 3 | Mensagens antes do pagamento | Há troca de mensagens antes de pagar? | `variantes.md` e `debito-automatico.md` |
| 4 | Usa chave Pix | Aceita chave Pix ou QR Code? | `variantes.md` |
| 5 | Quem recebe | Só empresa, ou qualquer pessoa? | `variantes.md` e `debito-automatico.md` (art. 2º-A) |
| 6 | Janelas de envio | Há horário para enviar? | `variantes.md` e `prazos.md` |
| 7 | Falta de limite na primeira janela | O que acontece se não há limite? | `variantes.md` |
| 8 | Nova tentativa após o vencimento | Há nova tentativa, e em que condição? | `variantes.md` e `debito-automatico.md` |
| 9 | Data que não existe no mês | Como o ciclo trata dia 31 ou 29 de fevereiro? | `variantes.md` |
| 10 | `formaDeIniciacao` | Qual código de iniciação vale? | `variantes.md` e `mensagens-e-campos.md` |
| 11 | `tipoPrioridadePagamento` | Qual prioridade? | `variantes.md` |
| 12 | Convênio entre os bancos | Há convênio entre os bancos? | `variantes.md` e `debito-automatico.md` |
| 13 | Quem autoriza e onde | Onde o cliente autoriza? | `variantes.md` e `02-gestao-autorizacao/README.md` |
| 14 | Cancelamento | Quem cancela e em quantos dias? | `variantes.md` e `debito-automatico.md` |
| 15 | Base normativa | Qual norma rege o produto? | `variantes.md` |
| 16 | Vigência | Desde quando vale, e até quando? | `variantes.md` e `debito-automatico.md` (linha do tempo) |

## Eixos fora da tabela principal

Para perguntas mais específicas, use estas fontes:

| Pergunta | Fonte |
|---|---|
| Qual é o ciclo de agendamento em cada variante? | `03-agendamento/direto.md`, seção 10 |
| Quem pode usar débito automático, e quando? | `debito-automatico.md`, seções "Regra de convivência" e "Linha do tempo" |
| O que muda em 01/07/2027 para o débito automático? | `debito-automatico.md`, seção "Regras a partir de 01/07/2027" |
| Quais contas servem para cada produto? | `tipos-de-conta.md` |
| Quais limites de valor e de quantidade? | `limites.md` |

## Cuidados

- Débito automático: a comparação usa a Res. CMN 4.790 e a Res. BCB 51, que valem até 30/06/2027. Depois disso,
  a Res. BCB 565 reescreve a Res. BCB 51. Diga qual data foi usada.
- Lacunas abertas (L15 sobre o alcance do art. 2º-A, L16 e L17 sobre o prazo após 01/07/2027) entram como "em aberto",
  e nunca como fato.
