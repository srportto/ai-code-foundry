package br.com.exemplo.esqueleto.infrastructure.web;

import br.com.exemplo.esqueleto.domain.exception.ApplicationException;
import br.com.exemplo.esqueleto.domain.exception.BusinessException;
import br.com.exemplo.esqueleto.domain.exception.DependenciaIndisponivelException;
import br.com.exemplo.esqueleto.domain.exception.NaoEncontradoException;
import jakarta.validation.ConstraintViolationException;
import java.util.Comparator;
import java.util.List;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.http.HttpHeaders;
import org.springframework.http.HttpStatus;
import org.springframework.http.HttpStatusCode;
import org.springframework.http.ProblemDetail;
import org.springframework.http.ResponseEntity;
import org.springframework.http.converter.HttpMessageNotReadableException;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;
import org.springframework.web.context.request.WebRequest;
import org.springframework.web.method.annotation.HandlerMethodValidationException;
import org.springframework.web.servlet.mvc.method.annotation.ResponseEntityExceptionHandler;

/**
 * Ponto central de erro HTTP (RFC 9457 Problem Details), regras ERR-HTTP-01 e ERR-HTTP-02 (único lugar que monta erro HTTP; a única exceção é o 413 do filtro, ver
 * {@link LimiteCorpoRequisicaoFilter}):
 * <ul>
 *   <li>422 para validação de campo ({@code @Valid}, restrição em parâmetro, {@link ConstraintViolationException}),
 *       com a lista {@code campos} no corpo;</li>
 *   <li>422 para regra de negócio ({@link BusinessException}), sem lista de campos;</li>
 *   <li>400 para sintaxe (JSON ilegível, header ausente, tipo incompatível) — default herdado de
 *       {@link ResponseEntityExceptionHandler}; 413 para corpo acima do limite;</li>
 *   <li>503 com {@code Retry-After} para {@link DependenciaIndisponivelException} (ERR-HTTP-03);</li>
 *   <li>404 para {@link NaoEncontradoException} (e rota inexistente, default herdado);</li>
 *   <li>500 para qualquer falha técnica ({@link ApplicationException} ou exceção inesperada), sem vazar a causa:
 *       a causa vai para o log com o stack trace (SEG-TRC-01).</li>
 * </ul>
 */
@RestControllerAdvice
public class ApiExceptionHandler extends ResponseEntityExceptionHandler {

    private static final Logger LOG = LoggerFactory.getLogger(ApiExceptionHandler.class);

    /** Campo inválido no corpo de erro: nome do campo/parâmetro e a mensagem da restrição. */
    public record CampoInvalido(String campo, String mensagem) {}

    private static final String DETALHE_VALIDACAO = "Requisição com campos inválidos";
    private static final String DETALHE_INTERNO = "Erro interno";
    /** Estimativa útil para o cliente tentar de novo; ajuste ao tempo típico de recuperação da dependência. */
    private static final String RETRY_AFTER_SEGUNDOS = "5";

    @ExceptionHandler(BusinessException.class)
    public ProblemDetail negocio(BusinessException erro) {
        return ProblemDetail.forStatusAndDetail(HttpStatus.UNPROCESSABLE_CONTENT, erro.getMessage());
    }

    @ExceptionHandler(NaoEncontradoException.class)
    public ProblemDetail naoEncontrado(NaoEncontradoException erro) {
        return ProblemDetail.forStatusAndDetail(HttpStatus.NOT_FOUND, erro.getMessage());
    }

    @ExceptionHandler(DependenciaIndisponivelException.class)
    public ResponseEntity<ProblemDetail> indisponivel(DependenciaIndisponivelException erro) {
        LOG.warn("Dependência indisponível: {}", erro.getMessage(), erro);
        var problema = ProblemDetail.forStatusAndDetail(HttpStatus.SERVICE_UNAVAILABLE,
                "Serviço temporariamente indisponível; tente novamente.");
        return ResponseEntity.status(HttpStatus.SERVICE_UNAVAILABLE).header(HttpHeaders.RETRY_AFTER, RETRY_AFTER_SEGUNDOS)
                .body(problema);
    }

    @ExceptionHandler(ConstraintViolationException.class)
    public ProblemDetail violacao(ConstraintViolationException erro) {
        var campos = erro.getConstraintViolations().stream()
                .map(v -> new CampoInvalido(v.getPropertyPath().toString(), v.getMessage()))
                .toList();
        return validacao(campos);
    }

