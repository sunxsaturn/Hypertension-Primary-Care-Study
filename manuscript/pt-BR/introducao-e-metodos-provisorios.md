# Manuscrito provisório — introdução e métodos

> **Status editorial:** rascunho em atualização. Os dados C5 e as covariáveis IBGE foram coletados e validados estruturalmente. A análise reproduzível foi reespecificada para um retrato transversal de 2026Q2, após a identificação de alteração metodológica do C5 durante 2026. Resultados estatísticos só serão incorporados após a execução do script revisado e a aprovação dos diagnósticos. Este documento não é uma versão para submissão.

## Título provisório

**Rendimento domiciliar per capita e classificação de equipes no cuidado à pessoa com hipertensão na Atenção Primária à Saúde: análise ecológica transversal do C5/SIAPS, 2º quadrimestre de 2026.**

## Introdução

A hipertensão arterial exige acompanhamento longitudinal, avaliação clínica periódica e coordenação do cuidado na Atenção Primária à Saúde (APS). Além do acesso a consultas, a organização dos serviços depende de processos consistentes de monitoramento e registro, que permitam acompanhar a continuidade das ações dirigidas às pessoas com condições crônicas. No Brasil, indicadores de desempenho da APS integram mecanismos de monitoramento e financiamento, tornando relevante compreender como os resultados registrados se distribuem entre municípios com diferentes contextos socioeconômicos.

O indicador C5 do Sistema de Informação para a Atenção Primária à Saúde (SIAPS), denominado Cuidado da Pessoa com Hipertensão, classifica equipes segundo práticas assistenciais registradas para pessoas com hipertensão vinculadas à equipe. A metodologia ministerial considera consulta com médico ou enfermeiro, aferição da pressão arterial, registro de peso e altura e visitas domiciliares de ACS/TACS; cada domínio corresponde a 25 pontos, com regra específica para a visita domiciliar na eAP tipo 76 [1]. A classificação de equipe não equivale à prevalência de hipertensão, ao controle pressórico individual, à adesão terapêutica ou a desfechos cardiovasculares. Neste estudo, serão utilizadas exclusivamente contagens públicas agregadas de equipes por município, quadrimestre, tipo amplo de equipe e classificação.

A relação entre contexto socioeconômico e desempenho de equipes da APS não é uma questão inédita em sentido amplo. Em estudo longitudinal das três rodadas do PMAQ entre 2011 e 2019, Kovacs e colaboradores analisaram 13.934 equipes de Saúde da Família e identificaram gradiente socioeconômico no desempenho, com atenuação ao longo das rodadas [2]. O desempenho de indicadores relacionados à hipertensão também foi descrito no contexto do Previne Brasil em 2022–2023 [3]. Estudos recentes avaliaram a completude de ações de cuidado à hipertensão no Censo Nacional das UBS de 2024 [4] e tendências de indicadores municipais da APS/SISAB entre 2018 e 2024 [5]. Análises das Pesquisas Nacionais de Saúde de 2013 e 2019 também descreveram desigualdades na qualidade do cuidado segundo gênero, raça/cor e condição socioeconômica [6].

Painéis públicos já apresentam rankings municipais e comparações descritivas do C5. Assim, um novo ranking ou uma descrição nacional isolada acrescentaria pouco à informação disponível. A pergunta mais delimitada é se o rendimento domiciliar per capita mediano municipal se associa à distribuição de classificações no C5, desfecho específico de cuidado à hipertensão no atual arranjo do SIAPS. A exposição representa nível de rendimento municipal, não desigualdade de renda, e não permite inferir condições individuais.

