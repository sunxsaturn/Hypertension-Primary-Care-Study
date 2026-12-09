# Fonte municipal de população — IBGE/SIDRA

## Fonte selecionada
**SIDRA tabela 4709 — População residente, variação absoluta e taxa de crescimento**, Censo Demográfico 2022.

- Variável 93: População residente.
- Período: 2022.
- Geografia: município (N6).
- Endpoint da API: `https://apisidra.ibge.gov.br/values/t/4709/n6/all/v/93/p/2022`.
- Página SIDRA: https://sidra.ibge.gov.br/tabela/4709

## Interpretação
A população do Censo 2022 será utilizada para caracterização do porte municipal e ajuste contextual. Ela não substitui população estimada para o meio do período 2025–2026. Caso o número de equipes C5 seja usado como denominador, não o substituiremos por população residente.

## Coleta
O script `scripts/collect_ibge_population.py`:
1. consulta a API pública SIDRA;
2. confirma variável 93, ano 2022 e nível territorial municipal N6;
3. valida códigos IBGE, ausência de valores e duplicações;
4. preserva JSON bruto, gera CSV processado e manifesto de SHA-256;
5. exige cobertura nacional mínima antes de aceitar a coleta.

A junção com rendimento mediano e médio é realizada por `scripts/prepare_ibge_covariates.py`, usando exclusivamente o código IBGE de sete dígitos.
