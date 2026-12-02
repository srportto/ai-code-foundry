package br.com.exemplo.esqueleto.infrastructure.config;

import br.com.exemplo.esqueleto.application.usecase.ConsultarDisponibilidadeService;
import br.com.exemplo.esqueleto.domain.port.in.ConsultarDisponibilidadeUseCase;
import br.com.exemplo.esqueleto.domain.port.out.IdentidadeAplicacaoPort;
import br.com.exemplo.esqueleto.infrastructure.web.LimiteCorpoRequisicaoFilter;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.context.properties.EnableConfigurationProperties;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

/** Composição: liga os casos de uso (application) às portas; é a camada que conhece o Spring. */
@Configuration
@EnableConfigurationProperties(HttpProperties.class)
public class BeansConfig {

    /** Única exceção ao "sem @Value": o nome da aplicação (spring.application.name) é propriedade do próprio Spring. */
    @Bean
    IdentidadeAplicacaoPort identidadeAplicacao(@Value("${spring.application.name}") String nomeAplicacao) {
        return new IdentidadeAplicacaoSpring(nomeAplicacao);
    }

    @Bean
    ConsultarDisponibilidadeUseCase consultarDisponibilidadeUseCase(IdentidadeAplicacaoPort identidade) {
        return new ConsultarDisponibilidadeService(identidade);
    }

    /** Limite do corpo de toda requisição (JSON incluso): acima dele, 413 antes do controller. */
    @Bean
    LimiteCorpoRequisicaoFilter limiteCorpoRequisicaoFilter(HttpProperties propriedades) {
        return new LimiteCorpoRequisicaoFilter(propriedades.limiteCorpo());
    }
}