    /** {@code @Valid} no corpo: Bean Validation falhou num JSON bem formado → 422 (o default herdado seria 400). */
    @Override
    protected ResponseEntity<Object> handleMethodArgumentNotValid(MethodArgumentNotValidException erro,
            HttpHeaders headers, HttpStatusCode status, WebRequest requisicao) {
        var campos = erro.getBindingResult().getFieldErrors().stream()
                .map(f -> new CampoInvalido(f.getField(), f.getDefaultMessage()))
                .toList();
        return handleExceptionInternal(erro, validacao(campos), headers, HttpStatus.UNPROCESSABLE_CONTENT, requisicao);
    }

    /**
     * Restrição em parâmetro de método do controller (ex.: {@code @RequestParam @Min(1)}) → 422. Violação no valor de
     * retorno é falha do servidor: mantém o default herdado (500).
     */
    @Override
    protected ResponseEntity<Object> handleHandlerMethodValidationException(HandlerMethodValidationException erro,
            HttpHeaders headers, HttpStatusCode status, WebRequest requisicao) {
        if (erro.isForReturnValue()) {
            return super.handleHandlerMethodValidationException(erro, headers, status, requisicao);
        }
        var campos = erro.getParameterValidationResults().stream()
                .flatMap(resultado -> resultado.getResolvableErrors().stream()
                        .map(e -> new CampoInvalido(resultado.getMethodParameter().getParameterName(),
                                e.getDefaultMessage())))
                .toList();
        return handleExceptionInternal(erro, validacao(campos), headers, HttpStatus.UNPROCESSABLE_CONTENT, requisicao);
    }

    private static ProblemDetail validacao(List<CampoInvalido> campos) {
        var problema = ProblemDetail.forStatusAndDetail(HttpStatus.UNPROCESSABLE_CONTENT, DETALHE_VALIDACAO);
        // ordem estável no corpo: facilita comparação em teste e leitura pelo cliente
        var porCampo = Comparator.comparing(CampoInvalido::campo, Comparator.nullsLast(Comparator.<String>naturalOrder()));
        problema.setProperty("campos", campos.stream().sorted(porCampo).toList());
        return problema;
    }

    @ExceptionHandler(CorpoExcedidoException.class)
    public ProblemDetail corpoExcedido(CorpoExcedidoException erro) {
        return ProblemDetail.forStatusAndDetail(HttpStatus.CONTENT_TOO_LARGE, erro.getMessage());
    }

    /**
     * O limite pode estourar no meio de um valor JSON; o Jackson embrulha a exceção da leitura e o Spring a entrega
     * como corpo ilegível (400). Se a causa for o limite do corpo, a resposta correta é 413.
     */
    @Override
    protected ResponseEntity<Object> handleHttpMessageNotReadable(HttpMessageNotReadableException erro,
            HttpHeaders headers, HttpStatusCode status, WebRequest requisicao) {
        for (Throwable causa = erro.getCause(); causa != null; causa = causa.getCause()) {
            if (causa instanceof CorpoExcedidoException excedido) {
                return handleExceptionInternal(erro, corpoExcedido(excedido), headers, HttpStatus.CONTENT_TOO_LARGE,
                        requisicao);
            }
        }
        return super.handleHttpMessageNotReadable(erro, headers, status, requisicao);
    }

    @ExceptionHandler(ApplicationException.class)
    public ProblemDetail aplicacao(ApplicationException erro) {
        // detalhe genérico de propósito: a causa vai para o log com stack trace, nunca para o cliente
        LOG.error("Falha técnica da aplicação: {}", erro.getMessage(), erro);
        return ProblemDetail.forStatusAndDetail(HttpStatus.INTERNAL_SERVER_ERROR, DETALHE_INTERNO);
    }

    /**
     * Rede de segurança (ERR-HTTP-01): exceção não prevista vira 500 em Problem Details, sem classe, mensagem nem
     * stack no corpo (SEG-TRC-01). As exceções do Spring MVC e as acima têm handler mais específico e não passam aqui.
     * Este é o ponto central de decisão de erro: o único {@code catch} amplo (ERR-CAT-01) é o do framework que chama
     * este método.
     */
    @ExceptionHandler(Exception.class)
    public ProblemDetail inesperada(Exception erro) {
        LOG.error("Exceção não prevista", erro);
        return ProblemDetail.forStatusAndDetail(HttpStatus.INTERNAL_SERVER_ERROR, DETALHE_INTERNO);
    }
}
