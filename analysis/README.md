# Análise estatística reproduzível

Script: analysis/analyze_c5_income.py

## Unidade e população analítica

Município × quadrimestre × tipo de equipe, nos períodos 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2. eSF e eAP são analisadas separadamente. Ausências C5 não são imputadas como zero.

## Desfecho

Proporção de equipes classificadas como Ótimo entre as quatro categorias C5. O denominador é a soma de Ótimo, Bom, Suficiente e Regular. As categorias devem estar presentes e as contagens devem ser inteiras e não negativas. A medida representa classificação de equipes baseada em práticas registradas, não controle pressórico de pessoas.

## Exposição e covariáveis

- Principal: rendimento domiciliar per capita mediano, SIDRA 10295, variável 13534, Censo 2022, em BRL nominal de julho de 2022; padronizado por desvio-padrão.
- Sensibilidade: rendimento médio per capita, variável 13431.
- Ajuste: macrorregião e logaritmo padronizado da população residente de 2022, SIDRA 4709, variável 93.
- Município sem covariável do Censo não recebe renda/população emprestada ou imputada.

## Modelo

GEE binomial para a proporção de equipes Ótimo, ponderada pelo número total de equipes classificadas, município como cluster, estrutura de correlação de trabalho exchangeable e erros-padrão robustos. Preditores: renda padronizada, quadrimestre categórico, interação renda × quadrimestre, região e log-população padronizado. eSF e eAP têm modelos independentes.

O relatório apresenta OR por 1 DP maior de rendimento para cada quadrimestre, IC95%, valor de p e teste de Wald conjunto para a interação renda × período. Rendimento médio é a análise de sensibilidade. O modelo não estima efeito causal.

## Integridade e saídas

Antes da análise, o script verifica o SHA-256 do CSV processado e dos extratos gzip listados no manifesto SIAPS. Valida chaves únicas, quatro classificações, contagens e consistência de UF/região.

Saídas:
- results/c5_descriptive_by_period_type.csv
- results/c5_municipality_period_panel.csv
- results/c5_gee_period_effects.csv
- results/c5_gee_model_coefficients.csv
- results/c5_analysis_manifest.json
- results/c5_preliminary_results.md
- figures/c5_share_otimo_by_period.png

Tabelas e figuras são geradas por código, não editadas manualmente. O protocolo v0.4 é posterior à coleta; por isso, as análises inferenciais devem ser relatadas como exploratórias, e não como resultados confirmatórios pré-registrados. Nenhum resultado é produzido a partir de dados simulados.
