# Plano de análise estatística — versão revisada

**Status:** os dados públicos agregados do C5 e as covariáveis municipais do IBGE foram coletados e validados estruturalmente. A análise usa todos os cinco quadrimestres apenas para descrição separada. A associação ecológica com renda é transversal, exploratória e restrita ao retrato oficial publicado para 2026Q2. O modelo confirmatório é eSF com renda mediana; eSF com renda média é sensibilidade; eAP é exploratório. Não é realizado teste de tendência ou inferência longitudinal.

## Decisão de comparabilidade temporal

A Nota Metodológica C5 vigente foi assinada em 19 e 21 de junho de 2026. Ela alterou a elegibilidade de CBOs para procedimentos de aferição da pressão arterial e antropometria, incluindo novos grupos profissionais e retirando o CBO 5151-05 da regra da aferição da pressão. O 2º quadrimestre de 2026 abrange maio–agosto e, portanto, atravessa a data de assinatura da atualização. O histórico de versões do SIAPS também documenta reprocessamento de indicadores em 2025 e correções posteriores da interface/exportação.

Não há, no arquivo agregado do C5, um identificador por quadrimestre que permita verificar a versão exata da regra aplicada ou reconstruir o momento do eventual reprocessamento. Por isso, diferenças entre períodos são apresentadas somente como diferenças descritivas nas classificações recuperadas na extração pública de dezembro de 2026. Não serão interpretadas como evolução real do cuidado e não serão ajustados modelos GEE/longitudinais ou interações renda × período. O racional completo está em `docs/temporal-comparability-review.md`.

## Unidade, população e desfecho

A tabela descritiva usa município × quadrimestre × tipo amplo de equipe (eSF/eAP), com contagens mutuamente exclusivas das quatro categorias: Regular, Suficiente, Bom e Ótimo. Ausência de resultado municipal não é zero.

A análise principal usa município × tipo amplo de equipe em 2026Q2. O desfecho agrupado é o número de equipes classificadas como Ótimo em relação ao total das quatro categorias no mesmo município e tipo de equipe. eSF e eAP são modeladas separadamente; a API pública não distingue eAP tipo 70 de tipo 76, que possuem regra específica para visita domiciliar. O modelo eAP é, portanto, exploratório e essa limitação é explicitada.

## Exposição e covariáveis

- **Exposição principal:** rendimento nominal mensal domiciliar per capita mediano municipal de 2022 (SIDRA 10295, variável 13534), padronizado por desvio-padrão.
- **Sensibilidade:** rendimento médio per capita de 2022 (variável 13431).
- **Ajustes contextuais:** macrorregião e logaritmo da população residente municipal de 2022 (SIDRA 4709, variável 93).

Rendimento mediano/médio são medidas de nível de renda, não de desigualdade. A população de 2022 caracteriza porte municipal, não substitui estimativa populacional de 2026 e não é denominador do C5.

Boa Esperança do Norte (MT; IBGE 5101837), criado em 2025, permanece em todas as descrições C5. Como não possui covariáveis municipais separadas no Censo 2022, não recebe valores de outro município e é excluído apenas dos modelos ajustados por renda/população.

## Modelo transversal

Para cada tipo amplo de equipe (eSF e eAP), será ajustado um modelo binomial agrupado com:
- sucessos: equipes Ótimo;
- fracassos: equipes Bom + Suficiente + Regular;
- exposição: renda mediana padronizada (modelo principal) ou renda média padronizada (sensibilidade);
- ajustes: macrorregião e log(população 2022);
- erros-padrão sandwich HC0 com correção de pequena amostra n/(n-p).

O resultado é uma associação ecológica entre características municipais e a proporção de equipes classificadas como Ótimo no retrato 2026Q2 publicado. Não é uma associação individual, não estabelece causalidade e não mede controle pressórico individual.

## Diagnósticos e critérios de aceitação

1. Validar códigos IBGE, correspondência municipal/UF/região e chaves únicas.
2. Confirmar quatro categorias em todos os grupos município × quadrimestre × tipo de equipe e contagens inteiras não negativas.
3. Não converter ausência de observação em zero.
4. Conferir matriz de desenho sem deficiência de posto e pelo menos 30 municípios por modelo.
5. Exigir convergência, estimativas e erros-padrão finitos e intervalos de confiança calculáveis.
6. Registrar modelos não estimados em vez de ocultar falhas; um modelo eAP instável não será reportado como confirmatório.
7. Produzir todas as tabelas, figuras e resultados por script, sempre com hashes dos dados de entrada.
