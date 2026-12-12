# Rendimento domiciliar per capita mediano e classificação das equipes de Saúde da Família no cuidado à hipertensão: estudo ecológico transversal no Brasil em 2026

**Modalidade proposta:** Artigo original.

> **Aspectos éticos:** O estudo utilizou exclusivamente informações públicas e dados agregados em nível municipal, sem acesso a dados pessoais ou possibilidade de identificação individual. Não houve submissão a Comitê de Ética em Pesquisa (CEP), nem emissão de parecer, CAAE ou certificado individual de dispensa. O enquadramento pretendido considera as hipóteses descritas no artigo 26, incisos II e V, da Resolução CNS nº 674/2022 e o Ofício Circular nº 12/2023/CONEP [11,12], no contexto do Sistema Nacional de Ética em Pesquisa com Seres Humanos instituído pela Lei nº 14.874/2024 e regulamentado pelo Decreto nº 12.651/2025 [13,14]. Não se afirma aprovação nem dispensa formal. A aplicabilidade institucional e normativa deverá ser confirmada pelo autor antes da submissão.

**Resumo** — **Objetivo:** analisar a associação ecológica entre rendimento domiciliar per capita mediano municipal e proporção de equipes de Saúde da Família (eSF) classificadas como Ótimo no indicador C5/SIAPS, no segundo quadrimestre de 2026. **Métodos:** estudo ecológico transversal com dados públicos agregados do C5 e covariáveis municipais do Censo 2022. A análise principal exploratória utilizou regressão logística fracionária com peso igual por município, spline cúbico natural de quatro graus de liberdade para renda mediana e ajuste por macrorregião e logaritmo da população. **Resultados:** a análise incluiu 5.543 municípios e 54.966 equipes eSF. A associação global entre a renda e a proporção municipal de equipes eSF classificadas na categoria Ótimo foi estatisticamente significativa (Wald χ² 53,14; 4 gl; p<0,001), com desvio da linearidade (Wald χ² 43,69; 3 gl; p<0,001). As proporções ajustadas foram 78,6% (IC95% 76,0; 81,1) no 5º percentil, 63,1% (IC95% 60,6; 65,5) na mediana e 66,8% (IC95% 63,3; 70,3) no 95º percentil. **Conclusão:** observou-se associação ecológica não linear e exploratória. O resultado não demonstra causalidade nem controle pressórico individual e deve ser interpretado considerando mudanças metodológicas do C5 e reprocessamento do SIAPS.

**Palavras-chave:** Hipertensão; Atenção Primária à Saúde; Avaliação de Serviços de Saúde; Renda; Estudos Ecológicos.

## Introdução

A hipertensão arterial demanda acompanhamento longitudinal e coordenação do cuidado na Atenção Primária à Saúde (APS). Indicadores de desempenho podem apoiar o monitoramento dos serviços, mas seus resultados também refletem a organização do trabalho, a completude dos registros e o contexto socioeconômico dos territórios.

O indicador C5 do Sistema de Informação para a Atenção Primária à Saúde (SIAPS), denominado Cuidado da Pessoa com Hipertensão, classifica equipes segundo práticas assistenciais registradas para pessoas com hipertensão vinculadas. A metodologia considera consulta médica ou de enfermagem, aferição da pressão arterial, registro de peso e altura e visita domiciliar de agentes comunitários de saúde; cada domínio representa 25 pontos, com regra específica para a visita domiciliar na equipe de Atenção Primária (eAP) tipo 76 [1]. As classes são Ótimo (>75 a 100 pontos), Bom (>50 a 75), Suficiente (>25 a 50) e Regular (≤25). A classificação da equipe não equivale à prevalência de hipertensão, ao controle pressórico individual, à adesão terapêutica ou a desfechos cardiovasculares.

Estudos brasileiros já identificaram desigualdades socioeconômicas no desempenho da APS, incluindo avaliações longitudinais do Programa Nacional de Melhoria do Acesso e da Qualidade da Atenção Básica e análises de indicadores do Previne Brasil e do Sistema de Informação em Saúde para a Atenção Básica [2,3,5]. Pesquisas recentes também examinaram a completude das ações de cuidado à hipertensão e diferenças na qualidade do cuidado segundo características socioeconômicas [4,6]. Entretanto, a relação entre rendimento municipal e a distribuição de classificações do indicador C5 constitui uma pergunta específica no contexto do SIAPS.

A comparação temporal exige cautela. A Nota Metodológica C5, assinada em junho de 2026 e disponibilizada em página oficial atualizada em 2 de outubro de 2026, alterou a elegibilidade de categorias profissionais para registros de aferição da pressão arterial e antropometria. O segundo quadrimestre de 2026 compreende maio a agosto e atravessa a data de assinatura da nota. Além disso, a versão 2.2 do SIAPS, liberada em 23 de novembro de 2026, registrou reprocessamento dos componentes do Cofinanciamento da APS referentes a 2026Q2, sem detalhar o efeito específico sobre o C5 [7]. Como o extrato agregado não identifica a versão algorítmica aplicada a cada período e não há captura anterior ao reprocessamento, as diferenças entre quadrimestres não permitem inferência temporal segura.

O objetivo foi analisar a associação ecológica entre rendimento domiciliar per capita mediano municipal de 2022 e a proporção de equipes eSF classificadas como Ótimo no C5, no retrato público de 2026Q2. A análise é exploratória e não pretende estabelecer causalidade ou inferir resultados individuais.

## Métodos

### Desenho, fontes e população

Estudo observacional ecológico transversal, com município como unidade de análise e retrato público do C5 referente ao segundo quadrimestre de 2026. Os períodos 2025Q1, 2025Q2, 2025Q3 e 2026Q1 foram utilizados apenas para descrição, sem teste de tendência ou modelo longitudinal.

A extração retrospectiva inicial foi realizada em 9 de dezembro de 2026, após a liberação da versão 2.2 do SIAPS. Em 12 de dezembro de 2026, os dados públicos do SIAPS e as tabelas municipais do IBGE/SIDRA foram novamente consultados para atualização e verificação de integridade. Os arquivos processados mantiveram os mesmos hashes SHA-256 da extração inicial, sem alteração das estimativas. O desfecho foi obtido do módulo público de Cofinanciamento da APS — Avaliação, relatório “Qualidade – Conceito Obtido por Indicador”, mediante seleção do código 104, correspondente ao C5. Foram coletados cinco quadrimestres, com respostas das 27 unidades federativas em cada período. A aquisição utilizou consultas ao serviço público do SIAPS, separadas por unidade federativa e quadrimestre, sem credenciais privilegiadas. O banco reuniu 135 extratos públicos filtrados e 132.256 linhas normalizadas, preservadas com manifesto, URLs, datas de extração e hashes SHA-256. Foram utilizados exclusivamente dados públicos agregados, sem microdados, nomes ou identificadores de equipes ou pessoas. O relato considerou a diretriz STROBE para estudos observacionais e os itens pertinentes da extensão RECORD para dados de saúde coletados rotineiramente [15,16].

O rendimento nominal mensal domiciliar per capita mediano municipal de 2022 foi obtido da tabela 10295 do Sistema IBGE de Recuperação Automática (SIDRA), variável 13534 [8]. O rendimento médio per capita (variável 13431) foi usado em análise de sensibilidade. Ambos são valores nominais de julho de 2022, derivados do questionário da amostra. A população residente municipal de 2022 veio da tabela 4709 do SIDRA, variável 93 [9]. Os códigos municipais de seis dígitos divulgados pelo SIAPS foram vinculados aos códigos IBGE de sete dígitos por correspondência com a tabela pública de municípios.

Em 2026Q2 havia registros C5 para 5.544 municípios eSF e 1.065 municípios eAP. Boa Esperança do Norte (MT), criado após o Censo 2022, não possuía covariáveis censitárias próprias. Suas contagens foram mantidas nas descrições, sem imputação. Nesse quadrimestre, o município tinha duas equipes eSF e duas eAP; essas quatro equipes foram excluídas apenas dos modelos ajustados, que exigiam covariáveis censitárias. As amostras analíticas incluíram 5.543 municípios e 54.966 equipes eSF, e 1.064 municípios e 5.728 equipes eAP.

### Variáveis e análise estatística

O desfecho principal foi a proporção municipal de equipes eSF classificadas como Ótimo entre as quatro classes disponíveis (Ótimo, Bom, Suficiente e Regular). A exposição principal foi o rendimento domiciliar per capita mediano de 2022, padronizado em desvios-padrão. Macrorregião e logaritmo da população residente de 2022 foram covariáveis contextuais. A proporção de eAP Ótimo foi analisada separadamente e considerada exploratória, pois a fonte pública não distingue eAP tipos 70 e 76, embora a regra do C5 para visita domiciliar seja diferente no tipo 76.

