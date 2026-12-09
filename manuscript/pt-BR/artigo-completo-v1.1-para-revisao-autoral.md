# Rendimento domiciliar per capita mediano e classificação das equipes de Saúde da Família no cuidado à hipertensão: estudo ecológico transversal do indicador C5/SIAPS no Brasil, 2026

**Versão:** 1.1 — metadados e declarações atualizados; revisão autoral pendente, 9 de dezembro de 2026.  
**Autor único:** [nome de publicação do autor — não informado].  
**Formação declarada:** estudante de Medicina.  
**Afiliação:** pesquisador independente, Mogi das Cruzes, São Paulo, Brasil.  
**Autor correspondente:** mauricio.ngiamassi.acc@gmail.com.  
**ORCID:** https://orcid.org/0009-0007-2304-5147.  
**Status:** título, afiliação, contato, ORCID, financiamento, conflitos de interesse e agradecimentos foram atualizados com as informações fornecidas pelo autor. O nome bibliográfico do autor não foi informado; a declaração de contribuições e a descrição do uso de IA permanecem provisórias para confirmação. O autor ainda não aprovou a versão final, a exigência institucional de ética é desconhecida e a revista não foi selecionada. O projeto prevê publicação em português e inglês; a tradução integral para inglês permanece pendente. Não submeter antes de resolver esses pontos e conferir as políticas da revista.

## Resumo

**Objetivo:** analisar a associação ecológica entre rendimento domiciliar per capita mediano municipal e proporção de equipes de Saúde da Família (eSF) classificadas como Ótimo no indicador C5 do Sistema de Informação para a Atenção Primária à Saúde (SIAPS), no retrato público do segundo quadrimestre de 2026.

**Métodos:** estudo observacional ecológico transversal, com municípios como unidades de análise. Foram utilizados dados públicos agregados do C5 e covariáveis municipais do Censo Demográfico de 2022. Cinco quadrimestres (2025Q1–2026Q2) foram descritos separadamente; não se realizou inferência longitudinal, pois a metodologia C5 foi alterada em junho de 2026 e o período 2026Q2 atravessa a data da alteração. A análise principal exploratória empregou fractional logit com peso igual por município, spline cúbico natural de quatro graus de liberdade para rendimento mediano, ajuste por macrorregião e logaritmo da população municipal. O protocolo v0.6 e a forma funcional foram definidos após a coleta e inspeção dos dados; não houve registro prospectivo.

**Resultados:** a base reuniu 132.256 linhas normalizadas, com registros das 27 unidades federativas nos cinco períodos. O modelo eSF incluiu 5.543 municípios e 54.966 equipes. A associação global entre renda mediana e proporção municipal de equipes Ótimo foi estatisticamente detectável (Wald χ²=53,14; 4 gl; p<0,001), assim como o desvio da linearidade (Wald χ²=43,69; 3 gl; p<0,001). As proporções ajustadas foram 78,6% (IC95% 76,0–81,1) no 5º percentil de renda, 63,1% (60,6–65,5) na mediana e 66,8% (63,3–70,3) no 95º percentil. A análise eAP foi exploratória.

**Conclusão:** no retrato público do C5 de 2026Q2, observou-se associação ecológica não linear entre rendimento municipal e classificação das equipes eSF. O achado é exploratório, não demonstra causalidade nem controle pressórico individual e está sujeito à incerteza sobre a implementação da metodologia C5 e ao reprocessamento do SIAPS.

**Palavras-chave:** Hipertensão; Atenção Primária à Saúde; Avaliação de Serviços de Saúde; Renda; Estudos Ecológicos.

## Abstract

**English title:** Median per-capita household income and classification of Family Health Strategy teams in hypertension care: an ecological cross-sectional study of Brazil's C5/SIAPS indicator, 2026.

**Objective:** To examine the ecological association between municipal median per-capita household income and the proportion of Family Health Strategy (eSF) teams classified as Excellent by the C5 indicator of Brazil's Primary Health Care Information System (SIAPS) in the publicly available second four-month period of 2026.

**Methods:** This exploratory ecological cross-sectional study used publicly available aggregated C5 team counts and 2022 Brazilian Census municipal covariates. Five four-month periods (2025Q1–2026Q2) were described separately; no longitudinal inference was performed because the C5 methodology changed during 2026 and the 2026Q2 reference period overlapped the update. The primary exploratory analysis used an equal-municipality-weighted fractional logit model with a four-degree-of-freedom natural cubic spline for median income, adjusted for macroregion and the logarithm of municipal population. The protocol and functional form were specified after data collection and inspection.

**Results:** The dataset comprised 132,256 normalized rows, with records from all 27 federative units in each of the five periods. The primary eSF model included 5,543 municipalities and 54,966 teams. The spline showed a global association with the municipal proportion of Excellent teams (Wald χ²=53.14; 4 df; p<0.001) and significant departure from linearity (Wald χ²=43.69; 3 df; p<0.001). Adjusted proportions were 78.6% (95% CI 76.0–81.1) at the 5th income percentile, 63.1% (60.6–65.5) at the median, and 66.8% (63.3–70.3) at the 95th percentile. The eAP analysis was exploratory.

