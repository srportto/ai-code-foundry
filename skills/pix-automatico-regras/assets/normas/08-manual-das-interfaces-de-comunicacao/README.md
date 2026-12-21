---
documento: Manual das Interfaces de Comunicação
versao_vigente: "1.12"
data_da_versao: 2025-12-23
proxima_versao: nenhuma publicada
verificado_em: 2026-12-20T09:45:28-03:00
fonte: https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Manual%20das%20Interfaces%20de%20Comunica%C3%A7%C3%A3o-1.12.pdf
leitura: integral
---

# Manual das Interfaces de Comunicação

Define como um PSP se conecta aos três sistemas do Banco Central (BCB) usados no Pix: a ICOM (mensagens do SPI), o DICT (chaves) e o ARQ (arquivos).

- **Documento oficial:** [versão 1.12 (PDF)](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Manual%20das%20Interfaces%20de%20Comunica%C3%A7%C3%A3o-1.12.pdf)
- **Página de publicação:** [Comunicação eletrônica de dados no SFN](https://www.bcb.gov.br/estabilidadefinanceira/comunicacaodados)
- **Cópia local da versão vigente:** PDF (`docs/00-normas-gerais-vigentes/08-manual-das-interfaces-de-comunicacao/Manual das Interfaces de Comunicação-1.12.pdf`)

## Conexão

| Item | Regra |
|---|---|
| Rede | RSFN, conforme o [Manual de Redes](../05-manual-de-redes-do-sfn/README.md) |
| Protocolo | HTTP/1.1 sobre TLS 1.2, com autenticação mútua |
| Cipher suite | `ECDHE-RSA-AES-128-GCM-SHA256` deve ser suportada |
| Certificado do cliente | ICP-Brasil no padrão SPB, conforme o [Manual de Segurança](../06-manual-de-seguranca-do-sfn/README.md) |
| DNS | O cliente deve respeitar o TTL. O BCB pode mudar os IPs sem aviso |
| Cabeçalho `Host` | Obrigatório e **sem a porta** |

## Endereços

| Serviço | Produção | Homologação |
|---|---|---|
| ICOM, canal primário | `https://icom.pi.rsfn.net.br:16422` | `https://icom-h.pi.rsfn.net.br:16522` |
| ICOM, canal secundário | `https://icom-sec.pi.rsfn.net.br:17422` | `https://icom-sec-h.pi.rsfn.net.br:17522` |
| ARQ | `https://arq.pi.rsfn.net.br:1130` | `https://arq-h.pi.rsfn.net.br:1130` |

## Canais

- **Primário (CPM):** ordens em que o usuário espera liquidação imediata, como pagamentos na hora e devoluções.
- **Secundário (CSM):** ordens sem essa expectativa, como agendamentos, lotes e cobranças com vencimento.

O canal de cada mensagem está no [Catálogo de Serviços, Volume VI](../07-catalogo-de-servicos-do-sfn/README.md).

## ICOM: regras gerais

- O PSP sempre inicia a comunicação, para enviar e para receber. Ele não expõe serviços HTTP para as mensagens ISO 20022.
- Conteúdo em XML UTF-8, com `Content-Type: application/xml; charset=utf-8`. Sem isso, erro 415.
- `Content-Length` ou `Transfer-Encoding: chunked` é obrigatório. Sem isso, erro 411.
- O suporte a gzip é obrigatório. O uso é obrigatório no canal secundário e recomendado no primário.
- Prefira conexões persistentes. Abrir e fechar com frequência pode causar erro 503.
- Os erros seguem a RFC 7807 (`application/problem+xml`).
- A API pode recusar cabeçalhos fora da lista do manual (seção 2.1.8).

| Classe | Significado | Ação do PSP |
|---|---|---|
| 4xx | Erro na requisição. Nada foi gravado | Corrigir. Não repetir a mesma requisição |
| 429 | Limite de tráfego ou de threads excedido | Aguardar o tempo do cabeçalho `Retry-After` |
| 503 | Excesso de conexões ou indisponibilidade | Rever a gestão de conexões |
| 5xx | A mensagem pode ou não ter sido gravada | Reenviar. O SPI é idempotente |

## Envio de mensagens

`POST /api/v1/in/{ispb}/msgs`

- Uma mensagem em `application/xml`, ou até **10** em `multipart/mixed`.
- A resposta 201 indica gravação, não validação. A validação de sintaxe e de assinatura é posterior e assíncrona, e o erro chega por `admi.002`.
- O cabeçalho `PI-ResourceId` identifica cada gravação. Cada reenvio gera um valor diferente.

## Recebimento de mensagens

```mermaid
sequenceDiagram
    participant P as PSP
    participant I as ICOM
    P->>I: GET /api/v1/out/{ispb}/stream/start
    I-->>P: 200 com mensagem e PI-Pull-Next
    P->>P: Grava a mensagem
    loop Enquanto estiver lendo
        P->>I: GET no caminho de PI-Pull-Next
        I-->>P: 200 com mensagem, ou 204 sem mensagem
    end
    P->>I: DELETE no último PI-Pull-Next
    I-->>P: 200 ou 410
```

- Use sempre o `PI-Pull-Next` da resposta imediatamente anterior, inclusive após um 204. O formato dele pode mudar sem aviso.
- A espera é do tipo *long polling*: a API segura a resposta por alguns segundos até haver mensagem.
- Encerre cada leitura com `DELETE`. Sem isso, pode haver duplicidade ou atraso.
- Uma mensagem pode chegar repetida. O `PI-ResourceId` é o mesmo e serve para detectar a duplicidade.
- O limite é de **6 threads de leitura por participante e por canal**. Acima disso, erro 429.
- Grave a mensagem e processe de forma assíncrona.
- Use `Accept: multipart/mixed` e `Accept-Encoding: gzip` para melhorar a vazão.

## Limite de tráfego (*token bucket*)

| Canal | Horário | Tamanho do saldo | Reposição por segundo |
|---|---|---|---|
| Primário | Qualquer | 3.750 | 750 |
| Secundário, regra geral | 8h às 23h59 | 350 | 35 |
| Secundário, regra geral | 0h às 7h59 | 5.000 | 350 |
| Secundário, `trck.002` (*book transfer*) | Qualquer | 1.500 | 500 |

| Item | Consumo |
|---|---|
| Cada operação em `pacs.008` ou `trck.002` | 1 token |
| Cada operação em `pacs.002` | 0,2 token |
| Cada mensagem de outro tipo | 1 token |

- O saldo pode ficar negativo. Até voltar a ser positivo, toda mensagem é rejeitada com 429.
- O débito ocorre no processamento, não no recebimento.
- O BCB pode alterar os parâmetros por participante.
- Evite envios em massa perto das trocas de horário do canal secundário.

## Versões aceitas

| Consulta | Retorno |
|---|---|
| `GET /api/v1/in/catalog` | Versões de mensagens aceitas na entrada |
| `GET /api/v1/out/catalog` | Versões de mensagens enviadas na saída |

## DICT e ARQ

- **DICT:** API REST síncrona, em XML. Todas as requisições são assinadas, exceto as consultas a chaves. Todas as respostas são assinadas.
  - Especificação: [pix-dict-api](https://github.com/bacen/pix-dict-api)
  - Projeto didático, que não deve servir de base para produção: [pix-dict-quickstart](https://github.com/bacen/pix-dict-quickstart)
- **ARQ:** download por `GET`, com suporte a `Range`, `If-None-Match` e `If-Modified-Since`. Os arquivos ficam disponíveis por **24 horas** após a solicitação.

## O que mudou na versão 1.12

- Novo limite próprio para `trck.002`.
- Prazo de exclusão dos arquivos do ARQ.
- Retirada da antiga limitação de transações agendadas por unidade de tempo.