A análise principal utilizou regressão logística fracionária (fractional logit), com uma observação por município e peso igual entre municípios, spline cúbico natural de quatro graus de liberdade para renda mediana e ajuste por macrorregião e logaritmo da população. A covariância foi estimada por HC0 robusta, com correção n/(n−1). Foram avaliados o teste de Wald global da spline, o desvio da linearidade e proporções ajustadas nos percentis 5, 25, 50, 75 e 95 da renda, com intervalos de confiança de 95%. A especificação fracionária segue a abordagem de Papke e Wooldridge [10].

Como sensibilidades, foram estimados modelos lineares para renda mediana e média, além de modelos binomiais agrupados, ponderados pelo número de equipes, que estimam a associação para a equipe média. A forma spline foi escolhida após inspeção dos dados e o protocolo v0.6 foi definido após a coleta; portanto, as análises inferenciais são exploratórias. O modelo agrupado foi interpretado com cautela em razão da dispersão de Pearson.

### Ética e uso de inteligência artificial

O estudo utilizou exclusivamente informações de acesso público e dados agregados em nível municipal, sem acesso a dados pessoais, registros individuais ou possibilidade de identificação de pessoas. Não houve submissão a Comitê de Ética em Pesquisa (CEP), nem emissão de parecer, CAAE ou certificado individual de dispensa. O enquadramento pretendido considera as hipóteses descritas no artigo 26, incisos II e V, da Resolução CNS nº 674/2022 e as orientações do Ofício Circular nº 12/2023/CONEP [11,12], no contexto do Sistema Nacional de Ética em Pesquisa com Seres Humanos instituído pela Lei nº 14.874/2024 e regulamentado pelo Decreto nº 12.651/2025 [13,14]. Não se afirma aprovação nem dispensa formal emitida por CEP. A aplicabilidade institucional e normativa deve ser confirmada pelo autor antes da submissão.

O ChatGPT (OpenAI) foi utilizado como ferramenta de apoio técnico e editorial em programação, organização de dados, interpretação preliminar de saídas estatísticas, revisão e redação. A ferramenta não foi autora, fonte primária de dados nem avaliadora independente. O registro integral dos prompts e a versão exata do modelo não foram arquivados sistematicamente. Antes da submissão, o autor deverá conferir diretamente as fontes primárias, a execução dos scripts, as estimativas, as referências e a originalidade do texto, e assumir responsabilidade integral pela versão final.

## Resultados

### Cobertura e descrição

A extração reuniu 132.256 linhas normalizadas, agrupadas em 33.064 combinações município × quadrimestre × tipo amplo de equipe. Não foram identificadas chaves duplicadas; as quatro classes estavam presentes em cada grupo validado. As proporções brutas de equipes Ótimo aumentaram entre os períodos observados, mas essa variação é apresentada apenas descritivamente, pois houve alteração metodológica do C5 e reprocessamento do SIAPS em 2026. A distribuição por quadrimestre e tipo de equipe está apresentada na Tabela 1.

A análise ajustada principal incluiu 5.543 municípios e 54.966 equipes eSF. Em relação ao total descritivo de 54.968 equipes, duas foram excluídas por pertencerem a Boa Esperança do Norte, município sem covariáveis censitárias próprias. A análise exploratória de eAP incluiu 1.064 municípios e 5.728 equipes; duas das 5.730 equipes do total descritivo pertenciam ao mesmo município e também foram excluídas do modelo ajustado. A Tabela 2 descreve a união dos municípios com registros C5 de eSF e/ou eAP e covariáveis censitárias disponíveis (n=5.568); portanto, seu universo descritivo não corresponde apenas à amostra eSF do modelo principal.

### Associação entre renda e classificação C5

No modelo principal, a spline de renda mediana apresentou associação global com a proporção municipal de equipes eSF classificadas na categoria Ótimo (Wald χ² 53,14; 4 gl; p<0,001) e desvio significativo da linearidade (Wald χ² 43,69; 3 gl; p<0,001). As proporções ajustadas foram 78,6% no 5º percentil (R$ 416,07; IC95% 76,0; 81,1), 74,9% no 25º percentil (R$ 600,00; IC95% 72,8; 77,1), 63,1% na mediana (R$ 900,00; IC95% 60,6; 65,5), 64,2% no 75º percentil (R$ 1.200,00; IC95% 61,7; 66,8) e 66,8% no 95º percentil (R$ 1.489,95; IC95% 63,3; 70,3) (Tabela 3).

