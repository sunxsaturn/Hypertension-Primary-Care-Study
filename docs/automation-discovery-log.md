# Log de descoberta e aquisição SIAPS C5

**Atualizado:** 2026-12-09. Este documento registra a rota pública validada, a coleta reproduzível e os limites metodológicos conhecidos.

## Fonte pública e endpoint

- Portal público: https://siaps.saude.gov.br/publico/painel-avaliacao-quadrimestre
- Módulo: Cofinanciamento da APS — Avaliação, relatório “Qualidade – Conceito Obtido por Indicador”.
- Endpoint público: `POST https://apisiaps.saude.gov.br/api/public/componente/indicador-quadrimestre/filtro`
- Catálogo público de competências: `GET https://apisiaps.saude.gov.br/api/public/filtros/competencias`
- Indicador: C5, código `104`, rótulo “Cuidado da Pessoa com Hipertensão”.
- Filtro nacional para uma competência: `{"nuQuadrimestre":["2026Q2"],"coMunicipioIbge":[],"uf":[]}`.
- Não são usados autenticação privilegiada, cookies de sessão, endpoints de dados individuais, CNES, INE ou identificadores pessoais.

O objeto público contém o array `conceitoPorIndicadorQualidade`. As linhas C5 incluem quadrimestre, UF, código municipal SIAPS de seis dígitos, tipo amplo de equipe (eSF/eAP), código/rótulo do indicador e quatro contagens agregadas: Ótimo, Bom, Suficiente e Regular.

## Estratégia de aquisição

A consulta nacional sem partição por UF pode retornar respostas muito grandes e exceder o tempo limite em alguns períodos. O coletor atual consulta uma competência × UF por requisição, com até seis requisições públicas concorrentes e repetição para falhas transitórias. Cada resposta é filtrada para C5 antes de ser preservada. O quadrimestre só é aceito quando todas as 27 UFs responderam com sucesso. Respostas sem linhas C5 são registradas como zero registros naquele estado; não são convertidas em zeros municipais.

O código municipal SIAPS de seis dígitos é vinculado ao código oficial IBGE de sete dígitos usando a base pública municipal do Censo 2022. Correspondências ausentes, ambíguas ou com UF divergente interrompem a coleta. Boa Esperança do Norte (MT; IBGE 5101837), criado após o Censo 2022, recebe código municipal no adaptador C5 e permanece nas descrições, mas não recebe covariáveis do Censo 2022 por imputação.

## Coleta arquivada

A coleta foi concluída em 09/12/2026 para cinco quadrimestres: 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2.

- Todas as 27 UFs responderam em todos os cinco períodos.
- Municípios com C5 por período: 5.567, 5.569, 5.568, 5.570 e 5.569.
- Base normalizada: 132.256 linhas (município × quadrimestre × tipo amplo de equipe × classificação).
- Arquivos brutos C5: 135 extratos (27 UFs × cinco períodos), comprimidos em gzip, com SHA-256.
- Manifesto: `data/metadata/siaps_c5_manifest.json`.
- Base processada: `data/processed/c5_municipio_quadrimestre.csv`.

## Proteção, integridade e validação

A resposta bruta completa inclui outros componentes de painel e não é preservada. Somente o conteúdo agregado do C5 é guardado nos extratos específicos do projeto. A validação percorre os campos para rejeitar elementos que contenham dados pessoais ou identificadores de equipes, impede duplicação de chave e exige contagens inteiras não negativas e quatro categorias em cada município × competência × tipo de equipe. Ausência de município na resposta não é codificada como zero.

## Decisão metodológica de comparabilidade

A Nota Metodológica C5 vigente, assinada em 19 e 21/06/2026, alterou CBOs elegíveis para registros de aferição de pressão arterial e antropometria. O período 2026Q2 (maio–agosto) atravessa a data de assinatura. O endpoint agregado não identifica versão da fórmula por competência ou data de reprocessamento. Assim, os cinco quadrimestres são descritos separadamente; não há inferência longitudinal, tendência nem interação renda × tempo. Ver `docs/temporal-comparability-review.md`.

## Uso analítico

A análise de associação é transversal e limitada ao retrato público de 2026Q2. O modelo principal é fractional logit da proporção municipal de equipes eSF Ótimo, com peso igual por município. Sensibilidades incluem rendimento médio, eAP exploratória e modelo binomial agrupado ponderado pelo número de equipes, que estima uma associação para a equipe média. Os dois estimandos não são intercambiáveis. Nenhuma análise estima controle pressórico individual ou causalidade.

## Fontes oficiais

- Manual SIAPS — Cofinanciamento APS: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/cofinanciamento/
- Notas de versão SIAPS: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-2-0/
- Nota Metodológica C5: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view
