# Manuscrito provisório — introdução e métodos

> **Status editorial:** rascunho em atualização. Os dados C5 e as covariáveis IBGE foram coletados e validados estruturalmente. A análise reproduzível foi reespecificada para um retrato transversal de 2026Q2, após a identificação de alteração metodológica do C5 durante 2026. Resultados estatísticos só serão incorporados após a execução do script revisado e a aprovação dos diagnósticos. Este documento não é uma versão para submissão.

## Título provisório

**Rendimento domiciliar per capita e classificação de equipes no cuidado à pessoa com hipertensão na Atenção Primária à Saúde: análise ecológica transversal do C5/SIAPS, 2º quadrimestre de 2026.**

**Resumo**

**Introdução:** O indicador C5 do Sistema de Informação para a Atenção Primária à Saúde (SIAPS) classifica equipes segundo práticas registradas no cuidado à pessoa com hipertensão. A relação entre contexto econômico municipal e distribuição dessas classificações ainda requer avaliação no retrato público do indicador.

**Objetivo:** Estimar a associação entre rendimento domiciliar per capita mediano municipal e proporção de equipes de Saúde da Família (eSF) classificadas como Ótimo no C5 no segundo quadrimestre de 2026.

**Métodos:** Estudo ecológico transversal com dados públicos agregados do SIAPS e covariáveis municipais do Censo Demográfico de 2022. Foram descritos separadamente cinco quadrimestres; devido a mudanças metodológicas do C5 em 2026, não se realizou inferência temporal. A análise principal incluiu 5.543 municípios com dados eSF e covariáveis completas. Utilizou-se fractional logit com peso igual por município, renda mediana modelada por spline cúbico natural de quatro graus de liberdade e ajuste por macrorregião e logaritmo da população de 2022. A escolha da spline ocorreu após inspeção dos dados, caracterizando análise exploratória.

**Resultados:** O modelo eSF identificou associação global entre renda mediana e proporção municipal de equipes Ótimo (Wald χ²=53,14; 4 gl; p=7,95×10⁻¹¹) e desvio da linearidade (Wald χ²=43,69; 3 gl; p=1,76×10⁻⁹). As proporções ajustadas foram 78,6% no 5º percentil de renda (IC95% 76,0–81,1), 63,1% na mediana (IC95% 60,6–65,5) e 66,8% no 95º percentil (IC95% 63,3–70,3). A análise eAP também mostrou associação global, mas foi exploratória devido à ausência de distinção pública entre os subtipos 70 e 76.

**Conclusão:** No retrato público de 2026Q2, observou-se associação ecológica não linear entre rendimento municipal e classificação C5 das equipes eSF. Os achados não estabelecem causalidade nem representam controle pressórico individual. A mudança metodológica do C5 durante 2026 e a seleção pós-inspeção da forma spline exigem interpretação exploratória e validação em dados metodologicamente harmonizados.

**Palavras-chave:** Hipertensão; Atenção Primária à Saúde; Avaliação de Serviços de Saúde; Fatores Socioeconômicos; Estudos Ecológicos.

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

Para o retrato 2026Q2, o modelo primário exploratório será uma regressão logística fracionária (fractional logit) da proporção municipal de equipes eSF classificadas como Ótimo, com uma observação por município e peso igual para todos os municípios. A renda mediana padronizada será modelada por spline cúbico natural com quatro graus de liberdade, com macrorregião e logaritmo da população residente de 2022 como ajustes e covariância robusta HC0 com fator de correção HC0 n/(n-1). A ponderação igual responde à pergunta sobre o município médio, sem permitir que municípios com mais equipes determinem desproporcionalmente o resultado.

A forma spline foi adotada após os diagnósticos da especificação linear indicarem curvatura e melhor ajuste; como essa escolha foi feita após a inspeção dos dados e o protocolo não foi congelado prospectivamente, os resultados permanecem exploratórios. Serão apresentados o teste de Wald conjunto da spline e as proporções municipais ajustadas nos percentis 5, 25, 50, 75 e 95 do rendimento, com IC95%.

