---
documento: Requisitos Mínimos para a Experiência do Usuário
versao_vigente: "7.3"
data_da_versao: 2025-12
proxima_versao: "7.4, em vigor a partir de 2027-03-01"
verificado_em: 2026-12-20T09:45:28-03:00
fonte: https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/IV_RequisitosMinimosparaExperienciadoUsuario.pdf
leitura: requisitos de todos os capítulos da versão 7.3, sem conferir as imagens de tela; da versão 7.4, só o histórico de alterações
---

# Requisitos Mínimos para a Experiência do Usuário

Define o que o app de cada participante deve mostrar, permitir e avisar no Pix.

- **Vigente:** [versão 7.3](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/IV_RequisitosMinimosparaExperienciadoUsuario.pdf) (164 páginas)
- **Futura:** [versão 7.4](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/Regulamento_Pix/versoes_futuras/IV_RequisitosMinimosparaExperienciadoUsuario-versao7-4.pdf), a partir de **01/03/2027**
- **Cópia local da versão vigente:** PDF (`docs/00-normas-gerais-vigentes/04-requisitos-minimos-para-a-experiencia-do-usuario/IV_RequisitosMinimosparaExperienciadoUsuario.pdf`)

As telas do manual são só exemplos. O que obriga é o texto dos itens.

# Regras gerais

- O Pix fica na tela de login ou na primeira após o login, com destaque igual ou maior que o de outros pagamentos.
- Devem ser oferecidos: chave, QR Code, Pix Copia e Cola e dados bancários.
- Os nomes são fixos: Pix, Chave, Minhas chaves, Portabilidade, Reivindicar, Chave aleatória, Pix Copia e Cola, Meus Limites Pix, Pix Saque, Pix Troco, Pix Agendado e Pix Automático.
- O Pix não pode exigir mais etapas de segurança que outros meios de pagamento.
- Se a transação for retida para análise de fraude, o pagador é avisado e pode cancelar.
- O ambiente Pix tem atalho para o atendimento e para o autoatendimento do MED.

## O que mostrar antes de confirmar

| Dado | Regra |
|---|---|
| Nome do recebedor | Se for CNPJ, o nome fantasia. Sem ele, a razão social |
| CPF e CNPJ | CPF sempre mascarado. CNPJ completo |
| Valor | Só pode ser mudado se a cobrança permitir |
| Uso de crédito | Avisar o valor e a linha de crédito |
| Agência e conta do recebedor | **Nunca mostrar** |
| Nome do PSP do recebedor | Opcional |

## Mensagens de erro

Devem dizer que a transação **não foi feita** e **por quê**:

- chave com formato errado, inexistente ou bloqueada;
- recebedor com restrição por suspeita de fraude;
- falha de comunicação;
- QR Code inválido, expirado ou vencido;
- falta de saldo;
- conta do recebedor inexistente ou indisponível;
- erro de processamento ou tempo esgotado. Neste caso, deve ficar claro que a falha é do participante.

## Comprovante

Deve ter nome, CPF ou CNPJ e PSP das duas partes, valor, data e hora de Brasília e o ID da transação (`EndToEndId`). Se houver iniciador, o nome dele também aparece.

O campo "Descrição" corresponde a `informacoesEntreUsuarios` e é exibido como texto puro, sem HTML nem links.

# QR Code

| | Estático | Dinâmico |
|---|---|---|
| Valor | Fixo, se vier preenchido | Conforme a cobrança |
| Campo "Descrição" para o pagador | Não oferecer | Não oferecer |
| Resposta à "Solicitação ao Pagador" | Não há | Oferecer, se vier preenchida |
| Mostrar ou salvar a chave | Vedado, se houver `txid` | Vedado |

- Na cobrança com vencimento, mostre vencimento, data pretendida, juros, multa, descontos e valor final.
- O Pix Copia e Cola fica na **primeira tela** do ambiente Pix.

# Extrato e devolução

