package br.com.exemplo.esqueleto.domain.exception;

/**
 * Base dos "não encontrado" do domínio (ERR-EXC-01): estenda para cada recurso, ex.:
 * {@code PedidoNaoEncontradoException extends NaoEncontradoException}. Vira 404 na borda web.
 */
public class NaoEncontradoException extends RuntimeException {

    public NaoEncontradoException(String mensagem) {
        super(mensagem);
    }
}