**Conclusion:** In the public 2026Q2 C5 snapshot, municipal median income showed a non-linear ecological association with eSF team classifications. The finding is exploratory, does not establish causality or individual blood-pressure control, and is subject to uncertainty about implementation of the C5 methodology and SIAPS data reprocessing.

**Keywords:** Hypertension; Primary Health Care; Health Services Research; Income; Ecological Studies.

## Introdução

A hipertensão arterial exige acompanhamento longitudinal, avaliação clínica periódica e coordenação do cuidado na Atenção Primária à Saúde (APS). Além do acesso a consultas, a organização dos serviços depende de processos consistentes de monitoramento e registro, que permitam acompanhar a continuidade das ações dirigidas às pessoas com condições crônicas. No Brasil, indicadores de desempenho da APS integram mecanismos de monitoramento e financiamento, tornando relevante compreender como os resultados registrados se distribuem entre municípios com diferentes contextos socioeconômicos.

O indicador C5 do Sistema de Informação para a Atenção Primária à Saúde (SIAPS), denominado Cuidado da Pessoa com Hipertensão, classifica equipes segundo práticas assistenciais registradas para pessoas com hipertensão vinculadas à equipe. A metodologia ministerial considera consulta com médico ou enfermeiro, aferição da pressão arterial, registro de peso e altura e visitas domiciliares de ACS/TACS; cada domínio corresponde a 25 pontos, com regra específica para a visita domiciliar na eAP tipo 76 [1]. A classificação de equipe não equivale à prevalência de hipertensão, ao controle pressórico individual, à adesão terapêutica ou a desfechos cardiovasculares. Neste estudo, foram utilizadas exclusivamente contagens públicas agregadas de equipes por município, quadrimestre, tipo amplo de equipe e classificação.

A relação entre contexto socioeconômico e desempenho de equipes da APS não é uma questão inédita em sentido amplo. Em estudo longitudinal das três rodadas do Programa Nacional de Melhoria do Acesso e da Qualidade da Atenção Básica (PMAQ) entre 2011 e 2019, Kovacs e colaboradores analisaram 13.934 equipes de Saúde da Família e identificaram gradiente socioeconômico no desempenho, com atenuação ao longo das rodadas [2]. O desempenho de indicadores relacionados à hipertensão também foi descrito no contexto do Previne Brasil em 2022–2023 [3]. Estudos recentes avaliaram a completude de ações de cuidado à hipertensão no Censo Nacional das UBS de 2024 [4] e tendências de indicadores municipais da APS/SISAB entre 2018 e 2024 [5]. Análises das Pesquisas Nacionais de Saúde de 2013 e 2019 também descreveram desigualdades na qualidade do cuidado segundo gênero, raça/cor e condição socioeconômica [6].

Painéis públicos já apresentam rankings municipais e comparações descritivas do C5. Assim, um novo ranking ou uma descrição nacional isolada acrescentaria pouco à informação disponível. A pergunta mais delimitada é se o rendimento domiciliar per capita mediano municipal se associa à distribuição de classificações no C5, desfecho específico de cuidado à hipertensão no atual arranjo do SIAPS. A exposição representa nível de rendimento municipal, não desigualdade de renda, e não permite inferir condições individuais.

Uma questão metodológica limita análises temporais. A Nota Metodológica C5 vigente foi assinada em junho de 2026 e alterou grupos de CBO elegíveis para registros de aferição da pressão arterial e antropometria. O segundo quadrimestre de 2026 abrange maio a agosto e atravessa a data de assinatura da atualização. Além disso, a versão 2.2 do SIAPS, liberada em 23 de novembro de 2026, registrou reprocessamento dos componentes do Cofinanciamento da APS referentes ao segundo quadrimestre de 2026 [7]. A documentação pública não especifica separadamente se as contagens do C5 foram alteradas por esse reprocessamento. Como a API agregada não identifica a versão algorítmica aplicada a cada período, diferenças entre quadrimestres não podem ser interpretadas com segurança como evolução real do cuidado. Por esse motivo, os cinco períodos coletados são apresentados apenas descritivamente, enquanto a associação com renda é examinada transversalmente no retrato público de 2026Q2, com ressalva explícita sobre a incerteza metodológica.

O objetivo deste estudo é estimar a associação ecológica entre rendimento domiciliar per capita mediano municipal de 2022 e a proporção de equipes eSF classificadas como Ótimo no C5 no retrato público de 2026Q2. A análise é exploratória, sem inferência causal ou individual. O estrato eAP é modelado separadamente e tratado como exploratório, pois a classificação pública não distingue os subtipos 70 e 76, que possuem regra diferente para a prática de visita domiciliar.

