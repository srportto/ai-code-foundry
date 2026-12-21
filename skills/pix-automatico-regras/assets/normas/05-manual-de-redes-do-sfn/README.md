---
documento: Manual de Redes do SFN
versao_vigente: "9.4"
data_da_versao: 2026-08-14
proxima_versao: nenhuma publicada
verificado_em: 2026-12-20T09:45:28-03:00
fonte: https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Manual_de_Redes_do_SFN_Ver_9.4.pdf
leitura: integral
---

# Manual de Redes do SFN

Define os padrões da Rede do Sistema Financeiro Nacional (RSFN), por onde passa todo o tráfego entre participantes e o BCB, inclusive o do Pix.

- **Documento oficial:** [versão 9.4 (PDF)](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/Manual_de_Redes_do_SFN_Ver_9.4.pdf)
- **Justificativa das mudanças:** [requisitos aprovados para a 9.4 (PDF)](https://www.bcb.gov.br/content/estabilidadefinanceira/cedsfn/DRT-Redes-Aprovados-9.4.pdf)
- **Página de publicação:** [Comunicação eletrônica de dados no SFN](https://www.bcb.gov.br/estabilidadefinanceira/comunicacaodados)
- **Contato:** infra.rsfn@bcb.gov.br
- **Cópia local da versão vigente:** PDF (`docs/00-normas-gerais-vigentes/05-manual-de-redes-do-sfn/Manual_de_Redes_do_SFN_Ver_9.4.pdf`)

> **Divergência no documento oficial:** o histórico de revisões cita a "Resolução BCB 598, de 05/09/2025". O texto do manual e o documento de requisitos citam a **Resolução BCB 498**, da mesma data, que trata dos provedores de acesso à rede. Use a 498.

## Formas de conexão

| Forma | Exigências |
|---|---|
| Direta | Uma conexão com **cada** operadora e contrato de gerência de segundo nível |
| Por provedor (PSTI) | Provedor credenciado pelo BCB e **dois** acessos redundantes e independentes |
| Híbrida | Mais de uma forma ao mesmo tempo, com separação por tipo de tráfego: SPB01, SPB02, grupo MES ou Pix |

- **Operadoras atuais:** Claro NXT ("Vermelha") e consórcio RTM/Embratel ("Azul").
- **Gerência de segundo nível (GI2N):** CPqD, 24 horas por dia, 7 dias por semana.
- Câmaras e prestadores de compensação precisam de dois sites, cada um com as duas operadoras.

```mermaid
flowchart LR
    P1[Participante com conexão direta] --> V[Operadora Vermelha]
    P1 --> A[Operadora Azul]
    P2[Participante sem conexão direta] -->|dois acessos independentes| T[PSTI]
    T --> V
    T --> A
    V --> B[BCB: SPI, DICT, STR]
    A --> B
```

## Quem pode falar com quem

- Participantes se comunicam com o BCB, as câmaras, os prestadores de serviço e o próprio PSTI.
- **É proibida** a comunicação direta entre participantes, entre PSTIs, ou entre os dois sites de um mesmo participante pela RSFN.

## Obrigações do participante

- Usar certificado próprio e proteger as chaves privadas.
- Seguir os padrões do manual e as regras de cada serviço.
- Prestar informações ao gestor do manual.

O BCB pode suspender, **sem aviso prévio**, quem usar a rede em desacordo com o manual e prejudicar os demais. A exclusão garante ampla defesa.

## Obrigações do provedor (PSTI)

- Ter ao menos dois datacenters independentes, cada um com as duas operadoras.
- Usar canal seguro com os clientes. Pela Internet, é exigida proteção contra negação de serviço.
- Enviar à GI2N, todo mês, a relação de instituições atendidas.
- Manter suporte técnico qualificado.

Desde a versão 9.4, as regras de credenciamento saíram do manual e estão na [Resolução BCB 498/2025](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=498), alterada pela [Resolução BCB 547/2026](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20BCB&numero=547).

## Requisitos de infraestrutura

**Obrigatórios**

- Firewall *stateful* entre a RSFN e a rede interna.
- Endereços da RSFN só no segmento da RSFN, com tradução (NAT) para os demais.
- Registros DNS em `rsfn.net.br` só com endereços da RSFN.
- Rotas específicas para a RSFN, pelo gateway virtual (HSRP).

**Recomendados com ênfase**

- Redundância de ponta a ponta e centros de processamento em locais distintos.
- Fornecedores distintos quando o caminho depender de terceiros, inclusive entre a nuvem pública e os roteadores da operadora.
- Balanceamento de carga, firewall de aplicação e prevenção de intrusão.
- Testes periódicos de resiliência.

## Topologias

| Modelo | Perfil | Ligação entre sites | Equipamento do participante |
|---|---|---|---|
| 1 | C | Link interno, com dois prefixos no DNS | Roteador ou firewall |
| 2 | A e B | Um roteador de operadora por site, ou os dois no mesmo site | Firewall |
| 3 | D | Extensão da rede local | Roteadores com BGP |
| 4 | D | Extensão da rede local | Firewall sem BGP, prefixos somados |
| 5 | D | Extensão da rede local | Firewall sem BGP, segundo prefixo para NAT |
| 6 | D | Extensão da rede local | Roteadores com BGP e NAT interno |

O manual lista, por modelo, os testes de queda de circuito, roteador e firewall a executar.

## Serviços da rede

| Serviço | Regra |
|---|---|
| DNS | Uso de nomes completos. Dois servidores com autoridade por subdomínio. **TTL zero** para todos os hosts |
| Hora (NTP) | `ntp.bcb.rsfn.net.br`, porta 123/UDP |
| Portal | `www.rsfn.net.br`, só de dentro da rede |
| FTP | Portas 20 e 21. Modo passivo: 1110 a 1121 |

## Mensageria MQ (SPB e MES)

Não se aplica às mensagens do Pix, que usam a [ICOM](../08-manual-das-interfaces-de-comunicacao/README.md).

- Conexão servidor a servidor, com mensagens persistentes de até 4 MB.
- Homologação e produção usam gerenciadores de filas distintos.
- A opção `ADOPTNEWMCA` é obrigatória.
- O comprovante de recebimento pelo BCB é o report COA. Guarde os campos indicados no manual.

| Domínio | Porta do BCB em produção | Porta do BCB em homologação |
|---|---|---|
| SPB01 | 1414 | 1514 |
| SPB02 | Não disponível | Não disponível |
| MES01 | 12422 | 12522 |
| MES02 | 13422 | 13522 |
| MES03 | 14422 | 14522 |

## Prioridade do tráfego do Pix (QoS)

| Tráfego | Portas | Classe |
|---|---|---|
| Canal primário, produção | 16422 a 16429 | Ouro |
| Canal secundário, produção | 17422 a 17429 | Padrão, sem prioridade |
| Canal primário, homologação | 16522 a 16529 | Padrão, sem prioridade |
| Canal secundário, homologação | 17522 a 17529 | Padrão, sem prioridade |
| Transferência de arquivos do Pix | 1130 a 1141 | Infraestrutura |

A classe Platina é a da mensageria de produção do SPB01.

## O que mudou na versão 9.4

- Adequação às novas regras de credenciamento dos provedores.
- Claro NXT no lugar da Telmex.
- Canais primário e secundário do Pix na tabela de prioridades.
- Novas recomendações de alta disponibilidade.
- Formulário de inclusão de participante movido para o site do BCB.