Uma questão metodológica adicional limita análises temporais. A Nota Metodológica C5 vigente, assinada em junho de 2026, alterou grupos de CBO elegíveis para registros de aferição da pressão arterial e antropometria. O segundo quadrimestre de 2026 abrange maio a agosto e atravessa a data de assinatura da atualização. Além disso, o histórico do SIAPS documenta reprocessamentos e correções de dados. Como a API pública não identifica a versão algorítmica aplicada a cada período, diferenças entre quadrimestres não podem ser interpretadas com segurança como evolução real do cuidado. Por esse motivo, os cinco períodos coletados serão descritos separadamente, enquanto a associação com renda será examinada de forma transversal no retrato público de 2026Q2, com ressalva explícita sobre a incerteza da implementação dentro do período.

O objetivo deste estudo é estimar a associação ecológica entre rendimento domiciliar per capita mediano municipal de 2022 e a proporção de equipes eSF classificadas como Ótimo no C5 no retrato público de 2026Q2. A análise será exploratória, sem inferência causal ou individual. O estrato eAP será modelado separadamente e tratado como exploratório, pois a classificação pública não distingue os subtipos 70 e 76, que possuem regra diferente para a prática de visita domiciliar.

## Métodos

### Desenho e unidade de análise

Será conduzido estudo observacional ecológico municipal. A análise de associação será transversal, utilizando o retrato público do C5 referente ao segundo quadrimestre de 2026. A unidade será município × tipo amplo de equipe (eSF/eAP). As observações de 2025Q1, 2025Q2, 2025Q3 e 2026Q1 serão incluídas apenas em tabelas descritivas, sem teste de tendência, modelo longitudinal ou interação renda × período.

### Comparabilidade da metodologia C5

A Nota Metodológica C5 atualmente publicada foi assinada eletronicamente em 19 e 21 de junho de 2026 e alterou a elegibilidade de CBOs para procedimentos de aferição da pressão arterial e antropometria. Entre as alterações documentadas estão a inclusão de grupos profissionais adicionais e a retirada do CBO 5151-05 (Agente Comunitário de Saúde) do detalhamento específico da boa prática de aferição da pressão arterial [1]. A estrutura geral das quatro práticas e os respectivos pesos de 25 pontos foi mantida.

O período de referência de 2026Q2 (maio–agosto) sobrepõe-se à data de assinatura da versão atual. Não foi localizada documentação pública suficiente para determinar a competência exata de implementação da nova regra ou a versão utilizada no cálculo de cada período no endpoint agregado. Portanto, os cinco períodos não serão tratados como série metodologicamente invariável. O modelo transversal utilizará apenas a classificação que o SIAPS disponibiliza atualmente para 2026Q2, sem comparar seu nível com os quadrimestres anteriores. Essa análise será considerada exploratória e a incerteza temporal será reconhecida como limitação.

### Fontes de dados

O desfecho será obtido do módulo público de Cofinanciamento da APS — Avaliação, relatório “Qualidade – Conceito Obtido por Indicador”. O endpoint público de consulta agregada foi identificado; o indicador C5 é selecionado pelo código 104 e pelo rótulo “Cuidado da Pessoa com Hipertensão”. A coleta foi concluída para cinco quadrimestres, com resposta das 27 unidades federativas em cada período, 132.256 linhas normalizadas e 135 respostas brutas filtradas para C5, preservadas com manifesto e hashes SHA-256. O conjunto utiliza apenas informação pública agregada, sem autenticação privilegiada, dados nominais ou identificadores de equipes/pessoas.

A exposição socioeconômica será obtida da tabela 10295 do Sistema IBGE de Recuperação Automática (SIDRA), Censo Demográfico de 2022, variável 13534, correspondente ao rendimento nominal mensal domiciliar per capita mediano. O rendimento médio per capita (variável 13431) será usado em análise de sensibilidade. Foram selecionadas as categorias totais de sexo, cor ou raça e grupo de idade. A coleta automatizada foi validada para 5.570 municípios, sem valores ausentes nas duas variáveis. Os valores são nominais, referidos a julho de 2022, provenientes do questionário da amostra do Censo.

