# Dados

Somente dados públicos e agregados. Nunca adicionar dados individuais, nominais, prontuários, identificadores de cidadãos ou arquivos restritos.

- raw/: cópias imutáveis dos arquivos públicos originais, quando licenças e tamanho permitirem.
- processed/: dados agregados derivados por scripts.
- metadata/: origem, filtros, data/hora, versão da fonte e SHA-256.

## Esquema normalizado esperado
O arquivo futuro data/processed/c5_municipio_quadrimestre.csv deverá conter:
- municipality_ibge_code: código municipal IBGE de sete dígitos.
- municipality_name: nome do município.
- uf: sigla da UF.
- region: macrorregião.
- quadrimester: quadrimestre SIAPS.
- team_type: tipo de equipe informado na exportação.
- classification: Regular, Suficiente, Bom ou Ótimo.
- team_count: contagem inteira não negativa de equipes.

Esse é o esquema de destino, não uma afirmação de que o arquivo público já usa esses nomes. O adaptador será definido após inspeção de um arquivo oficial real. Ausência não significa zero.


## Dados socioeconômicos
A coleta SIDRA 10295 deverá gerar `data/processed/ibge_municipal_household_income_2022.csv` com:
- municipality_ibge_code
- municipality_name
- median_household_income_pc_2022_brl_nominal
- mean_household_income_pc_2022_brl_nominal

Valores ausentes devem permanecer vazios, nunca convertidos em zero. A unidade é BRL nominal, referência 2022.


## C5 dataset

The collector `scripts/collect_siaps_c5.py` queries the public SIAPS consolidated quarterly assessment endpoint. It keeps only `conceitoPorIndicadorQualidade` rows where `coTipoIndicador=104` and the indicator label is "Cuidado da Pessoa com Hipertensão".

The public SIAPS API uses a six-digit municipality code. It is mapped to the official seven-digit IBGE code using the unique six-digit prefix in the public 2022 municipal covariate table. Missing or ambiguous matches stop the collection, except for explicitly verified municipalities created after the 2022 Census. Boa Esperança do Norte (MT; 5101837), created in 2025, is retained in C5 descriptive data with its current IBGE code but has no 2022 income/population imputed. It is excluded only from models requiring those 2022 covariates. Other unmatched codes remain fatal errors.

Processed file: `data/processed/c5_municipio_quadrimestre.csv`

Each municipality × quadrimester × team type has exactly four rows: Ótimo, Bom, Suficiente, and Regular, including explicit zero counts. This enables completeness checks and grouped-binomial analyses without interpreting missing data as zero.

Raw public aggregate API responses are stored in `data/raw/`; the retrieval manifest and hashes are stored in `data/metadata/siaps_c5_manifest.json`. Patient records and CNES/INE identifiers are prohibited.
