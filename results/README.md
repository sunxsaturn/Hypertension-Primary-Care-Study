# Resultados e versões analíticas

**Análise vigente:** ecológica transversal exploratória, somente 2026Q2. A série 2025Q1–2026Q2 é apresentada apenas descritivamente; não há inferência longitudinal.

## Fonte de verdade da análise vigente

- `analysis-run-manifest.json`: manifesto da execução concluída em 09/12/2026, com hashes de entrada, especificações dos modelos e status de execução.
- `c5_cross_sectional_results.md`: resumo reproduzível dos resultados transversais.
- `c5-distribution-by-period-and-team-type.csv` e `c5-coverage-by-period-and-team-type.csv`: descrição por período e tipo.
- `c5-income-spline-key-percentiles-2026Q2.csv` e `c5-income-spline-marginal-predictions-2026Q2.csv`: previsões marginais e intervalos de confiança da spline.
- `cross-sectional-model-coefficients-2026Q2.csv`: coeficientes, diagnósticos e modelos de sensibilidade.
- `municipal-covariate-description-2026Q2.csv`: estatísticas descritivas para a Tabela 3 do manuscrito.

## Saídas históricas supersedidas

Os seguintes arquivos pertencem à análise longitudinal anterior, que foi abandonada após a revisão de comparabilidade metodológica do C5:

- `c5_analysis_manifest.json` — manifesto antigo que descreve GEE binomial longitudinal, não o modelo vigente.
- `c5_gee_model_coefficients.csv` — coeficientes do GEE antigo.
- `c5_gee_period_effects.csv` — efeitos por período do GEE antigo.
- `c5_municipality_period_panel.csv` — painel municipal-período usado na análise antiga.
- `c5_preliminary_results.md` — resultados preliminares da estratégia antiga.

Esses arquivos são mantidos para rastreabilidade do histórico metodológico. **Não devem ser citados como resultados do manuscrito vigente.** A existência deles não significa que a análise longitudinal continue válida.

## Interpretação

O C5 classifica práticas assistenciais registradas por equipes. Não representa controle pressórico individual, prevalência, adesão terapêutica ou desfecho cardiovascular. O modelo principal estima associação ecológica no retrato público 2026Q2, sem inferência causal. O protocolo foi elaborado após coleta/inspeção; os resultados são exploratórios.
