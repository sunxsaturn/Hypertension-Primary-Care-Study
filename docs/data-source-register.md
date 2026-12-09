# Registro de fontes de dados

**Atualizado em 2026-12-08 (horário de Brasília).** O registro diferencia fontes oficialmente documentadas, dados efetivamente coletados e etapas ainda bloqueadas.

| Fonte | Uso previsto | Granularidade e referência | Situação verificada | Próxima ação |
|---|---|---|---|---|
| SIAPS — Cofinanciamento da APS, relatório Qualidade – Conceito Obtido por Indicador | Desfecho C5: contagens de equipes por classificação | Município × quadrimestre × tipo de equipe, conforme manual público | Manual documenta filtros e exportação CSV/XLSX. Catálogo público inspecionado identifica C5 como indicador 104 e lista quadrimestres de 2025–2026. A consulta direta testada pelo navegador automatizado falhou e nenhum CSV/XLSX C5 foi validado/arquivado | Obter exportação pública real, registrar filtros, data, URL, esquema, cobertura e SHA-256 |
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


## SIAPS C5 public aggregate API — identified; longitudinal collection pending

- Tela pública: https://siaps.saude.gov.br/publico/painel-avaliacao-quadrimestre
- Endpoint público: `POST https://apisiaps.saude.gov.br/api/public/componente/indicador-quadrimestre/filtro`
- Consulta nacional testada para `2026Q2`: `{"nuQuadrimestre":["2026Q2"],"coMunicipioIbge":[],"uf":[]}`.
- O teste nacional retornou HTTP 200 e confirmou a presença de C5 no array `conceitoPorIndicadorQualidade`, pelo código `coTipoIndicador=104`.
- Os registros C5 inspecionados apresentam código municipal SIAPS de seis dígitos, UF, quadrimestre, tipo amplo de equipe (`eSF`/`eAP`), rótulo do indicador e quatro contagens de classificação.
- O código municipal SIAPS é vinculado ao código IBGE municipal de sete dígitos por correspondência única dos seis primeiros dígitos, com conferência da UF. Chaves sem correspondência, ambíguas ou discordantes interrompem a coleta.
- A verificação de segurança foi aplicada aos registros C5 que serão retidos, e não a componentes não relacionados retornados no mesmo payload. Não serão armazenados outros arrays do painel, nomes de equipes, CNES, INE ou dados pessoais.
- A consulta de teste comprova a rota e o esquema inicial, mas não comprova a cobertura completa dos cinco quadrimestres. A coleta longitudinal automatizada está em execução; a base só será aceita após validação de todas as requisições, cobertura e consistência das quatro categorias, e manifesto de proveniência/hash.
- A dimensão pública observada distingue eSF e eAP, mas não demonstrou separar os subtipos de eAP 70 e 76.
- Boa Esperança do Norte (MT; código IBGE 5101837), criado em 2025, não consta como município separado no Censo 2022. O coletor preserva a classificação C5 usando o código oficial atual, sem associar covariáveis censitárias de outro território. A análise descritiva mantém suas contagens; os modelos de associação com renda/população de 2022 o excluem por ausência legítima dessas covariáveis.
