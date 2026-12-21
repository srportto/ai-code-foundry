---
documento: Manual de Segurança do SFN (Volumes I e II)
versao_vigente: "6.01"
data_da_versao: 2026-11-09
proxima_versao: nenhuma publicada
prazos_futuros: 2027-02-07 e 2027-03-08 (boas práticas obrigatórias do Volume II)
verificado_em: 2026-12-20T09:45:28-03:00
fonte: https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Manual%20de%20Seguran%C3%A7a%20do%20SFN%20-%20Vol.II%20-%20v6.01.pdf
leitura: integral, exceto o glossário e o Anexo A do Volume I
---

# Manual de Segurança do SFN

O Volume I traz as regras gerais de segurança da rede. O Volume II traz as regras do Pix, do SPI e do DICT, e substitui o antigo Manual de Segurança do Pix.

- **Volume I:** [versão 6.01 (PDF)](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Manual%20de%20Seguran%C3%A7a%20do%20SFN%20-%20Vol.I%20-%20v6.01.pdf)
- **Volume II, Pix:** [versão 6.01 (PDF)](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Manual%20de%20Seguran%C3%A7a%20do%20SFN%20-%20Vol.II%20-%20v6.01.pdf)
- **Justificativa das mudanças:** [documento de requisitos (PDF)](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/DRT_Alteracao_de_Manual_6.01.pdf)
- **Contato:** suporte.pix@bcb.gov.br
- **Cópia local da versão vigente:** Volume I (`docs/00-normas-gerais-vigentes/06-manual-de-seguranca-do-sfn/Manual de Segurança do SFN - Vol.I - v6.01.pdf`), Volume II (`docs/00-normas-gerais-vigentes/06-manual-de-seguranca-do-sfn/Manual de Segurança do SFN - Vol.II - v6.01.pdf`)

## Prazos em aberto

| Exigência para participantes do Pix | Prazo |
|---|---|
| **a.** Separar totalmente homologação e produção, inclusive redes, credenciais e certificados | 07/02/2027 |
| **b.** Adotar confiança zero: menor privilégio, múltiplas aprovações, autenticação multifator em acessos privilegiados e revisão trimestral de acessos | 07/02/2027 |
| **c.** Proteger chaves privadas em HSM ou solução equivalente | 08/03/2027 |
| **d.** Ter centro de operações de segurança 24x7, ou serviço equivalente, e plano de resposta a incidentes | 08/03/2027 |
| **e.** Ter governança de risco cibernético, com testes de penetração e simulações de incidentes semestrais | 07/02/2027 |
| **f.** Tratar riscos de fornecedores, com cláusulas contratuais de segurança | 07/02/2027 |
| **g.** Fazer campanhas internas contra phishing e engenharia social | 07/02/2027 |

# Volume II: segurança do Pix

## Comunicação

- HTTP/1.1 com TLS 1.2 ou superior e autenticação mútua. A cipher suite `ECDHE-RSA-AES-128-GCM-SHA256` é o mínimo.
- O acesso à ICOM só é aceito de **endereços IP cadastrados** no módulo SPI do SPB-Web, em homologação e produção.
- Cadastre só os endereços em uso ou previstos para contingência, com processo formal de revisão.

## Assinatura digital

| | SPI | DICT |
|---|---|---|
| O que é assinado | Todas as mensagens | Todas as requisições, exceto consultas (`GET`) |
| Respostas do BCB | Sempre assinadas | Sempre assinadas |
| Local da assinatura | `<Sgntr>`, no cabeçalho da mensagem | `<Signature>`, na raiz do XML |
| Referências assinadas | Três: `KeyInfo`, cabeçalho e documento | Duas: `KeyInfo` e raiz do XML |

- Padrão XMLDSig, com RSA-SHA256, resumo SHA-256 e canonicalização XML exclusiva.
- No SPI, a `<Reference>` sem o atributo `URI` aponta para o `<Document>`.
- O participante mantém a base de certificados do BCB para conferir as assinaturas.

## QR Code dinâmico

**PSP do recebedor**

- Hospedar a URL em HTTPS com TLS 1.2 ou superior. A URL tem no máximo 77 caracteres, sem o prefixo de protocolo.
- Gerar `pixUrlAccessToken` com ao menos 120 bits aleatórios. Se usar UUID, só a versão 4.
- Terminar o nome do host com `-h` em homologação, e nunca em produção.
- Entregar o conteúdo como JWS assinado.

| Parâmetro do JWS | Regra |
|---|---|
| `alg` | Permitidos: `RS256` e `ES256` ou superiores. Recomendados: `PS256` e `PS512`. Proibidos: `HS*` e `none` |
| `x5t` ou `x5t#S256` | Identificação do certificado |
| `jku` | URL das chaves, no mesmo site do certificado cadastrado |
| `kid` | Identificador da chave |

**Aplicativo do pagador**

1. Conferir TLS, o cadastro do certificado no Pix e o nome do site no certificado.
2. Obter a chave e validar o certificado e a cadeia.
3. Validar a assinatura. Só processar o conteúdo se ela for válida.
4. Em produção, recusar hosts terminados em `-h`.

