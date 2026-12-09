# Dados

Somente dados públicos e agregados. Nunca adicionar dados individuais, nominais, prontuários, identificadores de cidadãos ou arquivos restritos.

- raw/: cópias imutáveis dos arquivos públicos originais, quando licenças e tamanho permitirem.
- processed/: dados agregados derivados por scripts.
- metadata/: origem, filtros, data/hora, versão da fonte e SHA-256.

## Esquema normalizado esperado
O arquivo `data/processed/c5_municipio_quadrimestre.csv`, coletado para cinco quadrimestres, contém:
- municipality_ibge_code: código municipal IBGE de sete dígitos.
- municipality_name: nome do município.
- uf: sigla da UF.
- region: macrorregião.
- quadrimester: quadrimestre SIAPS.
- team_type: tipo de equipe informado na exportação.
- classification: Regular, Suficiente, Bom ou Ótimo.
- team_count: contagem inteira não negativa de equipes.

Esse é o esquema normalizado processado. O arquivo contém 132.256 linhas e foi validado; ausência de observação de município em determinado período continua sendo ausência, não zero.


## Dados socioeconômicos
A coleta SIDRA 10295 deverá gerar `data/processed/ibge_municipal_household_income_2022.csv` com:
- municipality_ibge_code
- municipality_name
- median_household_income_pc_2022_brl_nominal
- mean_household_income_pc_2022_brl_nominal

Valores ausentes devem permanecer vazios, nunca convertidos em zero. A unidade é BRL nominal, referência 2022.


## C5 dataset

The collector `scripts/collect_siaps_c5.py` queries the public SIAPS consolidated quarterly assessment endpoint. It keeps only `conceitoPorIndicadorQualidade` rows where `coTipoIndicador=104` and the indicator label is "Cuidado da Pessoa com Hipertensão".

The public SIAPS API uses a six-digit municipality code. It is mapped to the official seven-digit IBGE code using the unique six-digit prefix in the public 2022 municipal covariate table. Missing or ambiguous matches stop the collection.

Processed file: `data/processed/c5_municipio_quadrimestre.csv`

Each municipality × quadrimester × team type has exactly four rows: Ótimo, Bom, Suficiente, and Regular, including explicit zero counts. This enables completeness checks and grouped-binomial analyses without interpreting missing data as zero.

Raw public aggregate API responses are stored in `data/raw/`; the retrieval manifest and hashes are stored in `data/metadata/siaps_c5_manifest.json`. Patient records and CNES/INE identifiers are prohibited.


### SIAPS raw C5 files
Raw responses are partitioned by state and quadrimester, filtered to the public C5 classification array, and stored as gzip-compressed JSON. Every state request is recorded in the SIAPS manifest. A state with a successful response and no valid C5 rows is documented as having no returned rows; missing states or failed HTTP requests stop the entire period and are not imputed.
