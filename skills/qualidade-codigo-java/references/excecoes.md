# Tratamento de excecoes

Leia este arquivo ao escrever `try/catch`, criar excecao de dominio, relancar erro ou abrir recursos (try-with-resources). Regras de causa preservada e mensagem util.

Regras verificaveis (em [checklist-correcao](../../revisao-de-codigo-java/references/checklist-correcao.md)): `ERR-CAU-01`
(DEVE: relancar preservando a causa), `ERR-CAT-01` (NAO DEVERIA: `catch (Exception|Throwable)` fora do ponto central),
`ERR-EXC-01` (DEVERIA: excecao de dominio especifica e nao checada), `QCJ-REC-01` (DEVE: try-with-resources).

## Exception handling

- Use **unchecked exceptions** para erros de dominio (`BusinessException` - mapeada para 422 pelo
  handler central; ver `arquitetura-limpa-java`).
- **Crie excecoes especificas do dominio** (`ERR-EXC-01`; ex.: `PedidoNaoEncontradoException`, padrao
  `*NaoEncontradoException`) em vez de `RuntimeException` generica.
- **Nao capture `Exception`/`Throwable` fora do ponto central de erro** (`ERR-CAT-01`). O ponto central
  (`@RestControllerAdvice`, interceptor de listener) e o unico lugar onde `catch (Exception)` e
  esperado; **relancar** ou **logar** em outro lugar continua sendo violacao: capture a excecao
  especifica (`IOException`, `SQLException`) e traduza. `ERR-CAT-01` vira **Critico** se a falha e engolida
  (nem relancada nem registrada e o fluxo segue como sucesso).
- **Sempre preserve a causa** (`ERR-CAU-01`: `throw new ApplicationException(msg, e)`) - perder a stack trace
  original torna investigacao quase impossivel.
- **Recursos** - sempre try-with-resources (`QCJ-REC-01`); `close()` manual nao executa se o codigo anterior
  lancar. Antes/depois em [refatoracoes-fowler.md](refatoracoes-fowler.md).
- **Mensagens de erro claras** - a mensagem deve dizer o que deu errado + identificador da
  operacao. Mensagens vagas forcam o agente a gastar turnos extras para descobrir a causa.

**[Codigo Nao Aderente]:**
```java
// ❌ ERR-CAU-01: perde a causa
try {
    integracaoClient.enviar(pedido);
} catch (IOException e) {
    throw new RuntimeException(e.getMessage());
}
```

**[Violacao e Explicacao]:** perde a `Throwable cause` (stack trace original) e produz
mensagem generica sem contexto da operacao; investigacao quase impossivel depois.

**[Exemplo de Refatoracao]:**
```java
// ✅ especifica, com causa preservada
try {
    integracaoClient.enviar(pedido);
} catch (IOException e) {
    throw new ApplicationException("Falha ao enviar pedido " + pedido.id() + " para integracao", e);
}
```

**[Codigo Nao Aderente]:**
```java
// ❌ ERR-CAT-01 (Critico): captura ampla fora do ponto central engole a falha e segue como sucesso
try {
    processar(mensagem);
    confirmar(mensagem);
} catch (Exception e) {
    log.warn("falhou");
}
```

**[Exemplo de Refatoracao]:**
```java
// ✅ deixe a excecao subir ao ponto central, que decide confirmar, reentregar ou quarentenar (ERR-MSG-01)
processar(mensagem);
confirmar(mensagem);
```
