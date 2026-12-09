# Registro de fontes de dados

**Atualizado em 2026-12-09 (horário de Brasília).**

| Fonte | Uso | Granularidade | Situação |
|---|---|---|---|
| SIAPS — avaliação quadrimestral pública | Desfecho C5: contagens nas quatro classificações | Município × quadrimestre × tipo de equipe | Coleta pública validada em 2025Q1, Q2, Q3, 2026Q1 e Q2; 27/27 UFs respondentes por período; 135 extratos gzip, manifesto e SHA-256 versionados. |
| Nota Metodológica C5 — Ministério da Saúde | Definição e interpretação | Equipe; avaliação quadrimestral | Define quatro práticas de igual peso e regra específica para eAP tipo 76 quanto à visita domiciliar. A versão oficial aplicável a cada quadrimestre deve ser conferida. |
| IBGE/SIDRA — tabela 10295 | Rendimento mediano (principal) e médio (sensibilidade) | Município N6, Censo 2022; variáveis 13534 e 13431 | Coleta validada para 5.570 municípios; JSON/CSV e manifesto versionados. Valores nominais de julho de 2022, derivados do questionário da amostra. |
| IBGE/SIDRA — tabela 4709 | População residente contextual | Município N6, Censo 2022; variável 93 | Coleta validada para 5.570 municípios. Não representa estimativa de 2025–2026. |
| Resolução CNS nº 674/2022 e Ofício Circular CONEP nº 12/2023 | Enquadramento ético | Protocolo e procedimentos | Aplicação do art. 26 depende de uso exclusivo de informação pública/agregada sem identificação individual; não é aprovação emitida por CEP/CONEP. |

## SIAPS C5 — proveniência e aquisição

- Tela pública: https://siaps.saude.gov.br/publico/painel-avaliacao-quadrimestre
- Endpoint público: POST https://apisiaps.saude.gov.br/api/public/componente/indicador-quadrimestre/filtro
- Código do indicador: coTipoIndicador=104, rótulo “Cuidado da Pessoa com Hipertensão”.
- Requisições separadas por quadrimestre e UF; sem autenticação, cookies ou credenciais.
- Um período é aceito somente quando as 27 UFs respondem com sucesso.
- Dados brutos: data/raw/siaps_c5_public_<período>_<UF>_*.json.gz.
- Base processada: data/processed/c5_municipio_quadrimestre.csv.
- Manifesto: data/metadata/siaps_c5_manifest.json.

A coleta registrada em 2026-12-09 contém 135 extratos (27 UFs × 5 quadrimestres), 132.256 linhas normalizadas e união de 5.570 códigos municipais. O manifesto declara ausência de dados individuais e identificadores de equipe. A validação estrutural encontrou quatro categorias por grupo, nenhuma chave duplicada e contagens não negativas e inteiras.

## Vinculação e municípios pós-Censo

A API SIAPS utiliza código municipal de seis dígitos, mapeado para o código IBGE de sete dígitos por tabela municipal pública. Boa Esperança do Norte (MT), criada após o Censo 2022, permanece nas descrições C5, mas não possui covariáveis municipais de renda/população de 2022. Seis grupos (três quadrimestres × eSF/eAP) são excluídos apenas dos modelos que exigem essas covariáveis. Nenhum valor de outro município é atribuído.

## Limites de mensuração

- O C5 resume práticas assistenciais registradas para equipes; não mede pressão controlada individual, prevalência ou evento cardiovascular.
- Classificações são contagens de equipes e podem sofrer reprocessamentos ou mudanças metodológicas.
- eSF e eAP serão analisadas separadamente, considerando a regra específica da eAP tipo 76.
- Ausência de observação não equivale a zero equipes ou zero desempenho.
- Rendimento mediano/médio caracteriza nível de renda, não desigualdade. O Gini da SIDRA 10301 não possui nível municipal e não é usado.

## Links oficiais

1. Painel público SIAPS/e-Gestor APS: https://relatorioaps.saude.gov.br/
2. Painel público SIAPS: https://siaps.saude.gov.br/publico
3. Manual SIAPS — Cofinanciamento da APS: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/cofinanciamento/
4. Nota Metodológica C5: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view
5. IBGE/SIDRA tabela 10295: https://sidra.ibge.gov.br/tabela/10295
6. IBGE/SIDRA tabela 4709: https://sidra.ibge.gov.br/tabela/4709
7. Resolução CNS nº 674/2022: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf
8. Ofício Circular CONEP nº 12/2023: https://www.gov.br/conselho-nacional-de-saude/pt-br/camaras-tecnicas-e-comissoes/conep/legislacao/oficios-circulares/oficio-circular-no-12-de-27-de-julho-de-2023.pdf

## Renda e população

Rendimento per capita mediano (13534) é a exposição principal; o médio (13431), análise de sensibilidade. Ambos são valores nominais de 2022 sujeitos à precisão amostral. População residente de 2022 caracteriza porte municipal e ajuste contextual, nunca é denominador do C5 nem estimativa de 2025–2026.


## Comparabilidade temporal e versões do SIAPS — atualização de 2026-12-09

A série utilizada neste estudo é uma **extração retrospectiva única** em 09/12/2026 para cinco quadrimestres históricos. O SIAPS incorporou o indicador C5 na versão 1.3, liberada em 25/11/2025. A versão 1.7, de 19/03/2026, documentou correções na exibição de dados relacionados ao C5; a versão 2.0.2, de 02/09/2026, corrigiu a apresentação de equipes avaliadas no acesso público da Avaliação do Quadrimestre.

Esses registros de versão documentam alterações no sistema e na apresentação dos dados, mas não provam necessariamente mudança nos critérios de pontuação do indicador. Como o projeto não dispõe de snapshots arquivados do painel em cada data de publicação original, não é possível medir se valores históricos foram reprocessados ou se a cobertura exibida mudou. Assim, diferenças entre quadrimestres são descritas como diferenças nas classificações recuperadas na extração de dezembro de 2026, e não como tendência confirmada de melhoria do cuidado.

Referências oficiais de versão:
- SIAPS 1.3, 25/11/2025: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-1-3/
- SIAPS 1.7, 19/03/2026: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-1-7/
- SIAPS 2.0.2, 02/09/2026: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-2-0/
- Nota Metodológica C5 atualizada em 02/10/2026: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view

A limitação de comparabilidade deve constar no resumo, métodos, discussão e conclusão de qualquer manuscrito derivado desta série.


## Atualização — SIAPS 2.2 e snapshot pós-reprocessamento (09/12/2026)

A versão 2.2 do SIAPS foi liberada em 23/11/2026 e registrou reprocessamento dos dados dos componentes do Cofinanciamento da APS referentes ao segundo quadrimestre de 2026. A documentação pública não especifica separadamente se, nem em que magnitude, as contagens do C5 foram alteradas. A coleta deste projeto ocorreu em 09/12/2026, portanto após o reprocessamento. O conjunto armazenado é o retrato público pós-versão 2.2; não há snapshot pré-reprocessamento no repositório para quantificar diferenças. Essa incerteza deve ser declarada e impede interpretação de mudanças entre períodos como tendência real.

Fonte oficial: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-2-0/ (versão 2.2, liberada em 23/11/2026).
