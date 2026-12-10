# Forecast AS | LOG SP

## V75.1 — candidata após reexecução das dez bases
- [HTML atualizado](analises/atual/Forecast_AS_v75_1_CANDIDATA.html)
- [Matriz reexecutada](analises/validacao/forecast_v75_1_matriz_reexecutada.csv)
- [Fechamento consolidado e limitações](analises/validacao/fechamento_v75_1.json)
- [Roteiro de aceite operacional](analises/validacao/aceite_operacional_v75_1.py)

Motor executado com as dez bases originais em ambiente JS com DOM simulado; 5.343 combinações, 8.191 seleções de comerciais reconciliadas na matriz, 26.728 avaliações independentes das expressões de decisão Excel/HTML sem divergência e manifesto das dez fontes verificado. A V75.1 não recebeu aceite integral de navegador real e Microsoft Excel nativo. Cubo permanece com divergência no total fixo da própria fonte; Buffer bruto mantém os quatro grupos de situação e validade. V75 continua indicada como versão atual até aceite operacional.

## Versão atual
- [V75 — direcional de pedido e matriz de decisão](analises/atual/Forecast_AS_v75_DIRECIONAL_PEDIDO.html) — recomendada para conferência operacional; decisão unificada, carteira vinculada/sem vínculo, histórico e janela promocional.
- [Homologação final V75 com 10 bases originais](analises/validacao/homologacao_v75_final_10_bases.json) — 5.343 combinações recalculadas, 411 SKUs, zero inconsistência entre status e regra de decisão testada.
- [Matriz editável completa V75](analises/validacao/forecast_v75_matriz_decisao_2026-12.csv) — 28 colunas de decisão e rastreabilidade.

A execução independente confirma 6.931.506,78 HL no detalhe do Cubo, por EG cliente e EG rede. O total fixo na própria fonte é 7.993.724,14 HL e não reconcilia. O Buffer permanece bruto; sem confirmação do escopo, oportunidades são condicionais. A projeção consolidada por rede é validada no HTML; a proposta editável Excel utiliza regra conservadora. Aceite integral no navegador e recálculo Excel nativo ainda pendentes.

## Entrega anterior V74
- [V74 — entrega consolidada](analises/atual/Forecast_AS_v74_ENTREGA.html) — versão recomendada para aceite operacional, reúne as duas variantes V73.
- [Homologação V74](analises/validacao/homologacao_v74_entrega.json) — 106 recortes reais exportados, quatro reaberturas isoladas no Chromium.
- [Roteiro automatizado de aceite local](analises/validacao/aceite_operacional_v74.py) — navegador com as dez bases reais, XLSX e Excel nativo opcional; execução integral ainda pendente.

## Versões anteriores
- [V73 — integridade e persistência final](analises/atual/Forecast_AS_v73_CANDIDATA_PERSISTENCIA_FINAL.html) — variante anterior, incorporada à V74.
- [Relatório de validação V73](analises/validacao/homologacao_v73_persistencia_final.json) — 91 testes de seleção com detalhe real, SHA-256 e limitações.
- [V72 — fechamento gerencial anterior](analises/atual/Forecast_AS_v72_CANDIDATA_FINAL.html) — candidata à homologação final no navegador e no Excel.
- [Relatório de fechamento V72](analises/validacao/homologacao_v72_fechamento.json)
- [Auditoria das 388 críticas corrigidas](analises/validacao/forecast_v72_auditoria_criticas_2026-12.csv)
- [V71 — versão anterior](analises/atual/Forecast_AS_v71_CANDIDATA_EXCEL_RECONCILIADO.html)

## Referência numérica com 10 bases reais (V70)
- [Relatório V70](analises/validacao/homologacao_v70_bases_reais.json)
- [Resumo SKU](analises/validacao/forecast_v70_resumo_sku_2026-12.csv)
- [Resumo comercial](analises/validacao/forecast_v70_resumo_comercial_2026-12.csv)
- [Detalhe SKU × comercial](analises/validacao/forecast_v70_detalhe_sku_comercial_2026-12.csv)

## Organização
- [Bases originais](bases/) — 10 fontes preservadas.
- [Versões atuais](analises/atual/)
- [Histórico](analises/historico/)
- [Modelo CRF original](modelos/)

A V73 corrige a reconstrução do HTML portátil a partir da estrutura original e protege o manifesto de dez fontes. A V72 preserva o motor de oferta e corrige o direcional frente ao saldo após pendente. As 388 recomendações incompatíveis da V70 foram verificadas em testes de função da V72. Os totais foram reconciliados sobre o detalhe real exportado na V70. A disponibilidade soma elegibilidade comercial, sem reserva física. Comerciais 402 e 675 permanecem sem cobertura Mesh validada. O Cubo utiliza a soma do detalhe qtd_hl, cuja diferença frente ao totalizador da fonte não foi explicada. A persistência foi testada com dez arquivos sintéticos; abertura/reabertura real no navegador e recálculo nativo do Excel permanecem pendentes.

A V73 preserva o motor da V72, confirma a reconciliação em 91 recortes (individuais e pares), adiciona manifesto de integridade e botão de conferência. Teste de reabertura integral e Excel nativo continua necessário para o aceite final.
