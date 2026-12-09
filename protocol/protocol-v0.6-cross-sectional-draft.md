# Protocolo — versão 0.6 (rascunho pós-análise; desenho transversal)

- **Data:** 2026-12-09.
- **Status:** versão documental pós-coleta e pós-análise; substitui o desenho longitudinal anterior. Não foi registrada prospectivamente. Todas as análises inferenciais são exploratórias.
- **Autoria prevista:** um único autor humano.
- **Desenho:** estudo ecológico municipal transversal para a análise de associação; cinco quadrimestres C5 serão apresentados apenas descritivamente.
- **Fonte principal do desfecho:** dados públicos agregados do SIAPS, indicador C5.

## 1. Título provisório

**Rendimento domiciliar per capita e classificação de equipes no cuidado à pessoa com hipertensão na Atenção Primária à Saúde: análise ecológica transversal do C5/SIAPS, 2º quadrimestre de 2026.**

## 2. Justificativa e lacuna

O indicador C5 do SIAPS classifica equipes de APS segundo práticas assistenciais registradas para pessoas com hipertensão vinculadas à equipe. O estudo utilizará somente contagens públicas agregadas de equipes por município, quadrimestre, tipo amplo de equipe e classificação.

A associação entre nível socioeconômico local e desempenho de equipes da APS já foi investigada longitudinalmente no PMAQ (Kovacs et al., 2021). Também existem estudos sobre indicadores de hipertensão no Previne Brasil/SISAB e sobre completude do cuidado em UBS. Painéis públicos apresentam rankings e tendências descritivas do C5. Portanto, o estudo não reivindica novidade por simplesmente associar renda e desempenho, nem por descrever rankings.

A contribuição potencial é investigar, no retrato público C5 de 2026Q2, se o rendimento domiciliar per capita mediano municipal está associado à proporção de equipes classificadas como Ótimo. A análise será estratificada por eSF/eAP, com eAP tratada como exploratória porque o agregado público não distingue os subtipos 70 e 76. A avaliação bibliográfica está em docs/originality-assessment.md.

## 3. Pergunta e objetivos

**Pergunta principal:** entre municípios brasileiros com covariáveis do Censo 2022 disponíveis, o rendimento domiciliar per capita mediano está associado à proporção de equipes eSF classificadas como Ótimo no indicador C5 do SIAPS no retrato público de 2026Q2?

**Objetivo primário:** estimar a associação transversal entre rendimento mediano municipal de 2022 e a proporção de equipes eSF classificadas como Ótimo no C5 em 2026Q2.

**Objetivos secundários:**
1. descrever separadamente a distribuição das quatro classificações nos cinco quadrimestres coletados;
2. estimar exploratoriamente a mesma associação em eAP, sem interpretação confirmatória ou comparação direta com eSF;
3. repetir o modelo eSF utilizando rendimento médio como sensibilidade;
4. descrever cobertura, completude e diferenças regionais do retrato C5.

## 4. Desenho, unidade e período

Estudo observacional ecológico municipal. A unidade da análise de associação será município × tipo amplo de equipe (eSF/eAP) no quadrimestre 2026Q2. A unidade das tabelas descritivas será município × quadrimestre × tipo amplo de equipe.

Os dados recuperados incluem 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2. Os cinco períodos serão apresentados em tabelas descritivas separadas. Não haverá teste de tendência, regressão longitudinal, GEE repetido por município ou interação entre renda e quadrimestre.

## 5. Revisão de comparabilidade temporal e reprocessamento SIAPS 2.2

A Nota Metodológica C5 vigente foi assinada em 19 e 21/06/2026. Ela alterou grupos de CBO elegíveis para aferição da pressão arterial e antropometria, incluindo novos grupos profissionais e retirando o CBO 5151-05 da regra específica de aferição da pressão. O período 2026Q2 abrange maio–agosto de 2026 e, portanto, atravessa a data de assinatura da atualização. Não foi localizada documentação pública suficiente para identificar a competência exata de implementação dessas mudanças ou a versão da regra aplicada a cada quadrimestre no endpoint agregado.

O SIAPS também documenta reprocessamento de indicadores de janeiro a outubro de 2025 na versão 1.4 e atualizações/correções posteriores. O endpoint público arquivado não contém versão algorítmica por quadrimestre. Assim, os cinco quadrimestres não serão tratados como uma série metodologicamente invariável. A decisão e suas fontes estão detalhadas em docs/temporal-comparability-review.md.

A análise de associação usará somente o retrato oficial atualmente publicado para 2026Q2, sem comparação inferencial com períodos anteriores. Como esse quadrimestre se sobrepõe à data de assinatura da nova nota, a associação será descrita como exploratória e condicionada à limitação de implementação temporal não documentada.

## 6. Definição do indicador e desfechos

A metodologia C5 considera quatro práticas registradas:
- consulta presencial ou remota por médica(o) ou enfermeira(o) nos últimos seis meses;
- registro de aferição de pressão arterial nos últimos seis meses;
- registro simultâneo de peso e altura nos últimos doze meses;
- duas visitas domiciliares de ACS/TACS com intervalo mínimo de 30 dias nos últimos doze meses.

Cada prática vale 25 pontos. Para eAP tipo 76, a prática de visita domiciliar não condiciona a pontuação. A versão atual ampliou os grupos profissionais elegíveis para procedimentos de pressão arterial e antropometria.

**Desfecho primário:** contagem de equipes eSF classificadas como Ótimo dividida pelo total de equipes classificadas nas quatro categorias (Ótimo, Bom, Suficiente e Regular) no mesmo município em 2026Q2.

**Desfecho exploratório:** proporção de equipes eAP Ótimo, com a ressalva de que a fonte pública não distingue eAP 70 de eAP 76.

