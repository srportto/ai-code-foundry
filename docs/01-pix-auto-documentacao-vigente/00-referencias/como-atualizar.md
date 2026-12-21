---
titulo: Como atualizar a documentação
normas_conferidas_em: 2026-12-20
catalogo_spi: 5.13.2
revisar_ate: 2027-02-01
---

# Como atualizar a documentação

**Usado em:** [01-autorizacao/README.md](../01-autorizacao/README.md), [01-autorizacao/direto-jornada-01.md](../01-autorizacao/direto-jornada-01.md), [01-autorizacao/direto-jornada-02.md](../01-autorizacao/direto-jornada-02.md), [01-autorizacao/direto-jornada-03.md](../01-autorizacao/direto-jornada-03.md), [01-autorizacao/direto-jornada-04.md](../01-autorizacao/direto-jornada-04.md), [01-autorizacao/indireto.md](../01-autorizacao/indireto.md), [01-autorizacao/open-finance.md](../01-autorizacao/open-finance.md), [02-gestao-autorizacao/README.md](../02-gestao-autorizacao/README.md), [02-gestao-autorizacao/direto.md](../02-gestao-autorizacao/direto.md), [02-gestao-autorizacao/indireto.md](../02-gestao-autorizacao/indireto.md), [02-gestao-autorizacao/open-finance.md](../02-gestao-autorizacao/open-finance.md), [03-agendamento/README.md](../03-agendamento/README.md), [03-agendamento/direto.md](../03-agendamento/direto.md), [03-agendamento/indireto.md](../03-agendamento/indireto.md), [03-agendamento/open-finance.md](../03-agendamento/open-finance.md), [04-gestao-agendamento/README.md](../04-gestao-agendamento/README.md), [04-gestao-agendamento/direto.md](../04-gestao-agendamento/direto.md), [04-gestao-agendamento/indireto.md](../04-gestao-agendamento/indireto.md), [04-gestao-agendamento/open-finance.md](../04-gestao-agendamento/open-finance.md), [05-efetivacao/README.md](../05-efetivacao/README.md), [05-efetivacao/devolucao-e-med.md](../05-efetivacao/devolucao-e-med.md), [05-efetivacao/direto.md](../05-efetivacao/direto.md), [05-efetivacao/indireto.md](../05-efetivacao/indireto.md) e [05-efetivacao/open-finance.md](../05-efetivacao/open-finance.md).

Passo a passo comum a todos os documentos. Cada documento de fluxo traz, na seção 17, o que é só dele: as mudanças já anunciadas e as seções a rever conforme a fonte.

## Quando revisar

- Quando chegar a data de `revisar_ate`, no topo do documento.
- Quando o BCB publicar um novo book do SPI, uma norma ou um manual.
- Antes de usar em implementação, se a última conferência tiver mais de 30 dias. Esse prazo é uma convenção deste projeto.

