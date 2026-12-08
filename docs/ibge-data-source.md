# Fonte socioeconômica municipal — IBGE/SIDRA

## Fonte selecionada

**SIDRA tabela 10295 — rendimento domiciliar mensal per capita, médio e mediano**, Censo Demográfico 2022.

- Variável 13534: valor do rendimento nominal mediano mensal domiciliar per capita.
- Variável 13431: valor do rendimento nominal médio mensal domiciliar per capita.
- Período: 2022.
- Geografia: município (N6; 5.570 localidades, conforme metadados da tabela).
- Categorias selecionadas: Total para sexo (classificação 2, código 6794), cor ou raça (classificação 86, código 95251) e grupo de idade (classificação 58, código 95253).
- Unidade: reais nominais de julho de 2022.
- Página SIDRA: https://sidra.ibge.gov.br/tabela/10295
- Endpoint API planejado: `https://apisidra.ibge.gov.br/values/t/10295/n6/all/v/13431,13534/p/2022/c2/6794/c86/95251/c58/95253`

## Interpretação e limites

A variável mediana será a exposição principal por ser menos sensível a valores extremos que a média. A média será complementar/sensibilidade. Ambas medem **nível de rendimento**, não desigualdade de renda.

A tabela usa dados do questionário da amostra do Censo 2022. O erro amostral municipal e valores ausentes serão documentados. Os valores são nominais, sem atualização monetária; não serão comparados com séries de outro ano sem deflação.

## Coleta automatizada

O script `scripts/collect_ibge_income.py`:
1. consulta a API pública SIDRA para as variáveis 13431 e 13534;
2. filtra explicitamente as categorias totais de sexo, cor/raça e grupo de idade;
3. valida código IBGE municipal, período, classificações, rótulos das variáveis e valores não negativos;
4. preserva o JSON bruto e gera CSV municipal;
5. gera manifesto com URL, data, total de municípios, ausências e SHA-256.

A coleta só será considerada validada quando o GitHub Actions concluir sem erro e o manifesto confirmar cobertura e ausências observadas.