- O extrato identifica o Pix, o Pix Agendado e o Pix Automático.
- O **pagamento imediato das Jornadas 3 e 4** aparece como Pix comum, **não** como Pix Automático.
- Devoluções pelo MED são identificadas como tal. Se o dinheiro veio de outra conta, o nome do remetente não aparece.
- O usuário pode devolver, total ou parcialmente, qualquer recebimento dos últimos **90 dias**.
- Em bloqueio cautelar, só a devolução **total** é permitida. Bloqueio, liberação e devolução são avisados na hora.

# Minhas Chaves

- O usuário registra, exclui, faz portabilidade e gerencia os quatro tipos de chave.
- No registro, ele é avisado de que outros verão seus dados ao usar a chave.
- Pedido de exclusão pode ser feito a qualquer hora.
- O PSP doador avisa imediatamente sobre portabilidade ou reivindicação. O aviso informa a chave e o prazo.

# Meus Limites

| Tema | Regra |
|---|---|
| Limites separados | Pessoas, empresas, Saque e Troco, Agendado e Automático |
| Redução | Imediata |
| Aumento | Entre 24 e 48 horas |
| **Aumento no Pix Automático** | **Em até 8 horas** |
| Teto de Saque e Troco | R$ 3.000 de dia e R$ 1.000 à noite |
| Limite próprio por conta ou por beneficiário | Pelo menos um dos dois deve existir. Cadastro em 24 a 48 horas |
| Início do período noturno | 20h, com opção de 22h |

As regras de valor estão na [IN BCB 512](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Instru%C3%A7%C3%A3o%20Normativa%20BCB&numero=512), que prevalece em caso de dúvida.

# Pix Agendado

- Aceita dias não úteis e, no mínimo, recorrência semanal e mensal.
- O comprovante traz "Agendamento Pix" e ícone de calendário, para não ser confundido com pagamento.
- O PSP confere o limite ao agendar.
- O usuário pode cancelar um agendamento ou todos os da recorrência.
- Sem saldo na primeira janela, o pagador é avisado do horário da nova tentativa no mesmo dia.
- Se a chave mudou de titular ou deixou de existir, o Pix não é feito e o pagador é avisado.

# Pix Saque e Pix Troco

- No primeiro acesso, explique as regras, as gratuidades e que o estabelecimento **não pode cobrar tarifa**.
- A tela deixa claro se é Saque ou Troco, com valores separados da compra e do troco.
- A busca por pontos de atendimento é opcional. Se existir, não pode omitir nenhum agente.

# Pix Automático

## Menu

Leitura de QR Code, autorizações pendentes, autorizações ativas, pagamentos agendados, histórico e "Saiba mais". Limite e configuração em lote são opcionais neste menu.

## Autorização

| Jornada | Exigência |
|---|---|
| 1 | Avisar logo que o pedido chega e de novo no dia em que expira. O usuário pode recusar, dizendo se não reconhece o recebedor ou se não tem interesse |
| 2 | Ler o QR Code pelo menu do Pix Automático, pelo leitor comum ou por Copia e Cola |
| 3 | Destacar o pagamento imediato e seu valor. Exigir marcação de que o usuário sabe que autoriza pagamentos futuros |
| 4 | Oferecer o Pix Automático ao fim do pagamento. Erro só na recorrência não impede o pagamento |

**Antes de confirmar, mostre:** recebedor, devedor, objeto, identificador do contrato, primeiro pagamento, periodicidade, prazo, valor (se fixo) e a regra de tentativas após o vencimento, com aviso de juros e multa.

**Se o primeiro pagamento da Jornada 3 falhar,** a autorização não segue. Se ele der certo e a autorização falhar, mostre o comprovante e oriente a procurar o recebedor.

## Parâmetros da autorização

| Parâmetro | Padrão inicial |
|---|---|
| Valor máximo, só para valor variável | Desligado |
| Aviso de agendamento | Ligado |
| Uso de linha de crédito, se ofertada | Ligado |

- Se o recebedor definiu um piso para o valor máximo, só aceite valores a partir dele.
- A mudança do valor máximo vale só para agendamentos futuros.
- O valor máximo não se aplica ao pagamento imediato da Jornada 3.

## Cancelamento

- **Um pagamento:** até 23h59 da véspera.
- **A autorização:** a qualquer momento. Os agendamentos caem, exceto os do mesmo dia.

## Avisos obrigatórios ao pagador