O fractional logit linear com renda mediana será uma sensibilidade de forma funcional, e o modelo linear com rendimento médio será sensibilidade de exposição. Modelos spline e lineares em eAP serão exploratórios, dada a impossibilidade de distinguir os subtipos 70 e 76. Como sensibilidade de estimando, serão ajustados modelos binomiais agrupados para contagens Ótimo versus demais classificações, que ponderam municípios pelo número de equipes e estimam uma associação para a equipe média. Essa sensibilidade será apresentada separadamente, não como substituta do modelo primário.

Serão avaliados o posto completo da matriz de desenho, convergência, finitude dos coeficientes e erros-padrão, intervalos de confiança e estabilidade das estimativas. A dispersão de Pearson será relatada nos modelos binomiais agrupados. Serão relatadas razões de chances quando aplicáveis, o teste conjunto da spline e intervalos de confiança de 95%. Não será feita inferência causal nem individual. O código, as saídas e os diagnósticos serão versionados e reproduzíveis.

### Ética e governança

O protocolo utiliza exclusivamente informações públicas e agregadas, sem recrutamento, contato, intervenção, prontuários, microdados individuais ou identificadores pessoais. O enquadramento pretendido é o artigo 26, incisos II e V, da Resolução CNS nº 674/2022, relativo a pesquisas com informações de acesso público e dados exclusivamente agregados sem possibilidade de identificação individual [8]. Esse enquadramento depende de todas as fontes e procedimentos permanecerem integralmente dentro dessas hipóteses e não constitui aprovação ética emitida por CEP/CONEP. Qualquer alteração para dados individuais, restritos ou identificáveis interromperá o fluxo até nova avaliação.

### Reprodutibilidade e uso de inteligência artificial

Os dados brutos públicos serão preservados com URL, data de acesso, filtros, metadados e hashes SHA-256. A preparação das covariáveis, validações, análises, tabelas e figuras será executada por scripts versionados. Nenhum dado, resultado, DOI ou referência será inventado.

O artigo terá um único autor humano, responsável pelas decisões científicas, validação das fontes, interpretação, integridade e aprovação final. Ferramentas de inteligência artificial poderão auxiliar programação, organização, revisão de linguagem e tradução; não serão autoras nem serão apresentadas como segundo avaliador independente.

## Resultados

### Cobertura e base analítica

A extração pública do SIAPS foi realizada em dezembro de 2026 para cinco quadrimestres (2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2). Houve resposta das 27 unidades federativas em cada período. Foram arquivados 135 extratos públicos filtrados para o indicador C5 e gerada uma base normalizada com 132.256 linhas, correspondentes a município, quadrimestre, tipo amplo de equipe e classificação. Os arquivos brutos, os dados derivados e seus hashes SHA-256 estão versionados no repositório.

As covariáveis municipais do Censo 2022 foram obtidas para rendimento domiciliar per capita mediano e médio e população residente. Boa Esperança do Norte (MT), município criado após o Censo 2022, permaneceu nas descrições do C5, mas não recebeu covariáveis imputadas de outro município. Por esse motivo, a análise ajustada de 2026Q2 incluiu 5.543 municípios eSF e 1.064 municípios eAP.

### Distribuição descritiva das classificações

A proporção bruta de equipes classificadas como Ótimo aumentou nas extrações sucessivas: entre eSF, de 28,9% em 2025Q1 para 52,9% em 2026Q2; entre eAP, de 33,3% para 61,8%. As contagens e proporções completas estão apresentadas na Tabela 1.

**Tabela 1. Proporção bruta de equipes classificadas como Ótimo por quadrimestre e tipo de equipe.**

| Quadrimestre | eSF: equipes classificadas | eSF: Ótimo, n (%) | eAP: equipes classificadas | eAP: Ótimo, n (%) |
|---|---:|---:|---:|---:|
| 2025Q1 | 54.417 | 15.700 (28,9%) | 5.837 | 1.944 (33,3%) |
| 2025Q2 | 54.680 | 18.275 (33,4%) | 5.807 | 2.225 (38,3%) |
| 2025Q3 | 54.961 | 24.156 (44,0%) | 5.859 | 2.634 (45,0%) |
| 2026Q1 | 54.968 | 26.074 (47,4%) | 5.778 | 3.018 (52,2%) |
| 2026Q2 | 54.968 | 29.101 (52,9%) | 5.730 | 3.542 (61,8%) |

Essas diferenças são exclusivamente descritivas. Não foram interpretadas como melhora temporal do cuidado, pois a Nota Metodológica C5 foi alterada em junho de 2026, o período 2026Q2 atravessa a data de assinatura e a fonte pública não identifica a versão do cálculo aplicada a cada quadrimestre.

### Associação municipal entre renda e classificação C5 em 2026Q2

No modelo fractional logit com peso igual por município, a spline cúbica natural da renda mediana apresentou associação global com a proporção municipal de equipes eSF Ótimo (Wald χ²=53,14; 4 graus de liberdade; p=7,95×10⁻¹¹). O teste específico de desvio da linearidade também foi estatisticamente significativo (Wald χ²=43,69; 3 graus de liberdade; p=1,76×10⁻⁹), indicando que a associação observada não foi bem representada por uma única inclinação linear na especificação utilizada.

A amostra do modelo principal compreendeu 5.543 municípios e 54.966 equipes eSF. As proporções municipais ajustadas estimadas pela spline foram 78,6% no 5º percentil do rendimento mediano (R$ 416,07; IC95% 76,0–81,1), 74,9% no 25º percentil (R$ 600,00; IC95% 72,8–77,1), 63,1% na mediana (R$ 900,00; IC95% 60,6–65,5), 64,2% no 75º percentil (R$ 1.200,00; IC95% 61,7–66,8) e 66,8% no 95º percentil (R$ 1.489,95; IC95% 63,3–70,3) (Tabela 2).

**Tabela 2. Proporção municipal ajustada de equipes eSF classificadas como Ótimo segundo percentis do rendimento domiciliar per capita mediano, 2026Q2.**

| Percentil do rendimento | Rendimento mensal mediano (R$ nominais de 2022) | Proporção ajustada de eSF Ótimo, % (IC95%) |
|---|---:|---:|
| 5º | 416,07 | 78,6 (76,0–81,1) |
| 25º | 600,00 | 74,9 (72,8–77,1) |
| 50º | 900,00 | 63,1 (60,6–65,5) |
| 75º | 1.200,00 | 64,2 (61,7–66,8) |
| 95º | 1.489,95 | 66,8 (63,3–70,3) |

O padrão ajustado foi não linear: as proporções previstas foram menores em torno da mediana da distribuição de renda do que nos extremos inferior e superior avaliados. Essa descrição refere-se às previsões marginais do modelo ecológico, não a diferenças individuais de cuidado nem a efeitos causais de renda.

### Análises secundárias e de sensibilidade

No estrato eAP, o modelo spline exploratório também apresentou associação global entre renda mediana e proporção Ótimo (Wald χ²=29,73; 4 graus de liberdade; p=5,57×10⁻⁶) e desvio da linearidade (Wald χ²=20,84; 3 graus de liberdade; p=1,14×10⁻⁴). A análise incluiu 1.064 municípios e 5.728 equipes eAP. Esses achados são exploratórios, pois a API pública não diferencia eAP tipos 70 e 76, que possuem regra diferente para a prática de visita domiciliar.

Nos modelos lineares fractional logit para eSF, o rendimento mediano apresentou OR=0,88 por aumento de um desvio-padrão (IC95% 0,81–0,96; p=0,0035), e o rendimento médio apresentou OR=0,90 (IC95% 0,83–0,97; p=0,0071). Esses modelos são sensibilidades de forma funcional e exposição; não substituem a spline, cujo teste de desvio da linearidade foi significativo.

O modelo binomial agrupado, que pondera municípios pelo número de equipes e estima associação para a equipe média, apresentou OR=0,73 para rendimento mediano (IC95% 0,61–0,88; p=0,00065). Contudo, a dispersão de Pearson foi 4,29, indicando sobredispersão importante. Por isso, essa estimativa foi mantida apenas como sensibilidade de estimando e não foi usada como resultado principal. A análise agrupada com rendimento médio apresentou OR=0,94 (IC95% 0,82–1,09; p=0,43).

