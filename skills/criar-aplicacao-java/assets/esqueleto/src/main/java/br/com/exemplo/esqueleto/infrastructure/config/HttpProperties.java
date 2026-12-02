package br.com.exemplo.esqueleto.infrastructure.config;

import jakarta.validation.constraints.NotNull;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.util.unit.DataSize;
import org.springframework.validation.annotation.Validated;

/**
 * Configuração da aplicação tipada e validada (CFG-PRP-01): sem {@code @Value} espalhado e sem valor padrão no código
 * (CFG-DEF-01) — o valor vem do {@code application.yml}; se faltar, a aplicação falha ao subir.
 *
 * @param limiteCorpo limite real do corpo da requisição (JSON incluso); acima dele, 413 antes do controller
 */
@Validated
@ConfigurationProperties(prefix = "app.http")
public record HttpProperties(@NotNull DataSize limiteCorpo) {

    public HttpProperties {
        if (limiteCorpo != null && limiteCorpo.toBytes() <= 0) {
            throw new IllegalArgumentException("app.http.limite-corpo deve ser positivo");
        }
    }
}
