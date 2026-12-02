package br.com.exemplo.esqueleto.domain.exception;

/**
 * Dependência externa não respondeu a tempo (banco, broker, API): degradação explícita, não falha da aplicação. Vira 503
 * com {@code Retry-After} na borda web (ERR-HTTP-03), nunca 500. Preserve sempre a causa original.
 */
public class DependenciaIndisponivelException extends RuntimeException {

    public DependenciaIndisponivelException(String mensagem, Throwable causa) {
        super(mensagem, causa);
    }
}
