# Plano de análise estatística — versão revisada

**Status:** os dados públicos agregados do C5 e as covariáveis municipais do IBGE foram coletados e validados estruturalmente. Os cinco quadrimestres são apresentados separadamente, sem inferência temporal. A análise de associação é transversal, no retrato oficial publicado para 2026Q2.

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

**Modelo inferencial primário:** fractional logit (regressão logística fracionária) para a proporção de equipes eSF Ótimo em cada município, com uma observação por município e peso igual para todos os municípios. Inclui rendimento mediano padronizado, macrorregião e log(população 2022); covariância sandwich HC0 com fator de escala n/(n-1), conforme documentado para GLM no statsmodels 0.15.0.

Essa especificação corresponde à pergunta municipal: como varia a proporção de equipes classificadas como Ótimo entre municípios com diferentes níveis de rendimento, sem deixar que municípios com mais equipes dominem a estimativa apenas pelo tamanho do denominador.

**Sensibilidades e análises secundárias:**
- fractional logit eSF usando rendimento médio;
- fractional logit eAP usando rendimento mediano e médio, sempre exploratórios;
- regressão binomial agrupada eSF com rendimento mediano e médio, ponderada pelo número de equipes classificadas no município. Essa especificação estima uma associação para a equipe média, não para o município médio; será rotulada como sensibilidade de estimando e não substitui o modelo primário.

O modelo binomial agrupado apresentou sobredispersão de Pearson elevada na primeira execução (aproximadamente 4,3 em eSF), reforçando a necessidade de não tratar sua estimativa como intercambiável com a análise de peso igual por município. O script registra dispersão, convergência, coeficientes, erros-padrão e IC95%.

## Diagnósticos e critérios de aceitação

1. Validar códigos IBGE, correspondência municipal/UF/região e chaves únicas.
2. Confirmar quatro categorias em todos os grupos município × quadrimestre × tipo de equipe e contagens inteiras não negativas.
3. Não converter ausência de observação em zero.
4. Conferir matriz de desenho sem deficiência de posto e pelo menos 30 municípios por modelo.
5. Exigir convergência, estimativas e erros-padrão finitos e intervalos de confiança calculáveis.
6. Registrar modelos não estimados em vez de ocultar falhas; um modelo eAP instável não será reportado como confirmatório.
7. Relatar explicitamente o esquema de ponderação/estimando de cada modelo.
8. Produzir todas as tabelas, figuras e resultados por script, sempre com hashes dos dados de entrada.

A análise é ecológica e não estima controle pressórico individual, prevalência, adesão terapêutica ou efeito causal.