## Métodos

### Desenho e unidade de análise

Foi conduzido estudo observacional ecológico municipal, com análise transversal do retrato público do C5 referente ao segundo quadrimestre de 2026. A unidade de análise foi município × tipo amplo de equipe (eSF/eAP). Os períodos 2025Q1, 2025Q2, 2025Q3 e 2026Q1 foram incluídos apenas em tabelas descritivas, sem teste de tendência, modelo longitudinal ou interação entre renda e quadrimestre.

### Comparabilidade da metodologia C5

A Nota Metodológica C5 atualmente publicada foi assinada eletronicamente em 19 e 21 de junho de 2026 e alterou a elegibilidade de CBOs para procedimentos de aferição da pressão arterial e antropometria. Entre as alterações documentadas estão a inclusão de grupos profissionais adicionais e a retirada do CBO 5151-05 (Agente Comunitário de Saúde) do detalhamento específico da boa prática de aferição da pressão arterial [1]. A estrutura geral das quatro práticas e os respectivos pesos de 25 pontos foi mantida.

O período de referência de 2026Q2 (maio–agosto) sobrepõe-se à data de assinatura da versão atual. Não foi localizada documentação pública suficiente para determinar a competência exata de implementação da nova regra ou a versão utilizada no cálculo de cada período no endpoint agregado. A versão 2.2 do SIAPS, liberada em 23/11/2026, registrou reprocessamento dos componentes do Cofinanciamento da APS referentes a 2026Q2 [7]. A extração deste estudo ocorreu em 09/12/2026, após essa versão. A nota de versão não especifica quais resultados individuais do C5 foram alterados, e não existe snapshot pré-reprocessamento arquivado neste projeto para quantificar eventual diferença. Portanto, os cinco períodos não foram tratados como série metodologicamente invariável. O modelo transversal utiliza apenas a classificação que o SIAPS disponibilizava publicamente para 2026Q2 em 09/12/2026, sem comparar seu nível com os quadrimestres anteriores. Essa análise é exploratória e a incerteza temporal é reconhecida como limitação.

### Fontes de dados

O desfecho foi obtido do módulo público de Cofinanciamento da APS — Avaliação, relatório “Qualidade – Conceito Obtido por Indicador”. O endpoint público de consulta agregada seleciona o indicador C5 pelo código 104 e pelo rótulo “Cuidado da Pessoa com Hipertensão”. A coleta foi concluída para cinco quadrimestres, com resposta das 27 unidades federativas em cada período, 132.256 linhas normalizadas e 135 respostas brutas filtradas para C5, preservadas com manifesto e hashes SHA-256. O conjunto utiliza apenas informação pública agregada, sem autenticação privilegiada, dados nominais ou identificadores de equipes ou pessoas.

A exposição socioeconômica foi obtida da tabela 10295 do Sistema IBGE de Recuperação Automática (SIDRA), Censo Demográfico de 2022, variável 13534, correspondente ao rendimento nominal mensal domiciliar per capita mediano [8]. O rendimento médio per capita (variável 13431) foi utilizado em análise de sensibilidade. A população residente municipal de 2022 foi obtida da tabela 4709 do SIDRA, variável 93 [9]. A população foi usada como covariável contextual, não como denominador do C5 nem como estimativa populacional de 2026. As covariáveis foram vinculadas por código municipal IBGE de sete dígitos.

Boa Esperança do Norte (MT; código IBGE 5101837), criado em 2025, não possui covariáveis municipais separadas no Censo 2022. Suas contagens C5 foram mantidas nas descrições, mas não foram atribuídos valores de renda ou população de outro município; a observação foi excluída somente dos modelos que exigem covariáveis de 2022.

### População do estudo e elegibilidade

A população da análise de associação foi composta pelos municípios com registro C5 público e válido em 2026Q2 e covariáveis municipais do Censo 2022 disponíveis. A base C5 inclui municípios que não dispõem de covariáveis do Censo 2022, os quais permaneceram nas descrições. Ausência de resultado municipal não foi codificada como zero.

Foram incluídas apenas observações cuja origem pública, natureza agregada, classificação, município, período e tipo de equipe pudessem ser verificados. Não foram utilizados dados individuais, nominais, identificadores de pessoas ou informações de acesso restrito. Não foi realizado cálculo amostral a priori, pois a população elegível foi definida pela inclusão exaustiva dos registros municipais públicos disponíveis no recorte especificado e com covariáveis censitárias próprias.

### Desfecho

O desfecho primário foi a proporção de equipes eSF classificadas como Ótimo entre todas as equipes classificadas (Ótimo, Bom, Suficiente e Regular) no mesmo município em 2026Q2. O denominador foi calculado a partir das quatro contagens agregadas, consideradas mutuamente exclusivas no esquema validado.