O participante deve guardar o histórico das transações, com as estruturas JWS, os certificados e as chaves públicas.

**Pix por aproximação:** exige senha ou biometria e tela de confirmação após a aproximação.

## Certificados

| Uso | Arquivo no STA | Tipo |
|---|---|---|
| Conexão | `CERTPIC` | ICP-Brasil, padrão SPB |
| Assinatura de mensagens | `CERTPIA` | ICP-Brasil, padrão SPB |
| Sites de QR Code dinâmico | `CERTQRC` | Validação estendida (EV), sem curinga |
| Assinatura do JWS | Não é enviado | Autoridade amplamente conhecida |

- Cada certificado serve a **uma só finalidade** e só ao ambiente Pix.
- Envie em PEM, sem a cadeia e sem a chave privada. O BCB tem 7 dias para ativar.
- A lista de certificados de QR Code fica no ARQ. Baixe no máximo uma vez a cada 24 horas.
- Distribua os novos certificados aos aplicativos em até 7 dias. Antes de usar um certificado novo, recomenda-se esperar 7 dias do cadastro.
- Reavalie todo ano quem tem acesso ao serviço `SCERTQRC`.
- Certificados são desativados **24 horas antes** de expirar.
- Desde 16/11/2026, a desativação a pedido é feita no módulo SPI do SPB-Web.

### Revogação

- O BCB verifica de forma assíncrona e deixa de aceitar transações de quem tiver certificado revogado.
- O PSP do pagador **ou o iniciador** verifica o certificado do site do QR Code. Se estiver revogado, ou se não for possível verificar, a transação deve ser rejeitada.
- Se a verificação de um certificado **do BCB** falhar por indisponibilidade, o participante avisa o Deinf e continua aceitando, de forma temporária.

## Aplicativos e APIs

- Prevenir os riscos do OWASP Top Ten e do OWASP API Security Top 10.
- Autenticar o aplicativo cliente, por exemplo com mTLS, e dificultar engenharia reversa.
- Concentrar a segurança no servidor.
- **Não enviar ao aplicativo** CPF completo, agência, conta ou dados de segurança da chave. A exceção para agência e conta é a inserção manual de dados bancários.
- Proteger a base interna de chaves com *token bucket* igual ou mais restritivo que o do [Manual Operacional do DICT](../10-manual-operacional-do-dict/README.md).
- No site, permitir consultas e transações Pix só a usuários logados, com proteção contra robôs.

## Retenção de registros

| Dado | Prazo |
|---|---|
| XML completo das mensagens da ICOM e `PI-ResourceId` | 10 anos |
| Consultas ao DICT e respostas | 2 anos |
| Escritas no DICT, como reivindicações, infrações e devoluções | 10 anos |
| Consultas de chave e transações nas APIs próprias | 2 anos |
| Registros ligados a fraudes, varreduras ou incidentes | 10 anos |

- Use horário UTC.
- Guarde todos os certificados e as chaves públicas, mesmo desativados. **É proibido** guardar chaves privadas para histórico.
- Entregue os dados descriptografados se o BCB pedir.

# Volume I: regras gerais

Vale também para o Pix, **exceto** na ativação de certificados dos participantes e na segurança de mensagens dos domínios SPB e MES.

## Política

| Exigência | Tipo |
|---|---|
| Proteger o acesso físico e lógico à chave privada | Obrigatória |
| Manter rastreabilidade das transações e das mudanças no ambiente | Obrigatória |
| Ter ambiente redundante e backup | Obrigatória para câmaras e conglomerados, recomendada aos demais |
| Ter plano de contingência atualizado | Recomendada |
| Guardar chaves em dispositivo especializado | Recomendada no Volume I. Para o Pix, o Volume II exige |

## Certificados no padrão SPB

- RSA de 2048 bits, com expoente público diferente de 3.
- Campo `CN`: razão social e `P` (produção) ou `T` (homologação) com número de controle.
- É proibido reutilizar chaves públicas ou pedidos de certificado (CSR).
- Emissores autorizados: Serpro, Certisign, Serasa, CAIXA, Valid e Soluti.
- No SPB e no MES, a ativação é feita pela mensagem `GEN0006`. No Pix, não: vale o Volume II.

## Mensagens e arquivos do SPB e MES

- Cabeçalho de segurança de 588 bytes.
- Terceira versão do protocolo: AES-256 em modo GCM, com IV aleatório de 12 bytes. Substituiu o 3DES.
- Erros de segurança são informados pela mensagem `GEN0004`.
- Registros de auditoria diários, guardados por 10 anos.
- A troca do FTP pelo SFTP ocorrerá em datas que o BCB ainda comunicará.

## O que mudou na versão 6.01

Só o Volume II mudou:

- boas práticas obrigatórias de segurança cibernética (seção 1.1);
- verificação de revogação também pelos iniciadores de pagamento;
- desativação de certificados pelo SPB-Web.
