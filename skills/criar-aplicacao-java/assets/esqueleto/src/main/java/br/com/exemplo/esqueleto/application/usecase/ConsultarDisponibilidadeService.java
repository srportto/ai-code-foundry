package br.com.exemplo.esqueleto.application.usecase;

import br.com.exemplo.esqueleto.domain.model.Disponibilidade;
import br.com.exemplo.esqueleto.domain.port.in.ConsultarDisponibilidadeUseCase;
import br.com.exemplo.esqueleto.domain.port.out.IdentidadeAplicacaoPort;

/** Caso de uso sem anotação de framework; o bean é declarado em {@code infrastructure/config}. */
public class ConsultarDisponibilidadeService implements ConsultarDisponibilidadeUseCase {

    private final IdentidadeAplicacaoPort identidade;

    public ConsultarDisponibilidadeService(IdentidadeAplicacaoPort identidade) {
        this.identidade = identidade;
    }

    @Override
    public Disponibilidade consultar() {
        return Disponibilidade.disponivel(identidade.nome());
    }
}
