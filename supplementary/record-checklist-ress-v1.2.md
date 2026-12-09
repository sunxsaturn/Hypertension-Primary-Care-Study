# Checklist RECORD — dados de rotina do SIAPS

**Manuscrito:** `manuscript/pt-BR/artigo-RESS-v1.2-submissao-cega.md`  
**Status:** avaliação preliminar de aplicabilidade; não substitui a checklist oficial preenchida pelo autor. Como o estudo usa contagens públicas agregadas de um sistema de informação de saúde, os itens RECORD são pertinentes.

| Item RECORD | Requisito resumido | Localização atual | Situação |
|---|---|---|---|
| 1.1 | Identificar o tipo/base de dados no título ou resumo | Resumo; Métodos | Parcial: SIAPS e C5 identificados no resumo; título não usa sigla por regra editorial |
| 1.2 | Região geográfica e período | Título; Resumo | Atendido: Brasil, 2026Q2 |
| 1.3 | Informar vinculação entre bases, se realizada | Métodos — Fontes | Atendido: vinculação por código IBGE entre C5 e SIDRA |
| 6.1 | Descrever seleção da população e códigos/algoritmos | Métodos; Resultados | Parcial: código C5 104 e classes descritos; critérios completos e filtros devem ser reconciliados com manifesto |
| 7.1 | Disponibilizar códigos/algoritmos de classificação de variáveis | Métodos; repositório | Parcial: indicador C5 e categorias descritos; vincular versão oficial da nota e preservar filtros/códigos de consulta |
| 12.1 | Descrever grau de acesso à base | Métodos — Fontes | Atendido: apenas endpoint e dados públicos agregados; sem credencial privilegiada |
| 12.2 | Descrever limpeza e processamento | Métodos; repositório | Parcial: 132.256 linhas, manifestos, hashes e validações descritos; expandir etapas conforme scripts |
| 12.3 | Descrever vinculação e qualidade da vinculação | Métodos — Fontes | Parcial: código municipal IBGE de sete dígitos; acrescentar detalhes do crosswalk e perdas, se pertinentes |
| 13.1 | Detalhar seleção da população, filtros e disponibilidade | Resultados — Cobertura | Parcial: contagens finais e exclusão de município sem covariáveis descritas; preparar fluxograma |
| 19.1 | Discutir limitações do uso de dados não coletados para pesquisa | Discussão | Atendido: qualidade/completude de registros, regras metodológicas e reprocessamento |
| 22.1 | Informar acesso aos dados, listas/códigos e scripts | Disponibilidade de dados | Parcial: GitHub informado; criar depósito congelado com DOI e resolver risco de anonimato antes da submissão |

## Reconciliação de denominadores

A diferença entre os totais descritivos de 2026Q2 (54.968 eSF; 5.730 eAP) e os denominadores dos modelos (54.966 eSF; 5.728 eAP) foi reconciliada com os dados processados: Boa Esperança do Norte tinha duas equipes eSF e duas eAP no período, mas não tinha covariáveis próprias do Censo 2022. As quatro equipes foram mantidas nas descrições e excluídas apenas dos modelos ajustados. O manuscrito cego e a tradução inglesa explicam explicitamente essa diferença.

## Ações RECORD pendentes

1. Conferir a consulta bruta ao SIAPS e registrar parâmetros, endpoints, filtros e definições de elegibilidade de forma integral.
2. Garantir que o manifesto e os scripts públicos estejam sincronizados com as contagens do manuscrito.
3. Documentar crosswalk IBGE e avaliação da qualidade da vinculação municipal.
4. Preparar fluxograma de seleção dos municípios para eSF/eAP.
5. Depositar versão congelada dos dados agregados, scripts e metadados em repositório persistente com DOI.
6. Preencher a checklist oficial RECORD e indicar páginas/linhas após a conversão final.

**Referência:** Benchimol EI, Smeeth L, Guttmann A, Harron K, Moher D, Petersen I, et al. The RECORD statement. PLoS Med. 2015;12(10):e1001885. doi:10.1371/journal.pmed.1001885.