A relação foi não linear, com proporções previstas menores em torno da mediana da renda do que nos extremos avaliados. No estrato eAP, a spline também apresentou associação global (Wald χ² 29,73; 4 gl; p<0,001) e desvio da linearidade (Wald χ² 20,84; 3 gl; p<0,001), mas o achado é exploratório pela impossibilidade de distinguir os subtipos 70 e 76.

Nos modelos lineares eSF, a razão de chances (odds ratio, OR) para renda mediana foi 0,88 por desvio-padrão (IC95% 0,81; 0,96; p=0,004), e para renda média, OR 0,90 (IC95% 0,83; 0,97; p=0,007). O modelo binomial agrupado apresentou OR 0,73 para renda mediana (IC95% 0,61; 0,88; p<0,001), mas a dispersão de Pearson foi 4,29, indicando sobredispersão importante. Essa análise foi mantida apenas como sensibilidade de estimando.

## Discussão

A análise transversal exploratória identificou associação ecológica não linear entre rendimento domiciliar per capita mediano municipal e a proporção de equipes eSF classificadas como Ótimo no C5/SIAPS em 2026Q2. As previsões ajustadas diminuíram do extremo inferior da distribuição de renda até a mediana e apresentaram elevação moderada no extremo superior. Portanto, os resultados não sustentam uma relação monotônica simples entre maior renda municipal e melhor classificação de equipes.

O achado deve ser interpretado no contexto de estudos anteriores que já documentaram desigualdades territoriais no desempenho da APS [2-6]. A forma não linear pode refletir fatores não mensurados, como organização local dos serviços, disponibilidade e composição de profissionais, qualidade dos registros e diferenças de capacidade administrativa. O ajuste por macrorregião e população não elimina confundimento residual. A exposição é uma medida municipal de nível de renda do Censo 2022, não de desigualdade, e pode não representar a condição econômica de 2026.

O C5 mede práticas assistenciais registradas pelas equipes para pessoas com hipertensão vinculadas. Não mede pressão arterial controlada, adesão terapêutica ou eventos cardiovasculares individuais. A interpretação também é limitada pela alteração da elegibilidade de categorias profissionais para registros de aferição da pressão arterial e antropometria, formalizada em junho de 2026, e pelo reprocessamento SIAPS 2.2 de 2026Q2, cujo efeito específico sobre o C5 não foi detalhado. Como não existe captura anterior ao reprocessamento nem identificação pública da versão algorítmica aplicada a cada competência, os períodos históricos foram comparados apenas descritivamente.

Entre as limitações adicionais estão o desenho ecológico, o uso de renda censitária sujeita a erro amostral, a ausência de covariáveis próprias para município criado após o Censo 2022, a impossibilidade de separar os subtipos eAP 70 e 76 e a seleção da spline após inspeção dos dados. Os intervalos de confiança não incorporam explicitamente dependência espacial ou correlação residual entre municípios da mesma unidade federativa. O modelo binomial agrupado apresentou sobredispersão e foi considerado apenas como análise de sensibilidade. Assim, os valores de p e intervalos são exploratórios e requerem validação em extração com metodologia harmonizada.

A principal contribuição é examinar uma associação específica entre contexto econômico municipal e classificação do cuidado à hipertensão em equipes da APS, evitando reduzir a comparação a um ranking de municípios. Estudos futuros devem utilizar séries recalculadas sob metodologia uniforme, documentação da versão aplicada por competência e desfechos adicionais de qualidade e controle pressórico que não são medidos pelo C5.

No retrato público do C5/SIAPS de 2026Q2, o rendimento domiciliar per capita mediano municipal apresentou associação ecológica não linear com a proporção de equipes eSF classificadas como Ótimo. O achado é exploratório e não demonstra causalidade ou controle pressórico individual. Alterações metodológicas e reprocessamento do SIAPS impedem interpretar as diferenças entre quadrimestres como tendência confirmada do cuidado.

## Disponibilidade de dados

