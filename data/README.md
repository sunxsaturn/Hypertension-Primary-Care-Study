# Dados

Somente fontes públicas e dados agregados. São proibidos dados individuais, nominais, prontuários, identificadores de cidadãos/equipes ou arquivos restritos.

- raw/: extratos públicos originais, preservados sem alteração e comprimidos.
- processed/: bases agregadas derivadas por scripts versionados.
- metadata/: fonte, filtros, datas, versões, inventário e SHA-256.

## SIAPS C5

A coleta usa a API pública de avaliação quadrimestral do SIAPS, filtrando coTipoIndicador=104 e o indicador “Cuidado da Pessoa com Hipertensão”. As consultas são feitas por um quadrimestre e uma UF, sem autenticação ou identificadores pessoais/de equipe. Um período só é aceito quando as 27 UFs respondem com sucesso.

O arquivo data/processed/c5_municipio_quadrimestre.csv contém município IBGE, nome, UF, região, quadrimestre, tipo de equipe, classificação e contagem de equipes. Cada grupo município × período × tipo contém quatro linhas para Ótimo, Bom, Suficiente e Regular, inclusive contagens zero explícitas.

Os arquivos gzip e seus hashes estão em data/raw/; o manifesto está em data/metadata/siaps_c5_manifest.json. Ausência de observação nunca é convertida em zero.

## Covariáveis IBGE

- SIDRA 10295: rendimento domiciliar per capita mediano (13534) e médio (13431), 2022.
- SIDRA 4709: população residente (93), 2022.
- A vinculação é feita por código IBGE de sete dígitos.
- Municípios criados após o Censo 2022 não recebem covariáveis imputadas ou emprestadas.

## Interpretação

O C5 representa classificação de equipes baseada em práticas registradas. Não representa controle pressórico individual, prevalência de hipertensão ou eventos cardiovasculares. eSF e eAP são estratificadas nas análises.
