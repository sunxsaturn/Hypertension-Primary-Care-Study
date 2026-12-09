> **SUPERSEDIDO — NÃO UTILIZAR NO MANUSCRITO ATUAL.** Este relatório continha a análise longitudinal GEE e interações entre quadrimestres, agora abandonadas devido à alteração metodológica do C5 em junho de 2026 e ao reprocessamento SIAPS 2.2 de 2026Q2. Consulte [resultados transversais atuais](c5_cross_sectional_results.md), `results/analysis-run-manifest.json` e `scripts/analyze_c5.py`.

# Resultados automatizados — rascunho de trabalho

Execução UTC: 2026-12-09T07:46:07.708942+00:00

O C5 representa classificações de equipes baseadas em práticas assistenciais registradas. Não mede controle pressórico individual, prevalência ou desfechos clínicos. As análises são ecológicas e não permitem inferência causal ou individual.

## Descrição por período e tipo de equipe

| Período | Tipo | Municípios | Equipes | Ótimo, n (%) | Bom, n (%) | Suficiente, n (%) | Regular, n (%) |
|---|---|---:|---:|---:|---:|---:|---:|
| 2025Q1 | eSF | 5540 | 54,417 | 15,700 (28.85%) | 33,336 (61.26%) | 4,525 (8.32%) | 856 (1.57%) |
| 2025Q1 | eAP | 1072 | 5,837 | 1,944 (33.30%) | 1,176 (20.15%) | 119 (2.04%) | 2,598 (44.51%) |
| 2025Q2 | eSF | 5544 | 54,680 | 18,275 (33.42%) | 32,130 (58.76%) | 3,815 (6.98%) | 460 (0.84%) |
| 2025Q2 | eAP | 1068 | 5,807 | 2,225 (38.32%) | 1,229 (21.16%) | 100 (1.72%) | 2,253 (38.80%) |
| 2025Q3 | eSF | 5543 | 54,961 | 24,156 (43.95%) | 28,110 (51.15%) | 2,393 (4.35%) | 302 (0.55%) |
| 2025Q3 | eAP | 1073 | 5,859 | 2,634 (44.96%) | 1,119 (19.10%) | 76 (1.30%) | 2,030 (34.65%) |
| 2026Q1 | eSF | 5545 | 54,968 | 26,074 (47.43%) | 26,931 (48.99%) | 1,801 (3.28%) | 162 (0.29%) |
| 2026Q1 | eAP | 1070 | 5,778 | 3,018 (52.23%) | 1,109 (19.19%) | 60 (1.04%) | 1,591 (27.54%) |
| 2026Q2 | eSF | 5544 | 54,968 | 29,101 (52.94%) | 24,382 (44.36%) | 1,380 (2.51%) | 105 (0.19%) |
| 2026Q2 | eAP | 1065 | 5,730 | 3,542 (61.82%) | 1,017 (17.75%) | 55 (0.96%) | 1,116 (19.48%) |

## Associação entre renda municipal e classificação Ótimo

GEE binomial separado por tipo, município como cluster, correlação de trabalho exchangeable, erros-padrão robustos, ajuste por quadrimestre, macrorregião e log da população de 2022. OR por 1 DP maior de rendimento; associações ecológicas, não causais.

| Exposição | Tipo | Período | OR | IC95% | p | p interação |
|---|---|---|---:|---:|---:|---:|
| Mediano | eSF | 2025Q1 | 0.899 | 0.750–1.079 | 0.2525 | 1.094e-14 |
| Mediano | eSF | 2025Q2 | 0.871 | 0.743–1.022 | 0.09117 | 1.094e-14 |
| Mediano | eSF | 2025Q3 | 0.756 | 0.648–0.883 | 0.0004181 | 1.094e-14 |
| Mediano | eSF | 2026Q1 | 0.698 | 0.592–0.822 | 1.684e-05 | 1.094e-14 |
| Mediano | eSF | 2026Q2 | 0.699 | 0.594–0.822 | 1.571e-05 | 1.094e-14 |
| Mediano | eAP | 2025Q1 | 1.046 | 0.736–1.488 | 0.8019 | 0.0003475 |
| Mediano | eAP | 2025Q2 | 1.311 | 0.992–1.733 | 0.0573 | 0.0003475 |
| Mediano | eAP | 2025Q3 | 1.208 | 0.923–1.580 | 0.1692 | 0.0003475 |
| Mediano | eAP | 2026Q1 | 1.299 | 0.968–1.742 | 0.08123 | 0.0003475 |
| Mediano | eAP | 2026Q2 | 1.279 | 0.955–1.713 | 0.09864 | 0.0003475 |
| Médio (sensibilidade) | eSF | 2025Q1 | 1.097 | 0.967–1.244 | 0.1505 | 3.759e-07 |
| Médio (sensibilidade) | eSF | 2025Q2 | 1.094 | 0.954–1.256 | 0.1989 | 3.759e-07 |
| Médio (sensibilidade) | eSF | 2025Q3 | 0.979 | 0.840–1.141 | 0.7857 | 3.759e-07 |
| Médio (sensibilidade) | eSF | 2026Q1 | 0.903 | 0.766–1.065 | 0.2243 | 3.759e-07 |
| Médio (sensibilidade) | eSF | 2026Q2 | 0.903 | 0.776–1.051 | 0.1888 | 3.759e-07 |
| Médio (sensibilidade) | eAP | 2025Q1 | 1.069 | 0.831–1.377 | 0.6027 | 0.002099 |
| Médio (sensibilidade) | eAP | 2025Q2 | 1.256 | 1.024–1.540 | 0.02836 | 0.002099 |
| Médio (sensibilidade) | eAP | 2025Q3 | 1.173 | 0.965–1.425 | 0.1087 | 0.002099 |
| Médio (sensibilidade) | eAP | 2026Q1 | 1.252 | 1.022–1.534 | 0.03006 | 0.002099 |
| Médio (sensibilidade) | eAP | 2026Q2 | 1.220 | 1.003–1.484 | 0.0467 | 0.002099 |

## Proveniência

- Coleta SIAPS: 2026-12-09T07:44:44.950911+00:00.
- Extratos brutos gzip conferidos por SHA-256: 135.
- Grupos município × quadrimestre × tipo: 33,064.
- Grupos sem covariáveis Censo 2022: 6.
- Municípios criados após o Censo não recebem renda ou população imputadas.

Saída automatizada para revisão científica do único autor. O protocolo 0.4 é posterior à coleta; as análises são exploratórias, não pré-registradas prospectivamente.
