package br.com.exemplo.esqueleto.domain.port.out;

/**
 * Porta de saída (driven port): o que o domínio precisa do mundo externo. Aqui, o nome da aplicação, que vive na
 * configuração (infraestrutura). Banco, fila e HTTP externo entram do mesmo jeito: interface aqui, adapter em
 * {@code infrastructure} (EST-PRT-01).
 */
public interface IdentidadeAplicacaoPort {

    String nome();
}
