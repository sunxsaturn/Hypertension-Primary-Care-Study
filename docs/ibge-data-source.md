# Fonte socioeconômica municipal — IBGE/SIDRA

## Fonte candidata

SIDRA, tabela 10301 — Índice de Gini da distribuição do rendimento domiciliar per capita mensal dos moradores em domicílios particulares permanentes ocupados, excluindo pensionistas, empregados domésticos e seus parentes.

- Pesquisa: Censo Demográfico 2022.
- Período: 2022.
- Geografia pretendida: Município (N6).
- Página da tabela: https://sidra.ibge.gov.br/tabela/10301
- Página geral do Censo 2022 / Trabalho e Rendimento: https://www.ibge.gov.br/estatisticas/Sociais/populacao/22827-censo-demografico-2022.html?edicao=44663

## Limitação importante

O IBGE descreve a divulgação de Trabalho e Rendimento do Censo 2022 como resultados preliminares da amostra, com desagregação municipal. A metodologia de expansão da amostra e o controle de confidencialidade precisam ser considerados. O Gini municipal será tratado como medida contextual de 2022, e sua cobertura/missingness será documentada.

## Coleta automatizada

O script scripts/collect_ibge_gini.py usa a API pública oficial SIDRA Direct para consultar todos os municípios (N6), tabela 10301, período 2022, todas as variáveis. O ID da variável cujo rótulo contém “Gini” é identificado pelo cabeçalho oficial da resposta para evitar pressupor colunas ou IDs.
1. obter a resposta pública da tabela 10301 para localidades N6, período 2022 e variável 13418;
2. verificar o ID 13418 e o rótulo Gini pelo cabeçalho retornado pela SIDRA;
3. guardar a resposta JSON bruta;
4. produzir CSV municipal normalizado;
5. gravar manifesto com URL, data de extração, ID da variável, cobertura e SHA-256.

O script falha se a tabela retornar múltiplas variáveis Gini, classificações inesperadas, códigos municipais inválidos ou valores fora do intervalo [0,1]. Não substitui ausências por zero.

## Compatibilidade

A ligação com SIAPS ocorrerá exclusivamente pelo código municipal IBGE de sete dígitos. Não haverá junção por nome de município.