A população residente municipal de 2022 será obtida da tabela 4709 do SIDRA, variável 93. A coleta foi validada para 5.570 municípios e vinculada às variáveis de renda pelo código IBGE de sete dígitos. A população será usada para caracterizar porte municipal e como covariável contextual, não como denominador do C5 nem como estimativa populacional de 2026.

Boa Esperança do Norte (MT; código IBGE 5101837), criado em 2025, não possui covariáveis municipais separadas no Censo 2022. Suas contagens C5 serão mantidas nas descrições, mas não serão atribuídos valores de renda ou população de outro município; a observação será excluída somente dos modelos que exigem covariáveis de 2022.

### População do estudo e elegibilidade

A população da análise de associação será composta pelos municípios com registro C5 público e válido em 2026Q2 e covariáveis municipais do Censo 2022 disponíveis. A base C5 inclui municípios que não dispõem de covariáveis do Censo 2022, os quais permanecerão nas descrições. Ausência de resultado municipal não será codificada como zero.

Serão incluídas apenas observações cuja origem pública, natureza agregada, classificação, município, período e tipo de equipe possam ser verificados. Arquivos com dados individuais, nominais, identificadores de pessoas ou informações de acesso restrito serão excluídos e interromperão a coleta.

### Desfecho

O desfecho primário será a proporção de equipes eSF classificadas como Ótimo entre todas as equipes classificadas (Ótimo, Bom, Suficiente e Regular) no mesmo município em 2026Q2. O denominador será calculado a partir das quatro contagens agregadas, consideradas mutuamente exclusivas no esquema validado.

O C5 é calculado a partir de práticas registradas para pessoas com hipertensão vinculadas à equipe. A classificação estudada é a distribuição de equipes por classe de desempenho; não representa prevalência, controle pressórico individual, adesão terapêutica ou desfecho clínico. A proporção de eAP Ótimo será um desfecho exploratório porque a variável pública não permite separar eAP tipos 70 e 76, embora a metodologia preveja regra específica para a visita domiciliar no tipo 76.

### Exposição e covariáveis

A exposição principal será o rendimento nominal mensal domiciliar per capita mediano municipal de 2022, padronizado em unidades de desvio-padrão. O rendimento médio per capita será utilizado em análise de sensibilidade. Macrorregião e logaritmo da população residente municipal de 2022 serão covariáveis contextuais.

### Análise estatística

Inicialmente, serão descritas a cobertura municipal e a distribuição das quatro classificações por quadrimestre e tipo de equipe. Essas tabelas não serão usadas para testar tendência ou estimar mudança temporal.

Para o retrato 2026Q2, o modelo primário exploratório será uma regressão logística fracionária (fractional logit) da proporção municipal de equipes eSF classificadas como Ótimo, com uma observação por município e peso igual para todos os municípios. A renda mediana padronizada será modelada por spline cúbico natural com quatro graus de liberdade, com macrorregião e logaritmo da população residente de 2022 como ajustes e covariância robusta HC0 com correção de pequena amostra n/(n-p). A ponderação igual responde à pergunta sobre o município médio, sem permitir que municípios com mais equipes determinem desproporcionalmente o resultado.

A forma spline foi adotada após os diagnósticos da especificação linear indicarem curvatura e melhor ajuste; como essa escolha foi feita após a inspeção dos dados e o protocolo não foi congelado prospectivamente, os resultados permanecem exploratórios. Serão apresentados o teste de Wald conjunto da spline e as proporções municipais ajustadas nos percentis 5, 25, 50, 75 e 95 do rendimento, com IC95%.

O fractional logit linear com renda mediana será uma sensibilidade de forma funcional, e o modelo linear com rendimento médio será sensibilidade de exposição. Modelos spline e lineares em eAP serão exploratórios, dada a impossibilidade de distinguir os subtipos 70 e 76. Como sensibilidade de estimando, serão ajustados modelos binomiais agrupados para contagens Ótimo versus demais classificações, que ponderam municípios pelo número de equipes e estimam uma associação para a equipe média. Essa sensibilidade será apresentada separadamente, não como substituta do modelo primário.

