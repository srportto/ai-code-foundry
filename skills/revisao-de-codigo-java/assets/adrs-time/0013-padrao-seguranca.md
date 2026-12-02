# ADR-TIME-0013: Padrão de engenharia — Segurança de aplicação (SEG)

- **Status:** Aceita
- **Tipo:** padrão
- **Data:** 2026-12-02
- **Responsáveis:** time de desenvolvimento (preencher nomes)
- **Assunto/prefixo:** 13 Segurança de aplicação — `SEG`

## Contexto

Falhas clássicas (injeção, segredo no código, IDOR) se repetem quando não há combinado. Os combinados cobrem SQL, senhas, CORS/CSRF, JWT, SSRF, controle de acesso, desserialização e varredura de dependências.

- Escopo: vale para todo serviço do time.
- Fonte das regras: tabelas "Regras verificáveis" de `checklist-seguranca.md` em `skills/revisao-de-codigo-java/references/`.
- Hipóteses não verificadas: nenhuma; esta ADR formaliza o padrão do registro sem ajustes.

## Decisão

O time adota as 14 regras abaixo. Em code review (pessoa ou IA), o achado cita o ID e esta ADR: `Severidade · <ID> (ADR-TIME-0013) · arquivo:linha`.

### Regras verificáveis

| ID | Regra | Nível | Severidade | Ajustável |
|---|---|---|---|---|
| `SEG-SQL-01` | Concatenar entrada em SQL, JPQL ou HQL | NÃO DEVE | Crítico | não |
| `SEG-SEN-01` | Senha armazenada em texto puro, encriptada de forma reversível ou com hash fraco (MD5, SHA-1, SHA-256 sem custo) | NÃO DEVE | Crítico | não |
| `SEG-SEC-01` | Segredo ou credencial no código ou em configuração versionada | NÃO DEVE | Crítico | não |
| `SEG-COR-01` | `allowedOrigins("*")` (ou padrão curinga) com `allowCredentials(true)` | NÃO DEVE | Crítico | não |
| `SEG-CSR-01` | `csrf.disable()` com autenticação por cookie de sessão | NÃO DEVE | Crítico | não |
| `SEG-HDR-01` | Headers de segurança (CSP, HSTS, `X-Frame-Options`/`frame-ancestors`) configurados na `SecurityFilterChain` | DEVERIA | Importante | sim |
| `SEG-JWT-01` | JWT validado por assinatura com algoritmo fixo, `exp`, `iss` e `aud` | DEVE | Crítico | não |
| `SEG-SSR-01` | Chamar URL de saída vinda do cliente sem allowlist de destinos | NÃO DEVE | Crítico | não |
| `SEG-ACL-01` | Acessar recurso pelo id da URL sem verificar o dono pelo usuário do token (IDOR) | NÃO DEVE | Crítico | não |
| `SEG-DSR-01` | Desserializar dado do cliente com serialização Java (`ObjectInputStream`, `readObject`) | NÃO DEVE | Crítico | não |
| `SEG-DEP-01` | CI executa varredura de CVEs das dependências e falha acima de um limiar definido | DEVERIA | Importante | sim |
| `SEG-TRC-01` | Resposta de erro expõe stack trace, mensagem de exceção ou detalhe de SQL/infraestrutura | NÃO DEVE | Crítico | não |
| `SEG-RLM-01` | Endpoint de autenticação, recuperação de senha e emissão de token tem limite de tentativas (rate limit ou bloqueio progressivo) | DEVERIA | Importante | sim |
| `SEG-TLS-01` | Tráfego externo só por HTTPS: TLS terminado no LB/gateway ou na aplicação, sem endpoint HTTP aberto à internet | DEVERIA | Importante | sim |

Definição completa (como detectar, o que não é violação, prova): checklists acima.

## Exemplos

**❌ SEG-SQL-01**
```
em.createQuery("from Pedido where cliente = '" + cliente + "'"); // injeção
```

**✅ SEG-SQL-01**
```
em.createQuery("from Pedido where cliente = :cliente").setParameter("cliente", cliente);
```

## Alternativas consideradas

| Alternativa | Ganho | Custo / risco | Por que foi descartada |
|---|---|---|---|
| Segurança só na auditoria final | Nenhum esforço inicial | Vulnerabilidade chega ao merge e custa mais para corrigir | O time prefere um combinado verificável a depender de memória individual |

## Consequências

- **Ganhos:** revisão citável por ID, menos retrabalho, mesmo critério entre pessoas e IA.
- **Custos aceitos:** disciplina para seguir as 10 regra(s) obrigatória(s) (DEVE/NÃO DEVE) e registrar exceções com motivo.

## Ajustes do projeto

Só regras `Ajustável: sim`. Ajuste de regra `não` é ignorado pelo `java-revisor` e vira achado **Importante**. Precedência: ADR do projeto > esta ADR de time > registro do foundry.

| ID | Ajuste | Motivo |
|---|---|---|
| — | nenhum | defaults adotados sem ajustes em 2026-12-02; ajuste específico de um projeto entra em ADR do projeto que cite `ID (ADR-TIME-0013)` |

## Evidência e verificação

- Code review: [checklist-pr.md](checklist-pr.md) (regras DEVE/NÃO DEVE) e relatório do `java-revisor`.
- Provas: coluna "Prova" de cada regra no checklist de origem.

## Gatilhos de revisão

Nova exigência regulatória ou incidente de segurança. Também: três ajustes pedidos para a mesma regra em um trimestre ou regra nova no registro para o prefixo `SEG`.
