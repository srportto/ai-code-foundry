# Jornadas de autorização

Fontes: Guia 3.2 a 3.5, FAQ 3 e MF 5.1. Siglas no [README](README.md).

## Comparativo

| | Jornada 1 | Jornada 2 | Jornada 3 | Jornada 4 |
|---|---|---|---|---|
| Início | Notificação no app | QR Code | QR Code | QR Code |
| Conteúdo do QR Code | Não usa | Recorrência | Cobrança imediata + recorrência | Cobrança com vencimento, ou dados estáticos, + recorrência |
| Pagamento junto | Não | Não | Sim, obrigatório | Sim, pago ou agendado |
| Autorização | Opcional | Opcional | Obrigatória, no mesmo ato | Opcional, oferecida depois |
| Pagador pode recusar formalmente | Sim, com `pain.012` | Não gera mensagem | Não gera mensagem | Não gera mensagem |
| Código na `pain.012` | `AUT1` | `AUT2` | `AUT3` | `AUT4` |

## Regras comuns

- Uma recorrência pode ser oferecida por mais de uma jornada, sempre com o mesmo `idRec`. A autorização acontece uma única vez (FAQ 3.13).
- Depois de confirmada, nenhum QR Code da mesma recorrência inicia nova autorização, nem em outro PSP (FAQ 3.14).
- Se havia SolicRec pendente e o pagador confirmou por outra jornada, o PSP recebedor deve cancelar a SolicRec com `pain.011`.
- O QR Code deve funcionar em qualquer leitor Pix e no Pix Copia e Cola (FAQ 9.3).
- O PSP pagador espera a `pain.012` de retorno por até 1 hora. Enquanto isso, avisa o pagador que o processo está em andamento. Sem resposta, informa que a autorização não foi concluída.

## Jornada 1: notificação no app

O pagador combina o uso do Pix Automático diretamente com a empresa, fora do ecossistema Pix.

```mermaid
sequenceDiagram
    actor R as Recebedor
    participant PR as PSP recebedor
    participant PP as PSP pagador
    actor P as Pagador
    R->>PR: Dados da recorrência
    PR->>PP: pain.009 (solicitação)
    PP-->>PR: pain.012 (recebida, PDNG) em até 1 min
    PP->>P: Notificação de autorização pendente
    alt Pagador autoriza
        P->>PP: Confirma com senha ou biometria
        PP->>PR: pain.012 (CFDB, AUT1)
        PR->>R: Recorrência aprovada
        PR-->>PP: pain.012 (retorno) em até 1 h
        PP->>P: Autorização concluída
    else Pagador recusa
        P->>PP: Recusa, com motivo
        PP->>PR: pain.012 (status false, sem codMunIBGE)
        Note over PR,PP: A rejeição não é respondida
    end
```

- Só pode existir uma SolicRec ativa por recorrência.
- Sem resposta à `pain.009` em 1 minuto, o PSP recebedor cancela a SolicRec e envia `pain.011`.
- Motivos de recusa: não reconhece o recebedor, ou não tem interesse no Pix Automático.
- Quando a SolicRec expira, não há `pain.011` e o status da Rec não muda. O PSP pagador remove a pendência e o PSP recebedor marca a SolicRec como expirada (FAQ 3.4).
- Não há prazo mínimo de expiração. 30 minutos é válido (FAQ 3.5).

## Jornada 2: QR Code só com a recorrência

1. O pagador lê o QR Code.
2. O PSP pagador consulta a location da recorrência no PSP recebedor.
3. O pagador confere e confirma.
4. Os PSPs trocam as `pain.012` de confirmação e retorno.

O mesmo QR Code pode ser reutilizado: basta trocar a recorrência vinculada à location. Exemplo do Guia: QR Code impresso no balcão de uma academia.

## Jornada 3: pagamento imediato + recorrência

```mermaid
sequenceDiagram
    actor P as Pagador
    participant PP as PSP pagador
    participant PR as PSP recebedor
    P->>PP: Lê o QR Code composto
    PP->>PR: Consulta as duas locations
    PR-->>PP: Cobrança imediata e recorrência
    PP->>P: Tela única, com check box de ciência
    P->>PP: Confirma em um único comando
    PP->>PR: pacs.008 via SPI (canal primário, QRDN)
    alt Pagamento liquidado
        PP->>PR: pain.012 (CFDB, AUT3)
        PR-->>PP: pain.012 (retorno)
        PP->>P: Pagamento e autorização concluídos
    else Pagamento não liquidado
        PP->>P: Pagamento e autorização não efetivados
    end
```

- Se qualquer um dos dois payloads falhar, o processo deve ser interrompido.
- A `pain.012` só pode ser enviada ou respondida depois de concluída a liquidação do pagamento.
- O primeiro pagamento é um Pix comum, inclusive no extrato, e **não conta como parcela da recorrência**. Em um contrato de 12 pagamentos, a recorrência cobre os 11 seguintes (FAQ 3.6).
- Se o pagamento liquidar e a autorização falhar, o recebedor decide: devolver e refazer, ou oferecer outra jornada (FAQ 3.7).
- Uma cobrança imediata só pode estar ligada a uma recorrência.

## Jornada 4: pagamento e oferta posterior

1. O pagador lê o QR Code e paga ou agenda a cobrança.
2. Só então o PSP pagador oferece o Pix Automático para as próximas cobranças.
3. Se o pagador aceitar, os PSPs trocam as `pain.012`.

- O pagador pode pagar e recusar a recorrência.
- Se os dados da recorrência não carregarem, o pagamento segue normalmente, sem a oferta.
- Se os dados da cobrança falharem ou a cobrança for inválida, o processo é interrompido.
- Não é preciso esperar a liquidação para oferecer a autorização. Mas erro no pagamento ou no agendamento impede a oferta.
- A cobrança pode ter dados estáticos no QR Code, o que permite gerá-lo offline. A recorrência sempre vem de uma location.

## Estrutura do QR Code

| Conteúdo | Faixa 26-51 | Faixa 80-99 |
|---|---|---|
| Só cobrança | Preenchida | Vazia |
| Só recorrência (jornada 2) | Preenchida como marcação de ausência de cobrança | Preenchida |
| Cobrança e recorrência (jornadas 3 e 4) | Preenchida | Preenchida |

Fonte: Guia 8.2.