## Discussão

### Principais achados

Neste estudo ecológico, a associação entre rendimento domiciliar per capita mediano municipal e proporção de equipes eSF classificadas como Ótimo no C5/SIAPS em 2026Q2 foi estatisticamente detectável e não linear na especificação exploratória utilizada. As previsões marginais ajustadas foram mais altas no extremo inferior da distribuição de renda, diminuíram em torno da mediana e apresentaram elevação moderada no extremo superior. O resultado não sustenta uma relação monotônica simples na qual municípios de maior renda tenham necessariamente maior proporção de equipes Ótimo.

A análise eAP apresentou padrão global semelhante, mas deve ser interpretada com maior cautela. A classificação agregada não separa os subtipos 70 e 76, embora o C5 estabeleça regra específica para a prática de visita domiciliar na eAP tipo 76. Assim, o resultado eAP não permite controlar essa diferença de composição.

### Interpretação e relação com a literatura

A literatura brasileira já descreveu desigualdades socioeconômicas no desempenho de equipes da APS. Na avaliação do PMAQ, Kovacs e colaboradores observaram diferenças de desempenho relacionadas ao contexto socioeconômico das equipes e municípios, com variação entre rodadas [2]. Estudos sobre o Previne Brasil e o SISAB também documentaram heterogeneidade territorial em indicadores de acompanhamento da hipertensão [3,5]. Esses antecedentes tornam inadequado interpretar a presente análise como demonstração de que a renda municipal, isoladamente, determina a qualidade do cuidado.

A forma não linear observada pode refletir a combinação de condições territoriais e organizacionais não mensuradas, diferenças na composição das equipes, disponibilidade de profissionais, organização da APS, qualidade e completude dos registros e precisão das estimativas municipais de rendimento. O modelo ajustou por macrorregião e porte populacional, mas não dispõe de medidas municipais comparáveis de todos esses fatores. Portanto, as previsões devem ser lidas como associações ecológicas ajustadas, não como mecanismos explicativos.

O C5 representa práticas assistenciais registradas pelas equipes para pessoas com hipertensão vinculadas. Uma classificação Ótimo não equivale a pressão arterial controlada, adesão terapêutica, redução de eventos cardiovasculares ou melhor resultado clínico individual. A interpretação deve permanecer restrita ao desempenho documental/organizacional definido pelo indicador.

### Comparabilidade temporal

As diferenças brutas nas distribuições de C5 entre 2025Q1 e 2026Q2 foram apresentadas apenas descritivamente. A Nota Metodológica C5 vigente foi assinada em junho de 2026, alterando a elegibilidade de grupos profissionais para aferição da pressão arterial e antropometria. Como o período 2026Q2 abrange maio a agosto e o endpoint não informa qual versão do cálculo foi aplicada a cada competência, não é possível distinguir com segurança mudanças reais no desempenho de alterações na metodologia, no registro ou em reprocessamentos retroativos.

Por essa razão, não foram estimados modelos longitudinais nem tendências temporais. Mesmo a análise transversal de 2026Q2 é exploratória, pois o quadrimestre inclui meses anteriores e posteriores à assinatura da nota vigente. A ausência de metadado sobre a competência exata de implementação constitui uma limitação material da fonte.

### Implicações

Os resultados sugerem que rankings municipais isolados podem ocultar heterogeneidade relevante na relação entre contexto econômico e classificação de equipes. Em estudos futuros, a disponibilidade de versões de cálculo por competência, séries recalculadas sob uma metodologia única e informações municipais adicionais poderia permitir uma análise temporal mais confiável. Para avaliação de impacto clínico, seriam necessários desfechos individuais ou populacionais de controle pressórico, que não são medidos pelo C5 e não fazem parte deste estudo.

## Limitações