Serão avaliados o posto completo da matriz de desenho, convergência, finitude dos coeficientes e erros-padrão, intervalos de confiança e estabilidade das estimativas. A dispersão de Pearson será relatada nos modelos binomiais agrupados. Serão relatadas razões de chances quando aplicáveis, o teste conjunto da spline e intervalos de confiança de 95%. Não será feita inferência causal nem individual. O código, as saídas e os diagnósticos serão versionados e reproduzíveis.

### Ética e governança

O protocolo utiliza exclusivamente informações públicas e agregadas, sem recrutamento, contato, intervenção, prontuários, microdados individuais ou identificadores pessoais. O enquadramento pretendido é o artigo 26, incisos II e V, da Resolução CNS nº 674/2022, relativo a pesquisas com informações de acesso público e dados exclusivamente agregados sem possibilidade de identificação individual [8]. Esse enquadramento depende de todas as fontes e procedimentos permanecerem integralmente dentro dessas hipóteses e não constitui aprovação ética emitida por CEP/CONEP. Qualquer alteração para dados individuais, restritos ou identificáveis interromperá o fluxo até nova avaliação.

### Reprodutibilidade e uso de inteligência artificial

Os dados brutos públicos serão preservados com URL, data de acesso, filtros, metadados e hashes SHA-256. A preparação das covariáveis, validações, análises, tabelas e figuras será executada por scripts versionados. Nenhum dado, resultado, DOI ou referência será inventado.

O artigo terá um único autor humano, responsável pelas decisões científicas, validação das fontes, interpretação, integridade e aprovação final. Ferramentas de inteligência artificial poderão auxiliar programação, organização, revisão de linguagem e tradução; não serão autoras nem serão apresentadas como segundo avaliador independente.

## Referências

1. Ministério da Saúde (BR). Secretaria de Atenção Primária à Saúde. **Nota Metodológica C5 — Cuidado da Pessoa com Hipertensão**. Publicada em 23 set 2025; atualizada em 2 out 2026. Disponível em: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view
2. Kovacs R, Barreto JOM, da Silva EN, Borghi J, Kristensen SR, Costa DRT, et al. Socioeconomic inequalities in the quality of primary care under Brazil's national pay-for-performance programme: a longitudinal study of family health teams. *Lancet Glob Health*. 2021;9(3):e331–e339. doi:10.1016/S2214-109X(20)30480-0.
3. Souza CDF, Nascimento ALO, Souza CAJ, Machado MF, Araújo MDP, Wanderley RA, et al. Primary care performance measurement in Brazil (Previne Brasil Program), 2022–2023. *BMC Health Serv Res*. 2024;24:949. doi:10.1186/s12913-024-11409-x.
4. Facchini LA, Tomasi E, Thumé E, Nedel FB, Venturin B, Flores-Quispe MDP, et al. Completeness of care provision and inequalities in care for people with hypertension, diabetes, and obesity: an analysis of the Brazilian National Basic Health Units Census. *Cad Saude Publica*. 2026;42(Suppl 2):e00239325. doi:10.1590/0102-311XEN239325.
5. Melo HC, Barros RD. Prevent Brazil Program: trend in primary health care indicators after performance-based financing. *Cad Saude Publica*. 2026;42:e00210825. doi:10.1590/0102-311XEN210825.
6. Albuquerque PVC, Tomasi E. Assessing hypertension care quality in Brazil: gender, race, and socioeconomic intersection in public and private services, 2013 and 2019 national health surveys. *BMC Health Serv Res*. 2024;24:939. doi:10.1186/s12913-024-11358-5.
7. Ministério da Saúde (BR). **Manual do SIAPS — Cofinanciamento da APS: Avaliação**. Disponível em: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/cofinanciamento/
8. Brasil. Conselho Nacional de Saúde. Resolução nº 674, de 6 de maio de 2022. Disponível em: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf
