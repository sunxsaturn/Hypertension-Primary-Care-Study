# Municipal median per-capita household income and team classifications for hypertension care: an ecological cross-sectional study in Brazil, 2026

**Document status:** English translation of the concise Portuguese RESS-targeted manuscript. This file is intended for bilingual project documentation and possible future use with another journal. The current RESS instructions require manuscripts to be submitted in Portuguese; this English translation is therefore not the RESS submission file.

> **Ethical considerations:** This study used only publicly accessible, aggregated data, with no individual-level records or possibility of identifying individuals. The study was not submitted to the Brazilian National Research Ethics System (Sistema CEP/CONEP), and no committee opinion or individual exemption certificate was issued. The decision not to submit was based on the situations described in Article 26, items II and V, of National Health Council Resolution No. 674/2022 and National Research Ethics Commission Circular Letter No. 12/2023 [11,12]. This rationale does not constitute formal ethics approval.

**Abstract** — **Objective:** To examine the ecological association between municipal median per-capita household income and the proportion of Family Health Strategy (eSF) teams classified as Excellent by the C5 indicator in Brazil's Primary Health Care Information System (SIAPS), in the second four-month period of 2026. **Methods:** An ecological cross-sectional study using publicly available aggregated C5 data and municipal covariates from the 2022 Census. The exploratory primary analysis used fractional logistic regression with equal weights for municipalities, a four-degree-of-freedom natural cubic spline for median income, and adjustment for macroregion and the logarithm of municipal population. **Results:** The analysis included 5,543 municipalities and 54,966 eSF teams. Median income showed a statistically detectable global association with the municipal proportion of Excellent teams (Wald χ²=53.14; 4 df; p<0.001), with departure from linearity (Wald χ²=43.69; 3 df; p<0.001). Adjusted proportions were 78.6% (95% CI 76.0–81.1) at the 5th percentile, 63.1% (60.6–65.5) at the median, and 66.8% (63.3–70.3) at the 95th percentile. **Conclusion:** A non-linear exploratory ecological association was observed. The finding does not establish causality or individual blood-pressure control and should be interpreted considering changes in the C5 methodology and SIAPS data reprocessing.

**Keywords:** Hypertension; Primary Health Care; Health Services Research; Income; Ecological Studies.

## Introduction

Hypertension requires longitudinal follow-up and coordinated care in primary health care (PHC). Performance indicators can support service monitoring, but their results also reflect work organization, completeness of records, and the socioeconomic context of territories.

The C5 indicator of Brazil's Primary Health Care Information System (SIAPS), entitled “Care for People with Hypertension,” classifies teams according to care practices recorded for people with hypertension linked to each team. The methodology considers a medical or nursing consultation, blood-pressure measurement, recording of weight and height, and home visits by community health workers; each domain accounts for 25 points, with a specific rule for home visits in type 76 primary care teams (eAP) [1]. A team classification is not equivalent to hypertension prevalence, individual blood-pressure control, treatment adherence, or cardiovascular outcomes.

Brazilian studies have already identified socioeconomic inequalities in PHC team performance, including longitudinal assessments under the National Program for Improving Access and Quality of Primary Care and analyses of indicators from the Previne Brasil program and the Primary Health Care Information System [2,3,5]. Recent studies have also examined the completeness of hypertension care practices and differences in care quality according to socioeconomic characteristics [4,6]. However, the relationship between municipal income and the distribution of C5 classifications is a specific question in the SIAPS context.

Temporal comparisons require caution. The C5 Methodological Note was updated in June 2026, changing the professional categories eligible for records of blood-pressure measurement and anthropometry. The second four-month period of 2026 covers May through August and overlaps the date of the update. In addition, SIAPS version 2.2, released on November 23, 2026, reported reprocessing of the PHC Co-Financing components for 2026Q2, without specifying the effect on C5 [7]. Because the aggregated endpoint does not identify the algorithm version applied to each period and no pre-reprocessing snapshot is available, differences between periods do not support reliable temporal inference.

The objective was to examine the ecological association between municipal median per-capita household income in 2022 and the proportion of eSF teams classified as Excellent by C5 in the public 2026Q2 snapshot. The analysis is exploratory and does not seek to establish causality or infer individual-level outcomes.

## Methods

### Design, data sources, and study population

This was an observational ecological cross-sectional study, with the municipality as the unit of analysis and the public C5 snapshot for the second four-month period of 2026 as the primary reference. The 2025Q1, 2025Q2, 2025Q3, and 2026Q1 periods were used for descriptive purposes only, without trend testing or longitudinal modelling.

The outcome was obtained from the public PHC Co-Financing module — Assessment, “Quality – Concept Obtained by Indicator” report, selecting indicator code 104, corresponding to C5. Five four-month periods were collected, with responses from all 27 federative units in each period. The dataset comprised 135 public filtered extracts and 132,256 normalized rows, preserved with a manifest, URLs, extraction dates, and SHA-256 hashes. Only publicly accessible aggregated data were used; no privileged credentials, microdata, names, or identifiers of teams or individuals were accessed.

Municipal median nominal monthly per-capita household income for 2022 was obtained from table 10295 of the Brazilian Institute of Geography and Statistics' Automatic Retrieval System (SIDRA), variable 13534 [8]. Mean per-capita income (variable 13431) was used in a sensitivity analysis. Municipal resident population in 2022 was obtained from SIDRA table 4709, variable 93 [9]. Covariates were linked using the seven-digit IBGE municipality code.

For 2026Q2, C5 records were available for 5,544 eSF municipalities and 1,065 eAP municipalities. Boa Esperança do Norte, in Mato Grosso, was created after the 2022 Census and therefore had no separate census covariates. Its C5 counts were retained in descriptive analyses without imputation. In this period, the municipality had two eSF teams and two eAP teams; these four teams were excluded only from adjusted models requiring census covariates. The analytical samples included 5,543 municipalities and 54,966 eSF teams, and 1,064 municipalities and 5,728 eAP teams.

### Variables and statistical analysis

The primary outcome was the municipal proportion of eSF teams classified as Excellent among the four available categories (Excellent, Good, Sufficient, and Regular). The primary exposure was municipal median per-capita household income in 2022, standardized in standard-deviation units. Macroregion and the logarithm of the 2022 resident population were contextual covariates. The proportion of Excellent eAP teams was analyzed separately and considered exploratory because the public source does not distinguish eAP types 70 and 76, although the C5 home-visit rule differs for type 76.

The primary analysis used fractional logistic regression (fractional logit), with one observation per municipality and equal weights across municipalities, a four-degree-of-freedom natural cubic spline for median income, and adjustment for macroregion and the logarithm of population. The covariance matrix was estimated using robust HC0 covariance with an n/(n−1) correction. The analysis evaluated the global Wald test for the spline, departure from linearity, and adjusted proportions at the 5th, 25th, 50th, 75th, and 95th income percentiles, with 95% confidence intervals. The fractional-response specification follows the approach of Papke and Wooldridge [10].

Sensitivity analyses included linear models for median and mean income and grouped-binomial models weighted by the number of teams, estimating the association for the average team. The spline form was selected after data inspection, and protocol version 0.6 was specified after data collection; therefore, inferential analyses are exploratory. The grouped-binomial model was interpreted cautiously because of its Pearson dispersion.

The report was guided by the STROBE statement for observational studies and relevant items from the RECORD extension for routinely collected health data [13,14].

### Ethics and use of artificial intelligence

The study used publicly accessible aggregated data without the possibility of individual identification. Non-submission to the Brazilian National Research Ethics System was based on Article 26, items II and V, of National Health Council Resolution No. 674/2022 and guidance in National Research Ethics Commission Circular Letter No. 12/2023 [11,12]. No submission was made and no individual opinion or certificate was issued. This rationale for non-submission is not formal ethics approval.

According to the author's preliminary statement, ChatGPT was used as technical and editorial assistance for programming, data organization, analysis, revision, and drafting. The tool was not an author or an independent reviewer. The exact model/version and a complete prompt log were not systematically archived. The author must independently check primary sources, script execution, estimates, references, and conclusions and assume full responsibility for the submitted version. The disclosure and the precise scope of AI use must be confirmed before submission.

## Results

### Coverage and descriptive findings

The extraction comprised 132,256 normalized rows, grouped into 33,064 municipality × four-month period × broad team type combinations. No duplicate keys were identified; all four classification categories were present in each validated group. The crude proportions of Excellent teams increased across the observed periods, but this variation is presented descriptively only because C5 methodology changed and SIAPS data were reprocessed in 2026.

**Table 1. Crude proportion of teams classified as Excellent by four-month period and team type.**

| Period | eSF teams classified | eSF Excellent, n (%) | eAP teams classified | eAP Excellent, n (%) |
|---|---:|---:|---:|---:|
| 2025Q1 | 54,417 | 15,700 (28.9%) | 5,837 | 1,944 (33.3%) |
| 2025Q2 | 54,680 | 18,275 (33.4%) | 5,807 | 2,225 (38.3%) |
| 2025Q3 | 54,961 | 24,156 (44.0%) | 5,859 | 2,634 (45.0%) |
| 2026Q1 | 54,968 | 26,074 (47.4%) | 5,778 | 3,018 (52.2%) |
| 2026Q2 | 54,968 | 29,101 (52.9%) | 5,730 | 3,542 (61.8%) |

The adjusted analysis included 5,543 municipalities and 54,966 eSF teams. Of the 54,968 teams in the descriptive total, two belonged to Boa Esperança do Norte, a municipality without its own census covariates. The eAP analysis included 1,064 municipalities and 5,728 teams; two of the 5,730 teams in the descriptive total also belonged to that municipality and were excluded from adjusted models.

**Table 2. Municipal characteristics in the sample with C5 and available census covariates, 2026Q2.**

| Variable (2022 Census) | Municipalities, n | Mean | SD | Median | P25 | P75 | Minimum–maximum |
|---|---:|---:|---:|---:|---:|---:|---:|
| Median per-capita household income (BRL) | 5,568 | 899.45 | 349.07 | 900.00 | 600.00 | 1,200.00 | 160.00–2,500.00 |
| Mean per-capita household income (BRL) | 5,568 | 1,211.71 | 493.35 | 1,182.62 | 772.49 | 1,520.42 | 288.65–4,299.91 |
| Resident population | 5,568 | 36,467 | 206,555 | 11,065 | 5,226 | 24,426 | 833–11,451,999 |

*Source:* IBGE/SIDRA, 2022 Census. SD: standard deviation; P25/P75: 25th and 75th percentiles. Income values are nominal 2022 amounts.

### Association between income and C5 classification

In the primary model, the median-income spline showed a global association with the municipal proportion of Excellent eSF teams (Wald χ²=53.14; 4 df; p=7.95×10⁻¹¹) and a significant departure from linearity (Wald χ²=43.69; 3 df; p=1.76×10⁻⁹). Adjusted proportions were 78.6% at the 5th percentile (BRL 416.07; 95% CI 76.0–81.1), 74.9% at the 25th percentile (BRL 600.00; 95% CI 72.8–77.1), 63.1% at the median (BRL 900.00; 95% CI 60.6–65.5), 64.2% at the 75th percentile (BRL 1,200.00; 95% CI 61.7–66.8), and 66.8% at the 95th percentile (BRL 1,489.95; 95% CI 63.3–70.3) (Table 3).

**Table 3. Adjusted municipal proportion of eSF teams classified as Excellent by percentiles of median per-capita household income, 2026Q2.**

