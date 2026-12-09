# Revisão de comparabilidade temporal do indicador C5

**Data da revisão:** 2026-12-09  
**Decisão:** não realizar inferência longitudinal ou teste de tendência entre os cinco quadrimestres coletados. Manter as cinco distribuições para descrição separada e restringir a associação com renda ao retrato oficial publicado para 2026Q2, com interpretação exploratória e ressalva específica sobre a alteração metodológica durante o período.

## 1. Documentos oficiais comparados

Foram comparadas as versões do Ministério da Saúde:

- Nota Metodológica C5 anterior, SEI nº 0050086608, publicada em 23/09/2025. Cópia oficial: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/@@download/file
- Nota Metodológica C5 atualmente publicada, SEI nº 0056042518, processo nº 25000.137969/2025-22, assinada eletronicamente em 19/06/2026 e 21/06/2026 e disponibilizada na página oficial atualizada em 02/10/2026: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view

## 2. O que permaneceu igual

As duas versões mantêm os quatro domínios gerais de boas práticas:
1. consulta presencial ou remota por médica(o) ou enfermeira(o) nos últimos seis meses;
2. registro de aferição da pressão arterial nos últimos seis meses;
3. registro simultâneo de peso e altura nos últimos doze meses;
4. duas visitas domiciliares de ACS/TACS, com intervalo mínimo de 30 dias, nos últimos doze meses.

Cada domínio continua valendo 25 pontos. Os limites publicados de classificação também permanecem: Ótimo (>75 a 100), Bom (>50 a 75), Suficiente (>25 a 50) e Regular (≤25). A exceção de não condicionamento da prática de visita domiciliar para eAP tipo 76 permanece.

A permanência da estrutura geral não demonstra, por si só, equivalência do cálculo: as regras de elegibilidade profissional para registros de procedimentos também determinam quais registros entram no indicador.

## 3. Alterações metodológicas materiais

A versão atual registra alterações explícitas na elegibilidade de CBOs:

- No método geral de procedimentos, foi incluído o CBO 3224 (Técnicos em Saúde Bucal).
- No detalhamento da boa prática de aferição da pressão arterial, a versão anterior incluía o CBO 5151-05 (Agente Comunitário de Saúde). A versão atual não o inclui mais nessa tabela e amplia os profissionais aceitos, incluindo grupos como 2232, 2234, 2236, 2238, 2237, 2241, 2239 e 3224; também explicita o grupo 3222 como incluindo técnico de enfermagem, auxiliar de enfermagem e Técnico em Agente Comunitário de Saúde.
- No detalhamento da boa prática de antropometria, foram acrescentados grupos profissionais, incluindo 2232, 2234, 2236, 2238, 2237, 2241, 2239 e 3224.

Essas mudanças podem alterar a classificação de equipes sem que tenha ocorrido mudança equivalente no cuidado observado: o conjunto de registros profissionais elegíveis para aferição de pressão e antropometria foi alterado. Não é adequado interpretar diferenças entre quadrimestres como mudanças reais de desempenho sem conhecer a data efetiva de implementação e o histórico de reprocessamento de cada período.

## 4. Cronologia operacional do SIAPS

As versões públicas do sistema mostram que os dados e regras foram atualizados ao longo do período:

- **30/12/2025 — SIAPS 1.4:** o Ministério informou reprocessamento da carga de indicadores de janeiro a outubro de 2025 e carga incremental de novembro de 2025. A publicação não especifica, no resumo da versão, quais registros do C5 mudaram individualmente; por isso, a existência do reprocessamento é registrada sem presumir sua magnitude no C5. https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-1-4/
- **15/05/2026 — SIAPS 1.7.2:** foram registrados ajustes de consistência e correções na exportação da Avaliação do Quadrimestre, inclusive para que filtros por tipo de equipe retornassem dados consistentes. https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-1-7/
- **23/06/2026 — SIAPS 1.8.1:** ocorreu carga incremental da competência de abril de 2026. A nota de versão cita atualizações das regras de C3 e C7, não declara reprocessamento de C5. https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-1-8/
- **02/09/2026 — SIAPS 2.0.2:** foi registrada correção na apresentação das equipes válidas e no acesso público da Avaliação do Quadrimestre, com apresentação de todas as equipes avaliadas. https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-2-0/
- **19/10/2026 — SIAPS 2.1.3:** foram disponibilizados os dados do segundo quadrimestre de 2026 no painel de Cofinanciamento da APS. https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-2-0/
- **23/11/2026 — SIAPS 2.2:** o Ministério registrou reprocessamento dos dados dos componentes do Cofinanciamento da APS referentes ao segundo quadrimestre de 2026. A nota não especifica quais resultados individuais do C5 foram alterados; portanto, não se presume mudança específica do C5. A extração deste estudo ocorreu em 09/12/2026, após essa versão, e representa o retrato público pós-reprocessamento. https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-2-0/

