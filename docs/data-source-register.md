# Registro de fontes de dados

**Atualizado em 2026-12-08 (horário de Brasília).** O registro diferencia fontes oficialmente documentadas, dados efetivamente coletados e etapas ainda bloqueadas.

| Fonte | Uso previsto | Granularidade e referência | Situação verificada | Próxima ação |
|---|---|---|---|---|
| SIAPS — Cofinanciamento da APS, relatório Qualidade – Conceito Obtido por Indicador | Desfecho C5: contagens de equipes por classificação | Município × quadrimestre × tipo amplo de equipe (eSF/eAP) | Coleta pública automatizada concluída para 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2. Todas as 27 UFs responderam em cada período; 132.256 linhas normalizadas e 135 arquivos brutos C5 gzip, com manifesto/hash. Validação do repositório e do conjunto passaram | Executar análise descritiva/inferencial reproduzível; investigar comparabilidade e reprocessamentos da fonte |
| Nota Metodológica C5 — Ministério da Saúde | Definição do desfecho | Equipe/INE; avaliação quadrimestral | Nota oficial vigente localizada; quatro práticas de peso igual e exceção de visita domiciliar para eAP tipo 76 | Arquivar a versão exata utilizada e conferir mudanças entre períodos |
| IBGE/SIDRA — tabela 10295 | Exposição socioeconômica: rendimento domiciliar per capita mediano e médio | Município N6, Censo 2022; variáveis 13534 e 13431; categorias totais | Coleta via API pública validada: 5.570 municípios, sem valores ausentes nas duas variáveis; JSON bruto, CSV e manifesto com SHA-256 versionados | Descrever erro amostral e limitações dos valores municipais |
| IBGE/SIDRA — tabela 4709 | Caracterização do porte municipal | Município N6, Censo 2022; variável 93 | Coleta via API pública validada: 5.570 municípios; JSON bruto, CSV e manifesto com SHA-256 versionados | Descrever que o dado de 2022 não equivale à população estimada de 2025–2026 |
| Base municipal IBGE harmonizada | Junção de renda e população; região/UF | 5.570 municípios; chave código IBGE de sete dígitos | Arquivo processado e manifesto gerados por script; cobertura de renda e população coincidente | Usar apenas como covariáveis contextuais candidatas, após definir o modelo |
| Resolução CNS nº 674/2022 e Ofício Circular CONEP nº 12/2023 | Enquadramento ético | Art. 26, incisos II e V | Texto oficial localizado; o enquadramento depende de o estudo permanecer integralmente público e agregado | Confirmar requisitos de cada fonte e exigências documentais da revista; não declarar aprovação ou dispensa formal sem base |

## Links oficiais

1. Painel público e-Gestor APS: https://relatorioaps.saude.gov.br/
2. Manual SIAPS — Cofinanciamento da APS: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/cofinanciamento/
3. Página pública do SIAPS: https://siaps.saude.gov.br/publico
4. Nota Metodológica C5: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view
5. IBGE/SIDRA tabela 10295 — rendimento: https://sidra.ibge.gov.br/tabela/10295
6. IBGE/SIDRA tabela 4709 — população: https://sidra.ibge.gov.br/tabela/4709
7. Resolução CNS nº 674/2022: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf
8. Ofício Circular CONEP nº 12/2023: https://www.gov.br/conselho-nacional-de-saude/pt-br/camaras-tecnicas-e-comissoes/conep/legislacao/oficios-circulares/oficio-circular-no-12-de-27-de-julho-de-2023.pdf

## Limites de mensuração do C5

- O C5 resume práticas assistenciais registradas para pessoas com hipertensão vinculadas a equipes; não mede pressão arterial controlada de cada pessoa.
- O painel considera equipes válidas para o componente e o resultado pode ser reprocessado.
- As quatro classificações devem ser verificadas como exaustivas e mutuamente exclusivas antes de calcular o denominador.
- A regra de visita domiciliar difere para eAP tipo 76; eSF e eAP não serão combinadas sem justificativa.

## Renda e população municipal

O Gini da tabela SIDRA 10301 não possui nível municipal e foi excluído da pergunta. Rendimento mediano e médio são medidas de nível de renda, não de desigualdade. Ambos são valores nominais de 2022 derivados do questionário da amostra do Censo, sujeitos a limitações de precisão.

A população residente de 2022 é usada para caracterizar o porte municipal e avaliar ajuste contextual. Não será confundida com estimativa populacional de 2025–2026 nem utilizada como denominador do indicador C5.

## Integridade e proveniência

Os arquivos brutos devem permanecer inalterados. Para cada coleta, conservar URL, data/hora, filtros, versão da fonte, nome do arquivo e SHA-256. Dados ausentes permanecem ausentes; ausência de observação C5 nunca será convertida em zero. É proibido adicionar microdados, prontuários, listas nominais ou identificadores pessoais.


## SIAPS C5 public API — five-period acquisition validated

- Tela pública: https://siaps.saude.gov.br/publico/painel-avaliacao-quadrimestre
- Endpoint público: `POST https://apisiaps.saude.gov.br/api/public/componente/indicador-quadrimestre/filtro`
- Indicador: C5, código 104, rótulo “Cuidado da Pessoa com Hipertensão”.
- Coleta concluída em 2026-12-09 para 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2.
- Todas as 27 UFs responderam em cada quadrimestre; nenhum estado ficou sem resposta nem sem registros C5.
- Municípios com C5 por período: 5.567; 5.569; 5.568; 5.570; e 5.569, respectivamente.
- Arquivo processado: `data/processed/c5_municipio_quadrimestre.csv`, com 132.256 linhas normalizadas e SHA-256 no manifesto.
- Foram preservados 135 arquivos de origem C5 comprimidos em gzip (27 UFs × 5 quadrimestres), com filtros, respostas HTTP, contagens e hashes no manifesto `data/metadata/siaps_c5_manifest.json`.
- Boa Esperança do Norte (MT; IBGE 5101837), município criado em 2025, é mantido nas contagens C5; nenhuma covariável municipal do Censo 2022 foi imputada para ele.
- A dimensão agregada distingue eSF/eAP, mas não demonstrou separar os subtipos de eAP 70 e 76.
- A validação do repositório e a validação estrutural do arquivo processado foram concluídas com sucesso. A análise estatística sobre os dados reais está em andamento; nenhum resultado inferencial foi validado ainda.

## SIAPS acquisition — state-partitioned
The national no-UF request previously returned an approximately 42 MB response for 2025Q1 and timed out for 2025Q2. The current collector partitions requests into one quadrimester × one UF, uses six concurrent public requests, records all 27 state responses and retries transient HTTP failures. Each response is reduced to C5 rows and stored as a deterministic gzip-compressed JSON extract. A quadrimester is committed only if all 27 UFs responded successfully; an empty C5 array is recorded as zero returned rows for that state, never converted into municipality-level zero counts.


## Decisão de comparabilidade C5 — 2026-12-09

A Nota Metodológica C5 vigente, assinada em 19/06/2026 e 21/06/2026, ampliou a elegibilidade de CBOs para pressão arterial e antropometria e retirou o CBO 5151-05 da regra específica de aferição da pressão. Como 2026Q2 cobre maio–agosto de 2026 e a API não informa a versão da regra aplicada por quadrimestre, os cinco períodos coletados não serão analisados como série longitudinal. As diferenças serão apenas descritivas. A associação com renda será transversal no retrato público 2026Q2, explicitamente exploratória. Ver docs/temporal-comparability-review.md.