O C5 é calculado a partir de práticas registradas para pessoas com hipertensão vinculadas à equipe. A classificação estudada representa a distribuição de equipes por classe de desempenho; não representa prevalência, controle pressórico individual, adesão terapêutica ou desfecho clínico. A proporção de eAP Ótimo foi considerada exploratória porque a variável pública não permite separar eAP tipos 70 e 76, embora a metodologia preveja regra específica para a visita domiciliar no tipo 76.

### Exposição e covariáveis

A exposição principal foi o rendimento nominal mensal domiciliar per capita mediano municipal de 2022, padronizado em unidades de desvio-padrão. O rendimento médio per capita foi utilizado em análise de sensibilidade. Macrorregião e logaritmo da população residente municipal de 2022 foram incluídos como covariáveis contextuais.

### Análise estatística

Inicialmente, foram descritas a cobertura municipal e a distribuição das quatro classificações por quadrimestre e tipo de equipe. Essas tabelas não foram utilizadas para testar tendência ou estimar mudança temporal.

A regressão logística fracionária modela a média condicional de uma resposta limitada ao intervalo entre zero e um por meio de uma função de ligação apropriada, sem exigir transformação ad hoc das proporções nos limites; a especificação de quasi-verossimilhança segue a abordagem de Papke e Wooldridge [10]. Para o retrato de 2026Q2, o modelo principal exploratório foi uma regressão logística fracionária (fractional logit) da proporção municipal de equipes eSF classificadas como Ótimo, com uma observação por município e peso igual para todos os municípios. A renda mediana padronizada foi modelada por spline cúbico natural com quatro graus de liberdade, com ajuste por macrorregião e logaritmo da população residente de 2022. A covariância foi estimada por HC0 robusta, com fator de correção n/(n−1). A ponderação igual responde à pergunta sobre o município médio, sem permitir que municípios com mais equipes determinem desproporcionalmente o resultado.

A forma spline foi adotada após inspeção dos dados e avaliação de especificações lineares; como essa escolha ocorreu após a inspeção e o protocolo não foi congelado prospectivamente, os resultados permanecem exploratórios. Foram apresentados o teste de Wald conjunto da spline e as proporções municipais ajustadas nos percentis 5, 25, 50, 75 e 95 do rendimento, com IC95%.

O fractional logit linear com renda mediana foi utilizado como sensibilidade de forma funcional, e o modelo linear com rendimento médio como sensibilidade de exposição. Modelos spline e lineares em eAP foram exploratórios, dada a impossibilidade de distinguir os subtipos 70 e 76. Como sensibilidade de estimando, foram ajustados modelos binomiais agrupados para contagens Ótimo versus demais classificações, ponderando municípios pelo número de equipes. Essa sensibilidade estima associação para a equipe média e foi apresentada separadamente, não como substituta do modelo principal.

Foram avaliados o posto completo da matriz de desenho, convergência, finitude dos coeficientes e erros-padrão, intervalos de confiança e estabilidade das estimativas. A dispersão de Pearson foi relatada nos modelos binomiais agrupados. Não foi feita inferência causal ou individual. Os valores de p e intervalos de confiança são exploratórios; não houve correção para multiplicidade das especificações.

### Potenciais fontes de viés

A validação automatizada de códigos municipais, chaves, categorias, contagens e correspondência territorial foi utilizada para reduzir erros de processamento e vinculação. A ausência de registro público não foi convertida em zero, e não foram imputadas covariáveis para municípios sem estimativa censitária própria. A análise ajustou por macrorregião e porte populacional, mas permanece sujeita a confundimento residual, erro amostral das estimativas municipais de renda, diferenças na composição das equipes e variações na qualidade e oportunidade dos registros. A alteração metodológica do C5 e o reprocessamento do SIAPS são tratados como fontes de incerteza da mensuração, não como mudanças comprovadas no cuidado.

### Ética e governança

O estudo utilizou exclusivamente informações de acesso público e dados disponibilizados de forma agregada, sem possibilidade de identificação individual, sem recrutamento, contato, intervenção, prontuários, microdados ou identificadores pessoais. O artigo 26, incisos II e V, da Resolução CNS nº 674/2022 prevê dispensa de apreciação pelo Sistema CEP/CONEP para pesquisas que se enquadrem exclusivamente nessas hipóteses [11]. O Ofício Circular nº 12/2023/CONEP orienta a aplicação desse artigo e reforça a necessidade de que todo o protocolo se enquadre nas hipóteses pertinentes [12]. Com base no escopo documentado, o estudo parece compatível com essas hipóteses, mas isso não constitui parecer formal ou certificado individual de dispensa. O autor informou que a exigência de sua instituição é desconhecida; portanto, a situação institucional e eventual exigência editorial permanecem pendentes de confirmação antes da submissão. Não houve submissão nem emissão de parecer individual por CEP/CONEP. Qualquer inclusão de dados restritos, individuais ou potencialmente identificáveis exige interromper a atividade e reavaliar o enquadramento antes de prosseguir.

