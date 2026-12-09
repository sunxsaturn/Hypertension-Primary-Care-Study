# Plano e implementação da análise estatística

**Status:** código analítico preparado; nenhuma análise do C5 foi executada enquanto a base longitudinal validada não estiver no repositório. Não utilizar tabelas, figuras ou coeficientes hipotéticos.

## Unidade de análise e desfecho

A unidade analítica é município × quadrimestre × tipo amplo de equipe (eSF/eAP). O desfecho primário é a proporção de equipes classificadas como Ótimo entre todas as equipes classificadas nas quatro classes C5 (Ótimo, Bom, Suficiente e Regular) na mesma observação. Cada grupo precisa conter as quatro contagens e um denominador positivo. Ausência de uma observação município-período-tipo não é zero e não será imputada.

## Exposição e covariáveis

- Exposição principal: rendimento domiciliar per capita mediano municipal do Censo 2022, SIDRA 10295, variável 13534, padronizado por desvio-padrão usando a distribuição dos 5.570 municípios da tabela municipal.
- Sensibilidade: rendimento médio per capita municipal, variável 13431, padronizado da mesma forma.
- Covariáveis contextuais: macrorregião e logaritmo da população residente de 2022, SIDRA 4709, variável 93.
- Tempo: quadrimestre como fator categórico; não será imposta tendência linear numa série curta.

O rendimento é nível de renda, não desigualdade. A população de 2022 é medida de porte municipal, não a população de 2025/2026 e não o denominador C5.

## Modelagem principal

O script `scripts/analyze_c5.py` constrói regressão binomial agrupada com sucessos = contagem de equipes Ótimo e falhas = contagem de equipes Bom/Suficiente/Regular. A estrutura GEE é exchangeable, com município como cluster e covariância robusta tipo sandwich.

Os modelos são estimados separadamente para eSF e eAP. Cada modelo inclui rendimento municipal padronizado, quadrimestre categórico, interação rendimento × quadrimestre, macrorregião e log(população 2022). O modelo principal usa rendimento mediano; o modelo com rendimento médio é sensibilidade.

A matriz de desenho deve ter posto completo. O script exige ao menos 30 clusters municipais para ajustar GEE, registra avisos e rejeita coeficientes/erros-padrão não finitos. Não é estimado um modelo para tipo de equipe sem painel completo dos cinco quadrimestres. Se um modelo primário não puder ser estimado, o manifesto registra a falha e não há tabela inferencial publicada como resultado.

A estratégia foi implementada com statsmodels 0.15.0; o pipeline usa dependências e versões fixadas no requirements-automation.txt. A distribuição agrupada binomial com duas colunas (sucessos, falhas) é suportada pela família Binomial do statsmodels.

## Validação e integridade

Antes de qualquer análise, o script valida:
1. códigos municipais IBGE de sete dígitos e correspondência unívoca com a base IBGE;
2. concordância de nome do município, UF e região entre C5 e IBGE;
3. ausência de chaves município × quadrimestre × tipo × classificação duplicadas;
4. presença das quatro classes, contagens inteiras não negativas e denominadores positivos;
5. valores municipais de renda/população sem ausência e sem valores negativos;
6. presença dos cinco quadrimestres em ambos os estratos de equipe antes dos modelos.

A base C5 original e o manifesto com hashes permanecem imutáveis. O script não solicita nem utiliza dados individuais, prontuários, CNES, INE ou outras fontes restritas.

## Arquivos gerados

Quando o painel e as validações forem aprovados:

- `results/c5-distribution-by-period-and-team-type.csv`
- `results/c5-coverage-by-period-and-team-type.csv`
- `results/municipal-covariate-description.csv`
- `results/gee-model-coefficients.csv` (somente quando os modelos principais forem estimados)
- `results/analysis-run-manifest.json`
- `figures/c5-optimo-by-period.png`
- `figures/c5-classification-distribution.png`

Todos os arquivos são gerados por código e preservam o estado de conclusão/fracasso dos modelos. A análise ecológica não permite inferência individual nem causal.