Os dados públicos agregados, as bases derivadas, os scripts de análise, os manifestos de proveniência, os hashes de integridade e os resultados estão reunidos no material suplementar S1, a ser anexado à submissão para acesso dos editores e pareceristas. O arquivo não contém microdados, prontuários, nomes ou identificadores de pessoas ou equipes. Após eventual aceite, o conjunto congelado será depositado no SciELO Data, seguindo o fluxo editorial da revista, e o DOI e a referência persistente serão incorporados à versão final do manuscrito. As fontes públicas originais são identificadas nas referências [8,9].

## Uso de inteligência artificial generativa

O ChatGPT (OpenAI) foi utilizado como apoio à programação, à organização dos dados, à interpretação preliminar de saídas estatísticas e à revisão e redação do manuscrito. A ferramenta não foi autora nem fonte primária. Antes da submissão, o autor deverá confirmar a descrição do uso da ferramenta, verificar a precisão das citações e referências diretamente nas fontes originais, reproduzir ou conferir os resultados por meio dos scripts e assegurar a originalidade e a ausência de plágio. A responsabilidade pela versão submetida é integralmente do autor.

## Referências

1. Ministério da Saúde (BR). Secretaria de Atenção Primária à Saúde. Nota Metodológica C5 — Cuidado da Pessoa com Hipertensão. Versão assinada eletronicamente em 19 e 21 jun 2026; página oficial atualizada em 2 out 2026. Disponível em: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view

2. Kovacs R, Barreto JOM, da Silva EN, Borghi J, Kristensen SR, Costa DRT, et al. Socioeconomic inequalities in the quality of primary care under Brazil's national pay-for-performance programme: a longitudinal study of family health teams. Lancet Glob Health. 2021;9(3):e331–e339. https://doi.org/10.1016/S2214-109X(20)30480-0.

3. Souza CDF, Nascimento ALO, Souza CAJ, Machado MF, Araújo MDP, Wanderley RA, et al. Primary care performance measurement in Brazil (Previne Brasil Program), 2022–2023. BMC Health Serv Res. 2024;24:949. https://doi.org/10.1186/s12913-024-11409-x.

4. Facchini LA, Tomasi E, Thumé E, Nedel FB, Venturin B, Flores-Quispe MDP, et al. Completeness of care provision and inequalities in care for people with hypertension, diabetes, and obesity: an analysis of the Brazilian National Basic Health Units Census. Cad Saude Publica. 2026;42(Suppl 2):e00239325. https://doi.org/10.1590/0102-311XEN239325.

5. Melo HC, Barros RD. Prevent Brazil Program: trend in primary health care indicators after performance-based financing. Cad Saude Publica. 2026;42:e00210825. https://doi.org/10.1590/0102-311XEN210825.

6. Albuquerque PVC, Tomasi E. Assessing hypertension care quality in Brazil: gender, race, and socioeconomic intersection in public and private services, 2013 and 2019 national health surveys. BMC Health Serv Res. 2024;24:939. https://doi.org/10.1186/s12913-024-11358-5.

7. Ministério da Saúde (BR). SIAPS — Versão 2.2. Data de liberação: 23 nov 2026. Reprocessamento dos dados dos componentes do Cofinanciamento da APS referentes ao segundo quadrimestre de 2026. Disponível em: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-2-0/

8. Instituto Brasileiro de Geografia e Estatística. SIDRA: Tabela 10295 — rendimento domiciliar per capita. Censo Demográfico 2022. Disponível em: https://sidra.ibge.gov.br/tabela/10295.

9. Instituto Brasileiro de Geografia e Estatística. SIDRA: Tabela 4709 — população residente. Censo Demográfico 2022. Disponível em: https://sidra.ibge.gov.br/tabela/4709.

10. Papke LE, Wooldridge JM. Econometric methods for fractional response variables with an application to 401(k) plan participation rates. J Appl Econometrics. 1996;11(6):619–632. https://doi.org/10.1002/(SICI)1099-1255(199611)11:6<619::AID-JAE418>3.0.CO;2-1.

11. Brasil. Conselho Nacional de Saúde. Resolução nº 674, de 6 de maio de 2022. Dispõe sobre a tipificação da pesquisa e a tramitação dos protocolos de pesquisa no Sistema CEP/CONEP. Disponível em: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf.

12. Brasil. Comissão Nacional de Ética em Pesquisa. Ofício Circular nº 12/2023/CONEP/SECNS/DGIP/SE/MS, de 27 de julho de 2023. Orientações para a implementação do artigo 26 da Resolução CNS nº 674/2022. Disponível em: https://www.gov.br/conselho-nacional-de-saude/pt-br/camaras-tecnicas-e-comissoes/conep/legislacao/oficios-circulares/oficio-circular-no-12-de-27-de-julho-de-2023.pdf/view.

