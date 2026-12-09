# Plano de análise estatística — versão revisada

**Status:** os dados públicos agregados do C5 e as covariáveis municipais do IBGE foram coletados e validados estruturalmente. Os cinco quadrimestres são descritos separadamente, sem inferência temporal. A análise de associação é transversal, no retrato oficial publicado para 2026Q2. Como a forma funcional foi avaliada após a inspeção dos dados, os modelos são exploratórios e não representam análise confirmatória pré-registrada.

## Decisão de comparabilidade temporal

A Nota Metodológica C5 vigente foi assinada em 19 e 21 de junho de 2026. Ela alterou a elegibilidade de CBOs para procedimentos de aferição da pressão arterial e antropometria, incluindo novos grupos profissionais e retirando o CBO 5151-05 da regra da aferição da pressão. O 2º quadrimestre de 2026 abrange maio–agosto e atravessa a data da atualização. O histórico de versões do SIAPS também documenta reprocessamentos de dados de 2025 e correções posteriores.

A API pública não informa a versão da regra aplicada por quadrimestre. Por isso, as diferenças entre períodos são descritivas e não serão interpretadas como evolução real do cuidado. Não serão ajustados modelos GEE/longitudinais ou interações renda × período. O racional completo está em `docs/temporal-comparability-review.md`.

## Unidade, população e desfecho

A tabela descritiva usa município × quadrimestre × tipo amplo de equipe (eSF/eAP), com contagens mutuamente exclusivas das quatro categorias: Regular, Suficiente, Bom e Ótimo. Ausência de resultado municipal não é zero.

A análise transversal de 2026Q2 usa um registro por município e tipo de equipe. O desfecho é a proporção municipal de equipes classificadas como Ótimo entre todas as equipes classificadas. eSF e eAP são modeladas separadamente. Como a API pública não distingue eAP tipo 70 de tipo 76, e a visita domiciliar tem regra distinta para eAP tipo 76, eAP é exploratória.

## Exposição e covariáveis

- **Exposição principal:** rendimento nominal mensal domiciliar per capita mediano municipal de 2022 (SIDRA 10295, variável 13534), padronizado por desvio-padrão.
- **Sensibilidade:** rendimento médio per capita de 2022 (variável 13431).
- **Ajustes contextuais:** macrorregião e logaritmo da população residente municipal de 2022 (SIDRA 4709, variável 93).

Rendimento mediano/médio são medidas de nível de renda, não de desigualdade. A população de 2022 caracteriza porte municipal, não substitui estimativa populacional de 2026 e não é denominador do C5.

Boa Esperança do Norte (MT; IBGE 5101837), criado em 2025, permanece em todas as descrições C5. Como não possui covariáveis municipais separadas no Censo 2022, não recebe valores de outro município e é excluído apenas dos modelos ajustados.

## Hierarquia e estimandos dos modelos

**Modelo primário exploratório:** fractional logit (regressão logística fracionária) da proporção municipal de equipes eSF Ótimo, com uma observação por município e peso igual para todos os municípios. A renda mediana entra como spline cúbico natural com quatro graus de liberdade; os ajustes são macrorregião e log(população 2022). A covariância sandwich HC0 recebe fator de correção HC0 n/(n-1), conforme calculado pelo script.

A forma spline foi adotada após os diagnósticos funcionais da especificação linear indicarem curvatura (termo quadrático significativo e melhor ajuste da spline). Como essa escolha foi feita após a inspeção dos dados e o protocolo não foi congelado prospectivamente, o resultado será descrito como exploratório, não confirmatório. O script relata (a) o teste de Wald conjunto dos termos da spline, que avalia a contribuição global da renda, e (b) um teste de Wald robusto para desvio da linearidade, que compara a função spline com a subclasse de funções lineares. Gera uma grade densa de previsões ajustadas entre os percentis 5 e 95 para a figura contínua e uma tabela separada nos percentis 5, 25, 50, 75 e 95, todos com IC95%. A seleção da spline ocorreu após a inspeção dos dados e permanece exploratória.

**Sensibilidades e análises secundárias:**
- fractional logit linear eSF com rendimento mediano (sensibilidade de forma funcional);
- fractional logit linear eSF com rendimento médio (sensibilidade de exposição);
- spline e fractional logit linear eAP, sempre exploratórios;
- regressão binomial agrupada eSF com rendimento mediano e médio, ponderada pelo número de equipes classificadas. Essa especificação estima associação para a equipe média, não para o município médio; será rotulada como sensibilidade de estimando e não substituirá a análise municipal.

O modelo binomial agrupado apresentou sobredispersão de Pearson elevada na execução inicial (aproximadamente 4,3 em eSF). A estimativa ponderada não será tratada como intercambiável com a análise de peso igual por município. O script registra dispersão, convergência, coeficientes, erros-padrão e IC95%.

## Diagnósticos e critérios de aceitação

1. Validar códigos IBGE, correspondência municipal/UF/região e chaves únicas.
2. Confirmar quatro categorias em todos os grupos município × quadrimestre × tipo de equipe e contagens inteiras não negativas.
3. Não converter ausência de observação em zero.
4. Conferir matriz de desenho sem deficiência de posto e pelo menos 30 municípios por modelo.
5. Exigir convergência, estimativas e erros-padrão finitos e intervalos de confiança calculáveis.
6. Registrar modelos não estimados em vez de ocultar falhas; um modelo eAP instável não será reportado como confirmatório.
7. Relatar explicitamente o esquema de ponderação/estimando de cada modelo e o teste conjunto da spline.
8. Produzir todas as tabelas, figuras e resultados por script, sempre com hashes dos dados de entrada.

A análise é ecológica e não estima controle pressórico individual, prevalência, adesão terapêutica ou efeito causal.


The spline prediction output includes a dense grid from the 5th to 95th income percentiles for a continuous curve and exact rows at the 5th, 25th, 50th, 75th and 95th percentiles for tabular reporting. Files: `results/c5-income-spline-marginal-predictions-2026Q2.csv` and `results/c5-income-spline-key-percentiles-2026Q2.csv`.
