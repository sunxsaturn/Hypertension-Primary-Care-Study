# Resultados reproduzíveis — análise transversal C5/SIAPS 2026Q2

**Extração inicial SIAPS:** 09/12/2026 09:17:11 UTC. **Última reconsulta e validação:** 12/12/2026 21:26:54 UTC; os 135 extratos foram novamente recuperados e validados, e o hash SHA-256 da base processada permaneceu idêntico ao snapshot inicial.  
**Desenho:** transversal ecológico exploratório; sem inferência temporal.

## Dados e comparabilidade

Foram coletados cinco quadrimestres e 27/27 UFs responderam em cada período. A base processada contém 132.256 linhas normalizadas, distribuídas em 33.064 grupos município × quadrimestre × tipo de equipe. O hash SHA-256 da base C5 processada é `b37e3ab55303d709e5b21a31c9901bc5df41bb98f7a25fe531b5cee6ffe7ae5d`. A base C5 foi inicialmente extraída em 09/12/2026 e reconsultada em 12/12/2026, após a versão SIAPS 2.2, que reprocessou os componentes do Cofinanciamento da APS referentes a 2026Q2. A reconsulta não alterou a base normalizada (SHA-256 preservado). A nota não informa separadamente o efeito do reprocessamento sobre C5.

## Descrição de classificações

| Quadrimestre | Tipo | Municípios com C5 | Equipes classificadas | Ótimo, n (%) |
|---|---|---:|---:|---:|
| 2025Q1 | eSF | 5.540 | 54.417 | 15.700 (28,85%) |
| 2025Q1 | eAP | 1.072 | 5.837 | 1.944 (33,30%) |
| 2025Q2 | eSF | 5.544 | 54.680 | 18.275 (33,42%) |
| 2025Q2 | eAP | 1.068 | 5.807 | 2.225 (38,32%) |
| 2025Q3 | eSF | 5.543 | 54.961 | 24.156 (43,95%) |
| 2025Q3 | eAP | 1.073 | 5.859 | 2.634 (44,96%) |
| 2026Q1 | eSF | 5.545 | 54.968 | 26.074 (47,43%) |
| 2026Q1 | eAP | 1.070 | 5.778 | 3.018 (52,23%) |
| 2026Q2 | eSF | 5.544 | 54.968 | 29.101 (52,94%) |
| 2026Q2 | eAP | 1.065 | 5.730 | 3.542 (61,82%) |

## Modelo principal — eSF

Fractional logit, uma observação por município e peso igual, renda mediana por spline cúbico natural de 4 graus de liberdade, ajuste por macrorregião e log da população 2022, covariância HC0 robusta e correção n/(n−1).

- Municípios no modelo: 5.543.
- Equipes eSF descritas no modelo: 54.966.
- Diferença em relação às 54.968 equipes eSF do total descritivo: duas equipes de Boa Esperança do Norte, excluídas por ausência de covariáveis censitárias próprias.
- Teste de Wald global da spline: χ²=53,145; 4 gl; p=7,95×10⁻¹¹.
- Teste de desvio da linearidade: χ²=43,686; 3 gl; p=1,76×10⁻⁹.
- Dispersão de Pearson: 0,588.

| Percentil de renda mediana | Rendimento em R$ nominais de 2022 | Proporção ajustada eSF Ótimo, % (IC95%) |
|---|---:|---:|
| 5º | 416,07 | 78,6 (76,0–81,1) |
| 25º | 600,00 | 74,9 (72,8–77,1) |
| 50º | 900,00 | 63,1 (60,6–65,5) |
| 75º | 1.200,00 | 64,2 (61,7–66,8) |
| 95º | 1.489,95 | 66,8 (63,3–70,3) |

A spline foi selecionada após inspeção dos dados, portanto as estimativas e os testes são exploratórios, não confirmatórios.

## Estrato eAP — exploratório

- Municípios no modelo: 1.064.
- Equipes eAP descritas: 5.728.
- Diferença em relação às 5.730 equipes eAP do total descritivo: duas equipes de Boa Esperança do Norte, excluídas pelo mesmo motivo.
- Teste de Wald global: χ²=29,725; 4 gl; p=5,57×10⁻⁶.
- Teste de desvio da linearidade: χ²=20,836; 3 gl; p=1,14×10⁻⁴.
- Dispersão de Pearson: 0,796.

A agregação pública não diferencia eAP tipos 70 e 76; por isso este estrato permanece exploratório.

## Sensibilidades

| Modelo linear fractional logit | OR por 1 DP de renda | IC95% | p |
|---|---:|---:|---:|
| eSF, renda mediana | 0,880 | 0,807–0,959 | 0,0035 |
| eSF, renda média | 0,898 | 0,831–0,971 | 0,0071 |
| eAP, renda mediana | 1,372 | 1,109–1,698 | 0,0035 |

O modelo binomial agrupado eSF ponderado pelo número de equipes apresentou OR=0,732 (IC95% 0,612–0,876; p=0,00065), mas dispersão de Pearson=4,29, indicando sobredispersão importante. Essa especificação não substitui o modelo com peso igual por município.

## Interpretação

Os resultados indicam uma associação ecológica não linear no retrato público atual de 2026Q2. Não demonstram efeito causal da renda, não descrevem desigualdade individual e não medem controle pressórico, prevalência, adesão ou eventos clínicos. A mudança metodológica C5, o reprocessamento e a seleção pós-inspeção da spline limitam a força das conclusões.

Fonte dos cálculos: código em `scripts/analyze_c5.py` e dados versionados com manifestos e hashes SHA-256.