### Reprodutibilidade e uso de inteligência artificial

Os dados brutos públicos foram preservados com URL, data de acesso, filtros, metadados e hashes SHA-256. A preparação das covariáveis, validações, análises, tabelas e figuras foi executada por scripts versionados. Nenhum dado, resultado, DOI ou referência deve ser considerado validado sem conferência da fonte correspondente.

O relato foi organizado com o checklist STROBE para estudos transversais como orientação de transparência, sem tratar a diretriz como instrumento de avaliação da qualidade metodológica ou substituto da validação científica [13]. O artigo prevê um único autor humano, responsável pelas decisões científicas, pela verificação das fontes, pela interpretação, pela integridade e pela aprovação final. Ferramentas de inteligência artificial auxiliaram programação, organização, análise e edição linguística; não são autoras nem foram apresentadas como segundo avaliador independente. A declaração de contribuições e o escopo exato do apoio de IA deverão ser confirmados pelo autor antes da submissão.

## Resultados

### Cobertura e base analítica

A extração pública do SIAPS foi realizada em 09/12/2026 para cinco quadrimestres (2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2). Houve resposta das 27 unidades federativas em cada período. Foram arquivados 135 extratos públicos filtrados para o indicador C5 e gerada uma base normalizada com 132.256 linhas, correspondentes a município, quadrimestre, tipo amplo de equipe e classificação. Os arquivos brutos, os dados derivados e seus hashes SHA-256 estão versionados no repositório.

As covariáveis municipais do Censo 2022 foram obtidas para rendimento domiciliar per capita mediano e médio e população residente. Boa Esperança do Norte (MT), município criado após o Censo 2022, permaneceu nas descrições do C5, mas não recebeu covariáveis imputadas de outro município. No recorte de 2026Q2, havia registros C5 para 5.544 municípios eSF e 1.065 municípios eAP; Boa Esperança do Norte foi a única localidade sem covariáveis censitárias e foi excluída apenas dos modelos ajustados. Assim, a análise ajustada incluiu 5.543 municípios eSF e 1.064 municípios eAP.

### Distribuição descritiva das classificações

As proporções brutas observadas de equipes classificadas como Ótimo foram de 28,9% nas eSF e 33,3% nas eAP em 2025Q1, e de 52,9% e 61,8%, respectivamente, em 2026Q2. As contagens e proporções completas estão apresentadas na Tabela 1; os valores são apresentados lado a lado apenas descritivamente.

**Tabela 1. Proporção bruta de equipes classificadas como Ótimo por quadrimestre e tipo de equipe.**

| Quadrimestre | eSF: equipes classificadas | eSF: Ótimo, n (%) | eAP: equipes classificadas | eAP: Ótimo, n (%) |
|---|---:|---:|---:|---:|
| 2025Q1 | 54.417 | 15.700 (28,9%) | 5.837 | 1.944 (33,3%) |
| 2025Q2 | 54.680 | 18.275 (33,4%) | 5.807 | 2.225 (38,3%) |
| 2025Q3 | 54.961 | 24.156 (44,0%) | 5.859 | 2.634 (45,0%) |
| 2026Q1 | 54.968 | 26.074 (47,4%) | 5.778 | 3.018 (52,2%) |
| 2026Q2 | 54.968 | 29.101 (52,9%) | 5.730 | 3.542 (61,8%) |

Essas diferenças são exclusivamente descritivas. Não foram interpretadas como melhora temporal do cuidado, pois a Nota Metodológica C5 foi alterada em junho de 2026, o período 2026Q2 atravessa a data de assinatura e a fonte pública não identifica a versão do cálculo aplicada a cada quadrimestre. A extração foi posterior ao reprocessamento SIAPS 2.2 de 2026Q2, cujo efeito específico sobre C5 não foi discriminado [7].

### Seleção e tamanho da população analítica

No segundo quadrimestre de 2026, havia registros C5 públicos para 5.544 municípios eSF e 1.065 municípios eAP. Um município, Boa Esperança do Norte (MT), não possuía covariáveis próprias do Censo 2022 e foi excluído apenas das análises ajustadas. As amostras analíticas compreenderam 5.543 municípios eSF e 1.064 municípios eAP. O modelo principal eSF abrangeu 54.966 equipes classificadas; o modelo exploratório eAP, 5.728 equipes. A ausência de registro C5 em outros municípios não foi tratada como ausência de equipes nem como desempenho zero.

### Características municipais na amostra com dados completos

A Tabela 3 descreve as covariáveis censitárias dos 5.568 municípios com registros C5 em pelo menos um dos dois estratos de equipe em 2026Q2 e com dados do Censo 2022 disponíveis. Portanto, o número não corresponde ao total de municípios brasileiros nem ao número de municípios do modelo principal eSF. As variáveis de rendimento são valores nominais de 2022 e caracterizam nível municipal de rendimento, não desigualdade.