A extração deste projeto é uma captura do endpoint público realizada em 09/12/2026, após a versão 2.2 e o reprocessamento do segundo quadrimestre de 2026. O sistema não forneceu, no objeto agregado arquivado, um identificador de versão do algoritmo C5 aplicado a cada quadrimestre nem um histórico completo de recálculos por competência. Não há snapshot anterior à versão 2.2 para mensurar quanto o reprocessamento alterou, ou não, as contagens C5.

## 5. Consequência para o desenho

O período 2026Q2 corresponde a maio–agosto de 2026. A nota atual foi assinada em 19 e 21 de junho de 2026, no decorrer desse quadrimestre. Embora a publicação atualizada do Ministério e a disponibilização dos dados de 2026Q2 tenham ocorrido após a assinatura, não foi encontrada documentação pública suficiente para estabelecer a competência exata a partir da qual as novas regras foram aplicadas aos registros do C5 nem se todos os meses da janela de acompanhamento foram recalculados de forma uniforme.

Portanto:

1. os cinco quadrimestres (2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2) serão apresentados apenas em tabelas descritivas separadas;
2. não serão estimadas tendências temporais, diferenças de mudança, regressão longitudinal, GEE com período ou interação renda × período;
3. a análise de associação com renda será uma análise ecológica transversal exploratória do retrato municipal C5 que a API pública disponibiliza para 2026Q2, sem comparar sua magnitude com os quadrimestres anteriores;
4. o manuscrito declarará que 2026Q2 atravessa a data de assinatura da nova nota e que a data efetiva de implementação/recálculo não pôde ser confirmada;
5. se uma avaliação editorial exigir comprovação da aplicação uniforme da regra no período, os resultados de associação serão apresentados somente como exploratórios ou o desfecho C5 será retirado até obter esclarecimento formal do Ministério da Saúde.

## 6. Especificação da análise transversal

Para 2026Q2, a unidade será município × tipo amplo de equipe (eSF/eAP). A variável dependente será o número de equipes classificadas como Ótimo em relação ao total de equipes classificadas nas quatro categorias. A exposição principal será o rendimento domiciliar per capita mediano municipal do Censo 2022, padronizado em desvio-padrão. O modelo principal será exploratório: fractional logit para a proporção municipal de equipes eSF Ótimo (uma observação por município, peso igual por município), ajustado por macrorregião e logaritmo da população residente de 2022. A forma spline foi escolhida após inspeção dos dados e o protocolo é posterior à coleta e à análise; portanto, testes e intervalos não têm caráter confirmatório. A covariância será HC0 com fator n/(n-1), conforme documentado para GLM no statsmodels 0.15.0. A regressão binomial agrupada será sensibilidade ponderada pelo número de equipes, e eAP será exploratória devido à agregação de subtipo 70/76. O rendimento médio será sensibilidade em eSF.

Boa Esperança do Norte (MT; IBGE 5101837), criado após o Censo 2022, permanecerá nas descrições C5, mas não receberá covariáveis de outro município e será excluído apenas dos modelos ajustados por dados de 2022.

O resultado estima associação municipal com a distribuição de classificações de equipes, não controle pressórico individual, causalidade ou efeito de renda em pessoas.

## 7. Fontes e rastreabilidade

- Ministério da Saúde, Nota Metodológica C5 vigente: link acima.
- Ministério da Saúde, Nota Metodológica C5 anterior: link acima.
- Ministério da Saúde, SIAPS versão 1.4: link acima.
- Ministério da Saúde, SIAPS versão 1.7: link acima.
- Ministério da Saúde, SIAPS versões 1.8 e 2.0: links acima.

Os PDFs oficiais, datas, arquivos brutos SIAPS e hashes SHA-256 devem permanecer arquivados no repositório. Nenhuma regra de elegibilidade será presumida a partir de nomes das categorias ou de análises de terceiros.
