# Forecast AS | LOG SP

## Versão atual
- [V71 — Excel reconciliado e disponibilidade agregada](analises/atual/Forecast_AS_v71_CANDIDATA_EXCEL_RECONCILIADO.html): candidata à homologação de interface e Excel.
- [V70 — execução com 10 bases reais](analises/validacao/homologacao_v70_bases_reais.json): referência numérica mantida pela V71.
- [Validação técnica V71](analises/validacao/homologacao_v71_excel_reconciliado.json): testes de sintaxe e geração de fórmulas, limitações explícitas.

## Exportações de referência (V70)
- [Resumo SKU](analises/validacao/forecast_v70_resumo_sku_2026-12.csv)
- [Resumo comercial](analises/validacao/forecast_v70_resumo_comercial_2026-12.csv)
- [Detalhe SKU × comercial](analises/validacao/forecast_v70_detalhe_sku_comercial_2026-12.csv)

## Organização
- [Bases originais](bases/): 10 fontes, preservadas sem alteração.
- [Versões atuais](analises/atual/)
- [Histórico](analises/historico/)
- [Modelo CRF original](modelos/)

A oferta agregada soma elegibilidade por comercial e não reserva estoque físico. A cobertura de Mesh para 402 e 675 permanece não validada. O Cubo é somado pelo detalhe qtd_hl. A divergência com o totalizador da fonte não foi explicada. A abertura no navegador, a persistência integral de fontes e o recálculo nativo do Excel ainda requerem homologação.