**Tabela 3. Características socioeconômicas e populacionais dos municípios com C5 e covariáveis disponíveis, 2026Q2.**

| Variável (Censo 2022) | Municípios, n | Média | DP | Mediana | P25 | P75 | Mínimo–máximo |
|---|---:|---:|---:|---:|---:|---:|---:|
| Rendimento domiciliar per capita mediano (R$) | 5.568 | 899,45 | 349,07 | 900,00 | 600,00 | 1.200,00 | 160,00–2.500,00 |
| Rendimento domiciliar per capita médio (R$) | 5.568 | 1.211,71 | 493,35 | 1.182,62 | 772,49 | 1.520,42 | 288,65–4.299,91 |
| População residente (habitantes) | 5.568 | 36.467 | 206.555 | 11.065 | 5.226 | 24.426 | 833–11.451.999 |

*Fonte:* IBGE/SIDRA, Censo Demográfico 2022; estatísticas reproduzíveis em `results/municipal-covariate-description-2026Q2.csv`. DP: desvio-padrão; P25/P75: percentis 25 e 75. O elevado desvio-padrão populacional reflete a assimetria da distribuição de tamanho municipal. Valores de rendimento são nominais de 2022.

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

A análise eAP apresentou associação global na especificação spline, mas deve ser interpretada com maior cautela. A classificação agregada não separa os subtipos 70 e 76, embora o C5 estabeleça regra específica para a prática de visita domiciliar na eAP tipo 76. Assim, o resultado eAP não permite controlar essa diferença de composição.

### Interpretação e relação com a literatura

A literatura brasileira já descreveu desigualdades socioeconômicas no desempenho de equipes da APS. Na avaliação do PMAQ, Kovacs e colaboradores observaram diferenças de desempenho relacionadas ao contexto socioeconômico das equipes e municípios, com variação entre rodadas [2]. Estudos sobre o Previne Brasil e o SISAB também documentaram heterogeneidade territorial em indicadores de acompanhamento da hipertensão [3,5]. Esses antecedentes tornam inadequado interpretar a presente análise como demonstração de que a renda municipal, isoladamente, determina a qualidade do cuidado.

A forma não linear observada pode refletir a combinação de condições territoriais e organizacionais não mensuradas, diferenças na composição das equipes, disponibilidade de profissionais, organização da APS, qualidade e completude dos registros e precisão das estimativas municipais de rendimento. O modelo ajustou por macrorregião e porte populacional, mas não dispõe de medidas municipais comparáveis de todos esses fatores. Portanto, as previsões devem ser lidas como associações ecológicas ajustadas, não como mecanismos explicativos.

O C5 representa práticas assistenciais registradas pelas equipes para pessoas com hipertensão vinculadas. Uma classificação Ótimo não equivale a pressão arterial controlada, adesão terapêutica, redução de eventos cardiovasculares ou melhor resultado clínico individual. A interpretação deve permanecer restrita ao desempenho documental e organizacional definido pelo indicador.

### Comparabilidade temporal e reprocessamento

As diferenças brutas nas distribuições de C5 entre 2025Q1 e 2026Q2 foram apresentadas apenas descritivamente. A Nota Metodológica C5 vigente foi assinada em junho de 2026, alterando a elegibilidade de grupos profissionais para aferição da pressão arterial e antropometria. Como o período 2026Q2 abrange maio a agosto e o endpoint não informa qual versão do cálculo foi aplicada a cada competência, não é possível distinguir com segurança mudanças reais no desempenho de alterações na metodologia, no registro ou em reprocessamentos retroativos.

A versão 2.2 do SIAPS, liberada em 23/11/2026, registrou reprocessamento dos componentes do Cofinanciamento da APS relativos a 2026Q2 [7]. A extração usada ocorreu em 09/12/2026, portanto depois dessa atualização. A documentação não identifica separadamente o efeito do reprocessamento sobre o C5. Sem snapshot anterior à versão 2.2, não foi possível medir a magnitude de eventual revisão nas contagens. Por essa razão, não foram estimados modelos longitudinais nem tendências temporais. Mesmo a análise transversal de 2026Q2 é exploratória, pois o quadrimestre inclui meses anteriores e posteriores à assinatura da nota vigente e não há documentação pública da competência exata de implementação.

### Pontos fortes e limitações

Entre os pontos fortes estão o uso de fonte pública oficial, a cobertura das 27 unidades federativas, a preservação de extratos e hashes, a validação automatizada de chaves e categorias, o vínculo municipal com covariáveis do IBGE e a disponibilização do código para reprodução. A análise separou eSF e eAP e não imputou covariáveis ausentes para município criado após o Censo de 2022.