| Evento | Conteúdo ou momento |
|---|---|
| Agendamento feito | Logo após, se o aviso estiver ligado |
| Valor diferente do fixo ou acima do máximo | O débito não foi agendado |
| Falta de saldo | Após a primeira janela, com o horário da última tentativa |
| Falta de limite | Após a primeira janela, com a opção de pedir aumento |
| Novas tentativas nos próximos dias | Se a autorização permitir |
| Falha definitiva | Pagar por outro meio |
| Falha operacional | Só se ocorrer na última tentativa |
| Pagamento feito | Data, valor e recebedor. Entre 0h e 6h, de preferência depois das 6h |
| Recebedor cancelou um agendamento ou a recorrência | Data e valor, ou débitos afetados |
| Autorização que ficou em processamento | O resultado final |

## Histórico

Mostra autorizações pendentes, ativas, expiradas, canceladas e em processamento. Nas canceladas, informa **quem cancelou**. Inclui as autorizações feitas por iniciador.

# Autoatendimento do MED

```mermaid
flowchart TD
    A[Usuário escolhe a transação no extrato] --> B{Até 80 dias?}
    B -- Não --> C[Informa que não é possível]
    B -- Sim --> D{Qual o motivo?}
    D -- Golpe, fraude ou crime --> E[Registra e abre a recuperação de valores na hora]
    D -- Erro no Pix Automático --> F[Registra, avalia e devolve em até 24 horas, se confirmado]
    D -- Fora do MED --> G[Orienta a procurar o recebedor]
    E --> H[Informa protocolo, prazo e que depende de saldo]
```

- **Não são cobertos:** desacordo comercial, envio para a pessoa errada, arrependimento, Pix Saque e Pix Troco.
- As opções de motivo devem cobrir todas as causas do [Manual do DICT](../10-manual-operacional-do-dict/README.md).
- Se o motivo for "outros", o relato é obrigatório. Nos demais casos, é pedido só **depois** de abrir a recuperação.
- O usuário acompanha e cancela contestações, mesmo as abertas por outro canal.
- Após 90 dias sem devolução total, avise que não haverá mais devoluções.

## Avisos do MED

| Quem | Quando | Cuidado |
|---|---|---|
| Recebedor, em qualquer camada | Bloqueio, liberação e devolução | Citar a transação ligada à notificação que ele recebeu |
| Pagador | Crédito da devolução | Se veio de outra conta, **não** mostrar o nome do remetente |

# Outros capítulos

- **Iniciadores de pagamento (PSI):** seguem as mesmas mensagens, dados e nomes. Se ofertarem Pix Agendado ou Automático, cumprem os capítulos deles.
- **Lista de contatos:** a integração exige consentimento prévio.
- **Acessibilidade:** recomenda vídeos em Libras com legenda, áreas de toque maiores e descrição dos elementos da tela.
- **Anexo I:** lista os itens cujas telas são enviadas ao BCB na verificação de aderência. Os demais itens também são obrigatórios.

# O que muda na versão 7.4, em 01/03/2027

| Tema | Mudança |
|---|---|
| QR Code | Vedado mostrar ou salvar chave e conta, **mesmo sem `txid`** |
| Comprovantes | Nome fantasia obrigatório, se existir. Vedados propaganda, ofertas e links |
| Contatos favoritos | Novo. Alertar se a identificação do recebedor mudar |
| Marcação de fraude | Nova mensagem quando o Pix não puder ser feito por esse motivo |
| Extrato | Sinais "+" e "−", e os termos "Pagamento" e "Recebimento" |
| Reivindicação de posse | Só para chave de celular |
| Resposta à "Solicitação ao Pagador" | Vai em `informacoesEntreUsuarios` da `pacs.008` |
| Pix Automático | "Objeto do pagamento" em destaque. Aviso quando a autorização cai por falta de resposta do recebedor |
| MED | Capítulo refeito, com triagem de elegibilidade antes de abrir a recuperação e comprovantes de devolução |

# O que mudou na versão 7.3

Ajustes no capítulo do MED: avisos ligados à transação de cada camada, proibição de expor nomes de terceiros e validade para qualquer canal de atendimento.