Para saber se algo mudou, sem baixar nada, use a [verificação rápida](../../00-normas-gerais-vigentes/README.md#1-verificação-rápida) das normas. As próximas datas estão na [agenda de mudanças](../../00-normas-gerais-vigentes/README.md#agenda-de-mudanças).

**Publicado não é o mesmo que valendo.** Até a data de início, a versão atual continua certa. A novidade entra só em "Mudanças já anunciadas", na seção 17.

## Saiu um novo book do SPI

1. Baixe o pacote `spi.x.yy.n.zip` na [página do BCB](https://www.bcb.gov.br/estabilidadefinanceira/comunicacaodados). Guarde o zip em `docs/01-todos-books-spi/compactados` e o conteúdo em uma nova pasta `docs/01-todos-books-spi/vx.yy.n`. Mantenha os books antigos.
2. Leia as notas de versão e a planilha da pasta `notasVersaoDiff`, se houver.
3. Veja quais formatos mudaram. Na pasta `docs/01-todos-books-spi`, troque `vx.yy.n` pela versão nova e `v5.13.2` pela que está em `catalogo_spi`:

   ```bash
   diff -rq v5.13.2/xsd vx.yy.n/xsd
   ```

4. Compare as planilhas das mensagens listadas na seção 17 de cada documento: campos, obrigatoriedade, tamanhos, regras e códigos. **O passo 3 não basta:** regra e descrição de código podem mudar só na planilha.
5. Confira a data de **produção no SPI**. Até lá, só anote a novidade em "Mudanças já anunciadas".
6. Na data de produção, atualize primeiro as referências comuns e depois os documentos de fluxo.
7. Para cada código novo da `pain.014`, defina se ele recusa a cobrança ou só a tentativa. Essa resposta está no **Manual de Padrões**, Anexo IV, 3.3.5, e não no book.

## Saiu uma nova norma ou manual

1. Atualize a cópia e o resumo em `docs/00-normas-gerais-vigentes`, pelo [passo a passo de lá](../../00-normas-gerais-vigentes/README.md#2-atualizar-um-item-que-mudou).
2. Se for uma instrução normativa nova, veja se ela **altera** uma das que usamos, como a 512 e a 513. Leia a redação consolidada, e não só a norma nova.
3. Confira a data em que começa a valer. Antes dela, só anote em "Mudanças já anunciadas".
4. Na seção 17 de cada documento, use a tabela "O que rever" para achar as seções afetadas.
5. Releia a seção 15. A mudança pode resolver uma dúvida ou derrubar uma interpretação nossa.
6. Se a regra nova contrariar outra fonte, registre em [divergências e lacunas](divergencias-e-lacunas.md).
7. Se a mudança criar ou alterar uma regra verificável (ID `PXA-*`), registre a decisão em [ADRs do Pix Automático](../../ADRsPixauto/README.md) e rode `python scripts/sincronizar_pixauto.py`.

## Mudou a API do Open Finance

1. Confirme qual versão está **em produção** no [Diretório de Participantes](https://data.directory.openbankingbrasil.org.br/participants). Procure a família `payments-pix-recurring-payments-automatic` e o campo `ApiVersion`. Pode haver mais de uma.
2. Compare a especificação nova com a usada aqui: endereços, campos, situações e motivos de recusa.
3. Reveja os documentos `open-finance.md` e a seção 10 dos demais.

## Um desenho mudou

Os desenhos são blocos Mermaid, dentro dos próprios documentos. Não existe mais arquivo `.drawio` nem `.svg`.

1. Edite o bloco `mermaid` na seção 2 do documento em que o desenho aparece. A visão macro e os cenários de participantes são `flowchart`. O caminho das mensagens é `sequenceDiagram`.
2. Se o cenário mudou, confira também a tabela "Cenários de participantes" e a visão macro, que é o primeiro desenho da seção 2.
3. No caminho das mensagens, mantenha nas faixas 2 e 4 o cancelamento e a atualização, pela empresa e pelo cliente.
4. Confira se o bloco renderiza. No GitHub, um bloco com erro aparece como código, e não como desenho.
5. A legenda de cada desenho (passos, observações e fontes) é uma lista logo abaixo do bloco. Se uma legenda mudar, mude a lista e o texto do documento que a repete.

## Antes de encerrar

- [ ] As referências comuns foram atualizadas antes dos documentos de fluxo.
- [ ] Todos os documentos que usam a referência alterada foram revistos. Eles estão na linha "Usado em", no topo dela.
- [ ] Todo campo e código citado existe no book vigente.
- [ ] As datas dos exemplos foram recalculadas, se a regra de prazo mudou.
- [ ] Links abrem, e os blocos Mermaid renderizam.
- [ ] Se a mudança alterou uma regra verificável (`PXA-*`), a decisão está em `docs/ADRsPixauto` e `python scripts/sincronizar_pixauto.py` foi rodado.
- [ ] As versões nas seções 16 e 17 estão certas.
- [ ] No topo, `catalogo_spi` e `revisar_ate` estão certos. Use em `revisar_ate` a próxima data de "Mudanças já anunciadas".
- [ ] `normas_conferidas_em` mudou **só se todas** as fontes do documento foram conferidas.

## Fontes

- Organização deste projeto. Não é regra do BCB.
- [Normas gerais vigentes](../../00-normas-gerais-vigentes/README.md), para as páginas oficiais e a agenda.