As limitações são substanciais. Primeiro, o desenho ecológico não permite inferir associações individuais nem estabelecer causalidade. Segundo, o rendimento domiciliar per capita mediano é uma medida municipal de nível de renda do Censo 2022, derivada do questionário da amostra e sujeita a erro amostral; não é medida direta de desigualdade e pode não representar a situação econômica de 2026. Terceiro, a análise ajustada depende de covariáveis de 2022, e municípios criados posteriormente, como Boa Esperança do Norte, foram mantidos nas descrições sem imputação de valores de outros municípios.

Quarto, o C5 é sensível à qualidade, completude e oportunidade dos registros e não mede diretamente controle pressórico individual ou desfechos clínicos. Quinto, a mudança na elegibilidade de CBOs em junho de 2026, a sobreposição dessa data com 2026Q2 e o reprocessamento SIAPS 2.2 sem detalhamento do efeito específico sobre C5 limitam a interpretação do retrato transversal. Sexto, a fonte pública não permite distinguir eAP tipos 70 e 76, de modo que a análise eAP é exploratória.

Sétimo, a forma spline foi selecionada após inspeção da associação nos dados e o protocolo não foi congelado prospectivamente; os testes e intervalos apresentados devem ser considerados exploratórios, sujeitos a validação em outra extração ou período metodologicamente harmonizado. O modelo binomial agrupado apresentou sobredispersão importante e foi mantido apenas como sensibilidade de estimando. Por fim, possíveis fatores de confusão territoriais e organizacionais não medidos, além da ausência de medidas de composição das equipes e de qualidade de registro, podem explicar parte da associação observada. A covariância HC0 é robusta à heterocedasticidade, mas não modela explicitamente autocorrelação espacial nem dependência residual entre municípios de uma mesma unidade federativa; essa possível estrutura de correlação pode afetar a precisão dos intervalos de confiança e deve ser examinada em validações futuras.

A generalização é restrita aos municípios com classificação pública C5 e covariáveis censitárias disponíveis no retrato de 2026Q2. Os resultados não podem ser extrapolados para pessoas com hipertensão, profissionais individuais, equipes sem classificação pública ou períodos calculados sob versões metodológicas diferentes.

### Implicações

Os resultados sugerem que rankings municipais isolados podem ocultar heterogeneidade relevante na relação entre contexto econômico e classificação de equipes. Em estudos futuros, a disponibilidade de versões de cálculo por competência, séries recalculadas sob uma metodologia única e informações municipais adicionais poderia permitir uma análise temporal mais confiável. Para avaliação de impacto clínico, seriam necessários desfechos individuais ou populacionais de controle pressórico, que não são medidos pelo C5 e não fazem parte deste estudo.

## Conclusão

No retrato público do C5/SIAPS referente ao segundo quadrimestre de 2026, o rendimento domiciliar per capita mediano municipal apresentou associação ecológica não linear com a proporção de equipes eSF classificadas como Ótimo. A relação não foi monotônica e não deve ser interpretada como efeito causal da renda ou como medida de controle pressórico individual. A comparação entre quadrimestres foi mantida apenas descritiva devido à alteração metodológica do C5 em 2026, à falta de identificação da versão aplicada a cada período e ao reprocessamento SIAPS 2.2 de 2026Q2. Os achados são exploratórios e requerem validação em dados cuja metodologia seja comprovadamente uniforme.

## Declarações

**Autoria e identificação:** estudo de autoria única humana. Nome de publicação do autor: [não informado; confirmar antes da submissão]. Formação declarada: estudante de Medicina. Afiliação: pesquisador independente, Mogi das Cruzes, São Paulo, Brasil. Autor correspondente: mauricio.ngiamassi.acc@gmail.com. ORCID: https://orcid.org/0009-0007-2304-5147. Ferramentas de inteligência artificial não são autoras nem coautoras.

**Aprovação ética:** foram utilizados dados exclusivamente públicos e agregados, sem identificadores individuais. O artigo 26, incisos II e V, da Resolução CNS nº 674/2022 prevê hipóteses de dispensa de apreciação pelo Sistema CEP/CONEP [11]. O escopo documentado parece compatível com essas hipóteses, conforme orientação do Ofício Circular nº 12/2023/CONEP [12], mas não há parecer ou certificado individual de dispensa. O autor informou que não sabe se existe exigência institucional aplicável. Essa exigência e eventuais requisitos da revista devem ser confirmados antes da submissão; não se declara aprovação ética nem dispensa formal emitida por CEP/CONEP.

**Consentimento:** não aplicável ao uso exclusivo de dados públicos agregados, condicionado à confirmação de que nenhum dado individual identificável foi utilizado.

**Disponibilidade dos dados e código:** bases agregadas, manifestos, hashes, scripts, resultados e documentos metodológicos estão disponíveis em https://github.com/sunxsaturn/Hypertension-Primary-Care-Study.