Este estudo apresenta limitações importantes. Primeiro, o desenho ecológico não permite inferir associações individuais nem estabelecer causalidade. Segundo, o rendimento domiciliar per capita mediano é uma medida municipal de nível de renda do Censo 2022, derivada do questionário da amostra e sujeita a erro amostral; não é medida direta de desigualdade e pode não representar a situação econômica de 2026. Terceiro, a análise ajustada depende de covariáveis de 2022, e municípios criados posteriormente, como Boa Esperança do Norte, foram mantidos nas descrições sem imputação de valores de outros municípios.

Quarto, o C5 é sensível à qualidade, completude e oportunidade dos registros e não mede diretamente controle pressórico individual ou desfechos clínicos. Quinto, a mudança na elegibilidade de CBOs em junho de 2026, a sobreposição dessa data com 2026Q2 e a falta de identificação da versão aplicada a cada quadrimestre impediram inferência temporal e limitam a interpretação do retrato transversal de 2026Q2. Sexto, a fonte pública não permite distinguir eAP tipos 70 e 76, de modo que a análise eAP é exploratória.

Sétimo, a forma spline foi selecionada após inspeção da associação nos dados e o protocolo não foi congelado prospectivamente; os testes e intervalos apresentados devem ser considerados exploratórios, sujeitos a validação independente em outra extração ou período metodologicamente harmonizado. O modelo binomial agrupado apresentou sobredispersão importante e foi mantido apenas como sensibilidade de estimando. Por fim, possíveis fatores de confusão territoriais e organizacionais não medidos, além da ausência de medidas de composição das equipes e de qualidade de registro, podem explicar parte da associação observada.

## Conclusão

No retrato público do C5/SIAPS referente ao segundo quadrimestre de 2026, o rendimento domiciliar per capita mediano municipal apresentou associação ecológica não linear com a proporção de equipes eSF classificadas como Ótimo. A relação não foi monotônica e não deve ser interpretada como efeito causal da renda ou como medida de controle pressórico individual. A comparação entre quadrimestres foi mantida apenas descritiva devido à alteração metodológica do C5 em 2026 e à falta de identificação da versão aplicada a cada período. Os achados são exploratórios e requerem validação em dados cuja metodologia seja comprovadamente uniforme.

## Referências

1. Ministério da Saúde (BR). Secretaria de Atenção Primária à Saúde. **Nota Metodológica C5 — Cuidado da Pessoa com Hipertensão**. Publicada em 23 set 2025; atualizada em 2 out 2026. Disponível em: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view
2. Kovacs R, Barreto JOM, da Silva EN, Borghi J, Kristensen SR, Costa DRT, et al. Socioeconomic inequalities in the quality of primary care under Brazil's national pay-for-performance programme: a longitudinal study of family health teams. *Lancet Glob Health*. 2021;9(3):e331–e339. doi:10.1016/S2214-109X(20)30480-0.
3. Souza CDF, Nascimento ALO, Souza CAJ, Machado MF, Araújo MDP, Wanderley RA, et al. Primary care performance measurement in Brazil (Previne Brasil Program), 2022–2023. *BMC Health Serv Res*. 2024;24:949. doi:10.1186/s12913-024-11409-x.
4. Facchini LA, Tomasi E, Thumé E, Nedel FB, Venturin B, Flores-Quispe MDP, et al. Completeness of care provision and inequalities in care for people with hypertension, diabetes, and obesity: an analysis of the Brazilian National Basic Health Units Census. *Cad Saude Publica*. 2026;42(Suppl 2):e00239325. doi:10.1590/0102-311XEN239325.
5. Melo HC, Barros RD. Prevent Brazil Program: trend in primary health care indicators after performance-based financing. *Cad Saude Publica*. 2026;42:e00210825. doi:10.1590/0102-311XEN210825.
6. Albuquerque PVC, Tomasi E. Assessing hypertension care quality in Brazil: gender, race, and socioeconomic intersection in public and private services, 2013 and 2019 national health surveys. *BMC Health Serv Res*. 2024;24:939. doi:10.1186/s12913-024-11358-5.
7. Ministério da Saúde (BR). **Manual do SIAPS — Cofinanciamento da APS: Avaliação**. Disponível em: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/cofinanciamento/
8. Brasil. Conselho Nacional de Saúde. Resolução nº 674, de 6 de maio de 2022. Disponível em: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf
