package br.com.exemplo.esqueleto.infrastructure.config;

import br.com.exemplo.esqueleto.domain.port.out.IdentidadeAplicacaoPort;

/** Adapter de saída: o nome vem de {@code spring.application.name} (a única leitura direta de {@code @Value}). */
public class IdentidadeAplicacaoSpring implements IdentidadeAplicacaoPort {

    private final String nome;

    public IdentidadeAplicacaoSpring(String nome) {
        this.nome = nome;
    }

    @Override
    public String nome() {
        return nome;
    }
}