| Percentile | Median income (nominal 2022 BRL) | Adjusted proportion, % (95% CI) |
|---|---:|---:|
| 5th | 416.07 | 78.6 (76.0–81.1) |
| 25th | 600.00 | 74.9 (72.8–77.1) |
| 50th | 900.00 | 63.1 (60.6–65.5) |
| 75th | 1,200.00 | 64.2 (61.7–66.8) |
| 95th | 1,489.95 | 66.8 (63.3–70.3) |

The relationship was non-linear, with lower predicted proportions around the median of the income distribution than at the evaluated lower and upper extremes. In the eAP stratum, the spline also showed a global association (Wald χ²=29.73; 4 df; p=5.57×10⁻⁶) and departure from linearity (Wald χ²=20.84; 3 df; p=1.14×10⁻⁴), but this finding is exploratory because types 70 and 76 cannot be distinguished.

In the linear eSF models, median income showed an OR of 0.88 per standard deviation (95% CI 0.81–0.96; p=0.0035), and mean income an OR of 0.90 (95% CI 0.83–0.97; p=0.0071). The grouped-binomial model showed an OR of 0.73 for median income (95% CI 0.61–0.88; p=0.00065), but Pearson dispersion was 4.29, indicating substantial overdispersion. This model was retained only as an estimand sensitivity analysis.

## Discussion

This exploratory cross-sectional analysis identified a non-linear ecological association between municipal median per-capita household income and the proportion of eSF teams classified as Excellent by C5/SIAPS in 2026Q2. Adjusted predictions decreased from the lower end of the income distribution toward the median and rose moderately at the upper end. The results therefore do not support a simple monotonic relationship in which higher municipal income necessarily corresponds to a higher proportion of Excellent teams.

The finding should be interpreted in the context of previous studies documenting territorial socioeconomic inequalities in PHC performance [2–6]. The non-linear pattern may reflect unmeasured factors, including local service organization, professional availability and team composition, record quality, and differences in administrative capacity. Adjustment for macroregion and population does not eliminate residual confounding. The exposure is a municipal income-level measure from the 2022 Census, not an income-inequality measure, and may not represent economic conditions in 2026.

C5 measures care practices recorded by teams for people with hypertension linked to those teams. It does not measure individual blood-pressure control, treatment adherence, or cardiovascular events. Interpretation is further limited by changes to the professional categories eligible for records in June 2026 and SIAPS 2.2 reprocessing of 2026Q2, whose specific effect on C5 was not detailed. Because no pre-reprocessing snapshot exists and the publicly available source does not identify the algorithm version applied to each period, historical periods were compared descriptively only.

Additional limitations include the ecological design, census income estimates subject to sampling error, missing municipality-specific covariates for a municipality created after the 2022 Census, inability to distinguish eAP types 70 and 76, and selection of the spline after data inspection. Confidence intervals do not explicitly account for spatial dependence or residual correlation among municipalities in the same federative unit. The grouped-binomial model showed overdispersion and was used only as a sensitivity analysis. Thus, p-values and confidence intervals are exploratory and require validation using an extraction generated under a harmonized methodology.

The main contribution is an examination of a specific association between municipal economic context and hypertension-care team classifications, rather than a municipal ranking alone. Future studies should use series recalculated under a uniform methodology, documentation of the version applied to each reporting period, and additional quality and blood-pressure-control outcomes not measured by C5.

The public 2026Q2 C5/SIAPS snapshot showed a non-linear ecological association between municipal median per-capita household income and the proportion of eSF teams classified as Excellent. The finding is exploratory and does not establish causality or individual blood-pressure control. Methodological changes and SIAPS reprocessing prevent interpreting differences across periods as a confirmed trend in care.

## Data availability

Public aggregated data, derived datasets, scripts, manifests, hashes, and results are available in the project repository: https://github.com/sunxsaturn/Hypertension-Primary-Care-Study. No individual-level data or personal identifiers were included. A frozen version of the datasets, code, and metadata should be deposited in a repository with a DOI before submission.

## Use of generative artificial intelligence

The author reports using ChatGPT as technical and editorial assistance for programming, data organization, statistical analysis, revision, and drafting. AI was not an author and did not replace human review. It should not be treated as a primary source. The author must independently verify sources, references, scripts, results, and conclusions and confirm the full scope of AI use before submission.

## References

1. Ministry of Health (BR). Secretariat of Primary Health Care. Methodological Note C5 — Care for People with Hypertension. Published Sep 23, 2025; updated Oct 2, 2026. Available from: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view

2. Kovacs R, Barreto JOM, da Silva EN, Borghi J, Kristensen SR, Costa DRT, et al. Socioeconomic inequalities in the quality of primary care under Brazil's national pay-for-performance programme: a longitudinal study of family health teams. Lancet Glob Health. 2021;9(3):e331–e339. doi:10.1016/S2214-109X(20)30480-0.

3. Souza CDF, Nascimento ALO, Souza CAJ, Machado MF, Araújo MDP, Wanderley RA, et al. Primary care performance measurement in Brazil (Previne Brasil Program), 2022–2023. BMC Health Serv Res. 2024;24:949. doi:10.1186/s12913-024-11409-x.

4. Facchini LA, Tomasi E, Thumé E, Nedel FB, Venturin B, Flores-Quispe MDP, et al. Completeness of care provision and inequalities in care for people with hypertension, diabetes, and obesity: an analysis of the Brazilian National Basic Health Units Census. Cad Saude Publica. 2026;42(Suppl 2):e00239325. doi:10.1590/0102-311XEN239325.

5. Melo HC, Barros RD. Prevent Brazil Program: trend in primary health care indicators after performance-based financing. Cad Saude Publica. 2026;42:e00210825. doi:10.1590/0102-311XEN210825.

6. Albuquerque PVC, Tomasi E. Assessing hypertension care quality in Brazil: gender, race, and socioeconomic intersection in public and private services, 2013 and 2019 national health surveys. BMC Health Serv Res. 2024;24:939. doi:10.1186/s12913-024-11358-5.

7. Ministry of Health (BR). SIAPS — Version 2.2. Release date: Nov 23, 2026. Data reprocessing for PHC Co-Financing components for the second four-month period of 2026. Available from: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-2-0/

8. Brazilian Institute of Geography and Statistics. SIDRA: Table 10295 — per-capita household income. 2022 Census. Available from: https://sidra.ibge.gov.br/tabela/10295.

9. Brazilian Institute of Geography and Statistics. SIDRA: Table 4709 — resident population. 2022 Census. Available from: https://sidra.ibge.gov.br/tabela/4709.

10. Papke LE, Wooldridge JM. Econometric methods for fractional response variables with an application to 401(k) plan participation rates. J Appl Econometrics. 1996;11(6):619–632. doi:10.1002/(SICI)1099-1255(199611)11:6<619::AID-JAE418>3.0.CO;2-1.

11. Brazil. National Health Council. Resolution No. 674, May 6, 2022. Classification of research and processing of research protocols in the CEP/CONEP System. Available from: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf.

12. Brazil. National Research Ethics Commission. Circular Letter No. 12/2023/CONEP/SECNS/DGIP/SE/MS, July 27, 2023. Guidance on implementation of Article 26 of National Health Council Resolution No. 674/2022. Available from: https://www.gov.br/conselho-nacional-de-saude/pt-br/camaras-tecnicas-e-comissoes/conep/legislacao/oficios-circulares/oficio-circular-no-12-de-27-de-julho-de-2023.pdf/view.

13. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453–1457. doi:10.1016/S0140-6736(07)61602-X.

14. Benchimol EI, Smeeth L, Guttmann A, Harron K, Moher D, Petersen I, et al. The REporting of studies Conducted using Observational Routinely-collected health Data (RECORD) statement. PLoS Med. 2015;12(10):e1001885. doi:10.1371/journal.pmed.1001885.
