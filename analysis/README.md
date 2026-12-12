# Análise estatística reproduzível — especificação vigente

**Script ativo:** `scripts/analyze_c5.py`  
**Última reconsulta pública:** 12/12/2026; SIAPS C5 recuperado às 21:26:54 UTC (18:26:54 UTC−3), IBGE/SIDRA consultado às 21:25:33–21:25:41 UTC. Os 135 extratos SIAPS e as covariáveis IBGE foram novamente validados; os hashes dos arquivos processados permaneceram idênticos ao snapshot de 09/12/2026. Pipeline GitHub Actions concluído com sucesso, com 41 testes aprovados em Python 3.12.16 e statsmodels 0.15.0.  

**Período inferencial:** somente 2026Q2.  
**Demais períodos:** 2025Q1, 2025Q2, 2025Q3 e 2026Q1 são apresentados apenas em tabelas descritivas.

## Justificativa do desenho

A Nota Metodológica C5 vigente foi assinada em junho de 2026 e alterou a elegibilidade de grupos profissionais para registros de aferição da pressão arterial e antropometria. O segundo quadrimestre de 2026 abrange maio–agosto e atravessa essa mudança. Além disso, o SIAPS 2.2, liberado em 23/11/2026, registrou reprocessamento dos componentes do Cofinanciamento da APS referentes ao segundo quadrimestre de 2026. Como o endpoint agregado não fornece versão algorítmica por período nem histórico de versões, não se presume comparabilidade temporal. Não se executam GEE longitudinal, tendência, interação renda × quadrimestre ou comparação inferencial entre períodos.

## Unidade, desfecho e fontes

A unidade da associação é município × tipo amplo de equipe em 2026Q2. O desfecho é a proporção municipal de equipes classificadas como Ótimo entre as quatro categorias C5. O indicador representa práticas assistenciais registradas por equipe; não mede controle pressórico individual, prevalência ou desfechos clínicos.

O desfecho provém da API pública SIAPS (indicador 104). A exposição principal é rendimento domiciliar per capita mediano municipal do Censo 2022 (SIDRA 10295, variável 13534); renda média (13431) é sensibilidade. Ajuste: macrorregião e logaritmo da população de 2022 (SIDRA 4709, variável 93). Boa Esperança do Norte permanece nas descrições, sem imputação das covariáveis censitárias ausentes.

## Modelos

- **Principal eSF:** fractional logit, uma observação por município e peso igual por município; rendimento mediano modelado por spline cúbico natural com quatro graus de liberdade; ajuste por macrorregião e log-população; covariância HC0 robusta com fator n/(n−1).
- **Exploratório eAP:** modelo análogo, mas não confirmatório, pois o agregado público não diferencia os subtipos 70 e 76.
- **Sensibilidades:** modelos lineares fractional-logit para renda mediana e média; modelo binomial agrupado ponderado pelo número de equipes. A sensibilidade agrupada apresenta sobredispersão relevante e não substitui o estimando principal municipal.

A spline foi escolhida após inspeção dos dados. O protocolo é posterior à coleta e à inspeção de viabilidade; portanto, a inferência permanece exploratória. As previsões marginais são apresentadas em percentis da distribuição municipal de renda, com IC95%.

## Integridade e saídas

Antes da estimação, o script confere os SHA-256 dos 135 arquivos brutos C5, da base C5 processada, dos arquivos brutos e processados do SIDRA e da base municipal consolidada do IBGE. Também valida o número de linhas e a cobertura de 27/27 unidades federativas em cada quadrimestre. A execução é interrompida se qualquer arquivo não corresponder ao manifesto; o manifesto de execução registra os hashes verificados.

O script valida chaves municipais, completude das quatro classes, contagens inteiras não negativas, correspondência territorial C5/IBGE, inclusão dos cinco períodos e ausência de imputação para o município criado após o Censo. Os dados processados, manifestos e arquivos brutos com SHA-256 permanecem versionados.

Saídas geradas automaticamente:
- `results/c5-distribution-by-period-and-team-type.csv`
- `results/c5-coverage-by-period-and-team-type.csv`
- `results/c5-municipal-proportions-2026Q2.csv`
- `results/c5-income-spline-key-percentiles-2026Q2.csv`
- `results/c5-income-spline-marginal-predictions-2026Q2.csv`
- `results/cross-sectional-model-coefficients-2026Q2.csv`
- `results/analysis-run-manifest.json`
- figuras na pasta `figures/`

A implementação anterior com GEE longitudinal foi supersedida e não deve ser citada como análise vigente.


## Pacote de reprodução para avaliação por pares

Para produzir uma cópia de reprodução sem histórico de versionamento, o pipeline exporta os arquivos públicos agregados, manifestos de integridade, scripts de análise/validação, testes, dependências e saídas vigentes. O pacote de revisão não deve conter este repositório Git, metadados de conta, nomes pessoais ou endereços de e-mail. Os dados são agregados e não incluem identificadores de pessoas ou equipes.

A análise vigente é transversal e exploratória para 2026Q2. As séries anteriores permanecem somente descritivas; saídas longitudinais antigas são proveniência histórica e não integram o pacote atual de resultados. Para reproduzir, use Python 3.12, instale `requirements-automation.txt`, execute `python -m unittest discover -s tests -v`, `python scripts/validate_project.py` e `python scripts/analyze_c5.py`.