Contagens e proporções das quatro classificações em todos os cinco quadrimestres serão apresentadas apenas descritivamente. Ausência de linha municipal não será codificada como zero. O C5 não é prevalência de hipertensão, controle pressórico individual, adesão terapêutica ou desfecho cardiovascular.

## 7. Exposição e covariáveis

**Exposição principal:** rendimento nominal mensal domiciliar per capita mediano municipal de 2022, SIDRA tabela 10295, variável 13534, padronizado em unidades de desvio-padrão.

**Sensibilidade:** rendimento médio per capita, SIDRA tabela 10295, variável 13431.

**Covariáveis contextuais:** macrorregião e logaritmo da população residente municipal de 2022, SIDRA tabela 4709, variável 93.

Os valores de renda são nominais de julho de 2022 e vêm do questionário da amostra do Censo; medem nível de rendimento, não desigualdade. A coleta validada cobre 5.570 municípios. A população de 2022 caracteriza porte municipal, não é denominador do C5 e não substitui estimativas de 2026.

Boa Esperança do Norte (MT; IBGE 5101837), criado em 2025, não possui covariáveis municipais separadas no Censo 2022. Suas contagens C5 permanecem nas tabelas descritivas; não serão atribuídos valores de outro município e a localidade será excluída apenas dos modelos ajustados por covariáveis de 2022.

## 8. Fontes e aquisição

O C5 será obtido da API pública do SIAPS, módulo Cofinanciamento da APS — Avaliação, código 104 (“Cuidado da Pessoa com Hipertensão”). Foram coletados cinco quadrimestres, com resposta das 27 UFs em todos os períodos, 132.256 linhas normalizadas e 135 respostas brutas C5 arquivadas com manifesto e hashes SHA-256. Nenhuma área restrita, autenticação privilegiada, lista nominal, CNES ou INE foi usada.

Renda e população municipais foram coletadas da API pública SIDRA do IBGE e vinculadas por código municipal de sete dígitos. Os scripts, dados brutos/derivados e manifestos versionados constituem a fonte reprodutível do estudo.

## 9. Plano estatístico

1. Validar códigos IBGE, metadados, chaves únicas, quatro categorias e contagens inteiras não negativas.
2. Descrever contagens e proporções por quadrimestre e tipo de equipe, sem testar tendência ou mudança temporal.
3. Para 2026Q2, calcular a proporção municipal de equipes eSF Ótimo entre todas as equipes classificadas; eAP será analisada separadamente como exploração.
4. **Modelo primário exploratório:** fractional logit para a proporção municipal de equipes eSF Ótimo, com uma observação por município e peso igual por município. A renda mediana será modelada por spline cúbico natural com quatro graus de liberdade, com macrorregião e log(população 2022) como ajustes; covariância sandwich robusta HC0 com fator de correção HC0 n/(n-1).
5. A forma spline foi adotada após o teste robusto de Wald de desvio da linearidade indicar curvatura na especificação ajustada (3 graus de liberdade; p<0,001). Como a escolha foi feita após inspeção dos dados e o protocolo não foi congelado prospectivamente, a análise é exploratória e não confirmatória. Serão apresentados teste de Wald conjunto e proporções municipais ajustadas nos percentis 5, 25, 50, 75 e 95 do rendimento, com IC95%.
6. Fractional logit linear eSF com renda mediana (sensibilidade de forma funcional) e renda média (sensibilidade de exposição). Modelos spline e lineares eAP serão exploratórios.
7. Como sensibilidade de estimando, ajustar modelos binomiais agrupados com sucessos = equipes Ótimo e fracassos = Bom + Suficiente + Regular, ponderando implicitamente os municípios pelo número de equipes classificadas. Essa análise estima a associação para a equipe média, não para o município médio, e não substituirá o modelo principal.
8. Serão avaliados posto completo da matriz de desenho, convergência, erros-padrão, intervalos de confiança, influência e estabilidade. A dispersão de Pearson será relatada nos modelos binomiais agrupados; sobredispersão elevada será tratada como limitação.
9. Serão relatadas razões de chances quando aplicáveis, teste conjunto da spline e IC95%. Não haverá inferência causal ou individual.

## 10. Ética, autoria e IA

O estudo utiliza exclusivamente informações de acesso público e dados já disponibilizados de forma agregada, sem possibilidade de identificação individual, sem recrutamento, intervenção, contato, prontuários, microdados ou identificadores pessoais. Mantido integralmente esse escopo, aplica-se a dispensa de apreciação pelo Sistema CEP/CONEP prevista nos incisos II e V do art. 26 da Resolução CNS nº 674/2022. O Ofício Circular nº 12/2023/CONEP esclarece que todos os procedimentos do protocolo devem se enquadrar integralmente em um ou mais incisos do art. 26. Não houve submissão nem parecer individual de CEP/CONEP; a dispensa normativa não equivale a aprovação nem a certificado emitido por comitê. Qualquer uso de dados restritos, individuais ou potencialmente identificáveis interromperá o projeto para reavaliação do enquadramento antes de prosseguir.

O artigo terá um único autor humano, responsável por decisões científicas, validação das fontes, interpretação, integridade e aprovação final. IA pode auxiliar tarefas técnicas e de linguagem, mas não será autora nem segundo avaliador independente.

## 11. Situação do protocolo

A coleta das bases públicas está concluída e as validações estruturais foram executadas. A revisão de comparabilidade levou à substituição do desenho longitudinal por uma análise transversal de 2026Q2 com descrições históricas sem inferência temporal. Este protocolo ainda é rascunho, não foi congelado nem registrado prospectivamente. Resultados estatísticos só serão incorporados após execução reproduzível, testes e diagnósticos.