**Contribuição do autor (declaração provisória):** o autor informa participação na concepção do estudo, definição metodológica, organização dos dados, programação, análise estatística, interpretação dos resultados e redação. Essa lista foi registrada conforme resposta preliminar do autor e deverá ser confirmada ou corrigida por ele para refletir exclusivamente as atividades efetivamente realizadas.

**Uso de inteligência artificial (declaração provisória):** conforme informação preliminar do autor, ChatGPT foi utilizado como assistência técnica e editorial em programação, organização de dados, análise, revisão e redação. O escopo exato das tarefas deverá ser conferido pelo autor e adequado às políticas da revista escolhida. ChatGPT não é autor, não realizou avaliação independente e não substitui a responsabilidade do autor humano, que deverá verificar fontes, código, dados, resultados, referências e conclusões antes da submissão.

**Financiamento:** o estudo não recebeu financiamento específico.

**Conflitos de interesse:** o autor declara não possuir conflitos de interesse relacionados a este estudo.

**Agradecimentos:** não há agradecimentos adicionais a declarar.

**Revista e idioma:** a revista permanece em aberto, sem periódico selecionado. O projeto prevê versões em português e inglês; a tradução integral para inglês ainda não foi concluída.

## Referências

1. Ministério da Saúde (BR). Secretaria de Atenção Primária à Saúde. **Nota Metodológica C5 — Cuidado da Pessoa com Hipertensão**. Publicada em 23 set 2025; atualizada em 2 out 2026. Disponível em: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view

2. Kovacs R, Barreto JOM, da Silva EN, Borghi J, Kristensen SR, Costa DRT, et al. Socioeconomic inequalities in the quality of primary care under Brazil's national pay-for-performance programme: a longitudinal study of family health teams. *Lancet Glob Health*. 2021;9(3):e331–e339. doi:10.1016/S2214-109X(20)30480-0.

3. Souza CDF, Nascimento ALO, Souza CAJ, Machado MF, Araújo MDP, Wanderley RA, et al. Primary care performance measurement in Brazil (Previne Brasil Program), 2022–2023. *BMC Health Serv Res*. 2024;24:949. doi:10.1186/s12913-024-11409-x.

4. Facchini LA, Tomasi E, Thumé E, Nedel FB, Venturin B, Flores-Quispe MDP, et al. Completeness of care provision and inequalities in care for people with hypertension, diabetes, and obesity: an analysis of the Brazilian National Basic Health Units Census. *Cad Saude Publica*. 2026;42(Suppl 2):e00239325. doi:10.1590/0102-311XEN239325.

5. Melo HC, Barros RD. Prevent Brazil Program: trend in primary health care indicators after performance-based financing. *Cad Saude Publica*. 2026;42:e00210825. doi:10.1590/0102-311XEN210825.

6. Albuquerque PVC, Tomasi E. Assessing hypertension care quality in Brazil: gender, race, and socioeconomic intersection in public and private services, 2013 and 2019 national health surveys. *BMC Health Serv Res*. 2024;24:939. doi:10.1186/s12913-024-11358-5.

7. Ministério da Saúde (BR). **SIAPS — Versão 2.2**. Data de liberação: 23 nov 2026. Reprocessamento dos dados dos componentes do Cofinanciamento da APS referentes ao segundo quadrimestre de 2026. Disponível em: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-2-0/

8. Instituto Brasileiro de Geografia e Estatística. **SIDRA: Tabela 10295 — rendimento domiciliar per capita**. Censo Demográfico 2022. Disponível em: https://sidra.ibge.gov.br/tabela/10295.

9. Instituto Brasileiro de Geografia e Estatística. **SIDRA: Tabela 4709 — população residente**. Censo Demográfico 2022. Disponível em: https://sidra.ibge.gov.br/tabela/4709.

10. Papke LE, Wooldridge JM. Econometric methods for fractional response variables with an application to 401(k) plan participation rates. *J Appl Econometrics*. 1996;11(6):619–632. doi:10.1002/(SICI)1099-1255(199611)11:6<619::AID-JAE418>3.0.CO;2-1.

11. Brasil. Conselho Nacional de Saúde. Resolução nº 674, de 6 de maio de 2022. Dispõe sobre a tipificação da pesquisa e a tramitação dos protocolos de pesquisa no Sistema CEP/CONEP. Disponível em: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf.

12. Brasil. Comissão Nacional de Ética em Pesquisa. Ofício Circular nº 12/2023/CONEP/SECNS/DGIP/SE/MS, de 27 de julho de 2023. Orientações para a implementação do artigo 26 da Resolução CNS nº 674/2022. Disponível em: https://www.gov.br/conselho-nacional-de-saude/pt-br/camaras-tecnicas-e-comissoes/conep/legislacao/oficios-circulares/oficio-circular-no-12-de-27-de-julho-de-2023.pdf/view.

13. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP; STROBE Initiative. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. *Lancet*. 2007;370(9596):1453–1457. doi:10.1016/S0140-6736(07)61602-X.
