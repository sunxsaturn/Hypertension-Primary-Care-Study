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