13. Brasil. Presidência da República. Lei nº 14.874, de 28 de maio de 2024. Dispõe sobre a pesquisa com seres humanos e institui o Sistema Nacional de Ética em Pesquisa com Seres Humanos. Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14874.htm.

14. Brasil. Presidência da República. Decreto nº 12.651, de 7 de outubro de 2025. Regulamenta a Lei nº 14.874, de 28 de maio de 2024. Disponível em: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/decreto/d12651.htm.

15. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. Lancet. 2007;370(9596):1453–1457. https://doi.org/10.1016/S0140-6736(07)61602-X.

16. Benchimol EI, Smeeth L, Guttmann A, Harron K, Moher D, Petersen I, et al. The REporting of studies Conducted using Observational Routinely-collected health Data (RECORD) statement. PLoS Med. 2015;12(10):e1001885. https://doi.org/10.1371/journal.pmed.1001885.

17. Material suplementar S1. Dados públicos agregados, códigos de análise, manifestos de proveniência e resultados da análise C5/SIAPS 2026Q2. Arquivo suplementar preparado para disponibilização aos editores e pareceristas no sistema de submissão; depósito em repositório persistente com DOI após eventual aceite.

## Tabelas

**Tabela 1. Número e proporção de equipes classificadas como Ótimo por quadrimestre e tipo de equipe, Brasil, 2025-2026**

| Quadrimestre | eSF: equipes classificadas | eSF: Ótimo, n (%) | eAP: equipes classificadas | eAP: Ótimo, n (%) |
| --- | --- | --- | --- | --- |
| 2025Q1 | 54.417 | 15.700 (28,9%) | 5.837 | 1.944 (33,3%) |
| 2025Q2 | 54.680 | 18.275 (33,4%) | 5.807 | 2.225 (38,3%) |
| 2025Q3 | 54.961 | 24.156 (44,0%) | 5.859 | 2.634 (45,0%) |
| 2026Q1 | 54.968 | 26.074 (47,4%) | 5.778 | 3.018 (52,2%) |
| 2026Q2 | 54.968 | 29.101 (52,9%) | 5.730 | 3.542 (61,8%) |

*C5: Cuidado da Pessoa com Hipertensão; eSF: equipe de Saúde da Família; eAP: equipe de Atenção Primária. Os percentuais foram calculados sobre o total de equipes classificadas em cada período.*

**Tabela 2. Características dos municípios com registros de eSF e/ou eAP e covariáveis do Censo 2022, Brasil, 2026Q2 (n=5.568)**

| Variável (Censo 2022) | Média (DP) | Mediana | P25-P75 | Mínimo-máximo |
| --- | --- | --- | --- | --- |
| Rendimento domiciliar per capita mediano (R$) | 899,45 (349,07) | 900,00 | 600,00-1.200,00 | 160,00–2.500,00 |
| Rendimento domiciliar per capita médio (R$) | 1.211,71 (493,35) | 1.182,62 | 772,49-1.520,42 | 288,65–4.299,91 |
| População residente (habitantes) | 36.467 (206.555) | 11.065 | 5.226-24.426 | 833-11.451.999 |

*DP: desvio-padrão; P25-P75: intervalo entre os percentis 25 e 75. Os rendimentos são valores nominais de 2022. Fonte: IBGE, Censo Demográfico 2022/SIDRA.*

**Tabela 3. Proporção municipal ajustada de equipes eSF classificadas como Ótimo segundo percentis do rendimento domiciliar per capita mediano, Brasil, 2026Q2 (n=5.543)**

| Percentil | Rendimento mediano (R$ nominais de 2022) | Proporção ajustada, % (IC95%) |
| --- | --- | --- |
| 5º | 416,07 | 78,6 (76,0; 81,1) |
| 25º | 600,00 | 74,9 (72,8; 77,1) |
| 50º | 900,00 | 63,1 (60,6; 65,5) |
| 75º | 1.200,00 | 64,2 (61,7; 66,8) |
| 95º | 1.489,95 | 66,8 (63,3; 70,3) |

*Estimativas do modelo de regressão logística fracionária com peso igual por município, ajustado por macrorregião e logaritmo da população residente em 2022. IC95%: intervalo de confiança de 95%.*