package br.com.exemplo.esqueleto;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;

import br.com.exemplo.esqueleto.domain.exception.ApplicationException;
import br.com.exemplo.esqueleto.domain.exception.BusinessException;
import br.com.exemplo.esqueleto.domain.exception.DependenciaIndisponivelException;
import br.com.exemplo.esqueleto.domain.exception.NaoEncontradoException;
import br.com.exemplo.esqueleto.infrastructure.web.ApiExceptionHandler;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

/** Contrato de erro: BusinessException vira 422; ApplicationException vira 500 sem vazar a causa. */
class ApiExceptionHandlerTest {

    private final ApiExceptionHandler handler = new ApiExceptionHandler();

    @Test
    @DisplayName("BusinessException mapeia para 422 com a mensagem de negócio")
    void negocio() {
        var problema = handler.negocio(new BusinessException("saldo insuficiente"));
        assertEquals(422, problema.getStatus());
        assertEquals("saldo insuficiente", problema.getDetail());
    }

    @Test
    @DisplayName("ApplicationException mapeia para 500 sem expor a causa")
    void aplicacao() {
        var problema = handler
                .aplicacao(new ApplicationException("falha ao gravar", new IllegalStateException("segredo")));
        assertEquals(500, problema.getStatus());
        assertFalse(problema.getDetail().contains("segredo"));
    }

    @Test
    @DisplayName("NaoEncontradoException mapeia para 404 com a mensagem do domínio")
    void naoEncontrado() {
        var problema = handler.naoEncontrado(new NaoEncontradoException("pedido 42 não encontrado"));
        assertEquals(404, problema.getStatus());
        assertEquals("pedido 42 não encontrado", problema.getDetail());
    }

    @Test
    @DisplayName("Exceção inesperada mapeia para 500 genérico, sem classe nem mensagem da causa")
    void inesperada() {
        var problema = handler.inesperada(new NullPointerException("segredo interno"));
        assertEquals(500, problema.getStatus());
        assertEquals("Erro interno", problema.getDetail());
        assertFalse(problema.getDetail().contains("segredo"));
        assertFalse(problema.getDetail().contains("NullPointerException"));
    }

    @Test
    @DisplayName("DependenciaIndisponivelException mapeia para 503 com Retry-After e sem expor a causa")
    void dependenciaIndisponivel() {
        var resposta = handler.indisponivel(new DependenciaIndisponivelException("kafka sem ack", new IllegalStateException("broker-secreto")));
        assertEquals(503, resposta.getStatusCode().value());
        assertEquals("5", resposta.getHeaders().getFirst("Retry-After"));
        assertFalse(resposta.getBody().getDetail().contains("broker-secreto"));
    }
}
