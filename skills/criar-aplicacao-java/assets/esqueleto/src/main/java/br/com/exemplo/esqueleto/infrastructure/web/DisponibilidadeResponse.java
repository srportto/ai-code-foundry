package br.com.exemplo.esqueleto.infrastructure.web;

import br.com.exemplo.esqueleto.domain.model.Disponibilidade;

/** DTO de resposta da borda (EST-DTO-01): imutável, separado do modelo de domínio, que não vaza para o contrato HTTP. */
public record DisponibilidadeResponse(String aplicacao, String status) {

    static DisponibilidadeResponse de(Disponibilidade disponibilidade) {
        return new DisponibilidadeResponse(disponibilidade.aplicacao(), disponibilidade.status().name());
    }
}
