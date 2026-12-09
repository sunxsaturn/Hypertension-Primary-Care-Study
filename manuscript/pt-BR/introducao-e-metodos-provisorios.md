# Manuscrito provisório — introdução e métodos planejados

> **Status editorial:** rascunho de trabalho. A coleta pública C5 foi concluída para cinco quadrimestres e passou pelas validações estruturais de cobertura, chaves e contagens. A análise descritiva e os modelos ajustados estão em execução/validação; este documento ainda não contém resultados inferenciais nem conclusões e não é uma versão para submissão.

## Título provisório

**Rendimento domiciliar per capita e evolução da classificação de equipes no cuidado à pessoa com hipertensão na Atenção Primária à Saúde brasileira: estudo ecológico longitudinal com dados públicos do SIAPS, 2025–2026.**

## Introdução

A hipertensão arterial exige acompanhamento longitudinal, avaliação clínica periódica e coordenação do cuidado na Atenção Primária à Saúde (APS). Além do acesso a consultas, a organização dos serviços depende de processos consistentes de monitoramento e registro, que permitam acompanhar a continuidade das ações dirigidas às pessoas com condições crônicas. No Brasil, indicadores de desempenho da APS passaram a integrar mecanismos de monitoramento e financiamento, tornando relevante compreender não apenas a evolução de seus resultados, mas também sua distribuição entre municípios e contextos socioeconômicos.

O indicador C5 do Sistema de Informação para a Atenção Primária à Saúde (SIAPS), denominado Cuidado da Pessoa com Hipertensão, deriva de práticas assistenciais registradas para pessoas com hipertensão vinculadas às equipes. A Nota Metodológica C5 define quatro domínios de igual peso — consulta com médico/enfermeiro, aferição da pressão arterial, registro de peso e altura e visitas domiciliares de ACS/TACS — e estabelece uma regra específica para a prática de visita domiciliar na equipe de Atenção Primária do tipo 76 [1]. A fonte pública utilizada neste estudo não fornece registros individuais: apresenta contagens agregadas de equipes em classes de desempenho, por município, quadrimestre e tipo amplo de equipe. A classificação agregada de equipe não equivale à prevalência de hipertensão, à proporção individual de pacientes com pressão controlada, à adesão terapêutica ou a um desfecho cardiovascular.

Estudos brasileiros já examinaram a relação entre contexto socioeconômico e desempenho da APS. Em um estudo longitudinal das três rodadas do PMAQ entre 2011 e 2019, Kovacs e colaboradores analisaram 13.934 equipes de Saúde da Família e identificaram mudança no gradiente socioeconômico do desempenho ao longo do programa [2]. O desempenho de indicadores de hipertensão também foi descrito no contexto do Previne Brasil em 2022–2023, em análise ecológica territorial [3]. Mais recentemente, a análise do Censo Nacional das Unidades Básicas de Saúde de 2024, com 44.938 unidades, avaliou a completude de 14 ações de cuidado relacionadas à hipertensão e desigualdades segundo características municipais e dos serviços [4]. Outro estudo ecológico analisou tendências de sete indicadores municipais da APS entre 2018 e 2024, com dados do SISAB, incluindo o acompanhamento de pessoas com hipertensão [5]. Análises das Pesquisas Nacionais de Saúde de 2013 e 2019 também descreveram desigualdades na qualidade do cuidado segundo gênero, raça/cor e condição socioeconômica [6].

Painéis públicos já apresentam rankings municipais e tendências descritivas do C5. Assim, uma nova descrição nacional, um mapa ou uma classificação dos municípios por desempenho acrescentaria pouco à informação disponível. Também não seria correto reivindicar como inédita a relação entre renda local e desempenho longitudinal de equipes da APS, já investigada no PMAQ. A questão específica deste estudo é examinar se o rendimento domiciliar per capita mediano municipal se associa à distribuição de classificações no indicador C5 do SIAPS — desfecho específico para o cuidado à hipertensão no atual arranjo de monitoramento — e se essa associação varia entre quadrimestres comparáveis. O rendimento domiciliar per capita mediano pode caracterizar o nível de recursos econômicos de um município, embora não represente diretamente desigualdade de renda e não permita inferir condições individuais.

Diante disso, este estudo pretende analisar a associação entre o rendimento domiciliar per capita mediano municipal, medido no Censo Demográfico de 2022, e a proporção de equipes classificadas como Ótimo no C5 ao longo de quadrimestres públicos comparáveis de 2025 e 2026. A análise será ecológica, não causal, e se limitará a dados públicos agregados. O objetivo não é estimar controle pressórico individual, mas caracterizar como o desempenho registrado das equipes se distribui em municípios com diferentes contextos econômicos.

## Métodos

### Desenho e unidade de análise

Será conduzido um estudo observacional ecológico longitudinal, com estrutura de painel. A unidade de observação prevista é município × quadrimestre × tipo amplo de equipe (eSF/eAP), com contagens de equipes nas quatro classificações. Os períodos candidatos são 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2. A inclusão de cada período dependerá da disponibilidade confirmada no catálogo oficial, da coleta real e da validação de comparabilidade. O endpoint público inspecionado identifica a categoria ampla eSF/eAP, mas não demonstrou distinguir os subtipos de eAP 70 e 76; essa limitação será explicitada.

### Fontes de dados

O desfecho será obtido do módulo público de Cofinanciamento da APS — Avaliação, relatório “Qualidade – Conceito Obtido por Indicador”. O manual descreve filtros por quadrimestre, UF e município e exportação de resultados agregados [7]. O endpoint público de consulta agregada foi identificado; o indicador C5 é selecionado pelo código 104 e pelo rótulo “Cuidado da Pessoa com Hipertensão”. A coleta foi concluída para os cinco quadrimestres de 2025Q1 a 2026Q2. Todas as 27 UFs responderam em cada período, resultando em 132.256 linhas normalizadas e 135 arquivos brutos C5 gzip, acompanhados de manifesto e hashes. Os municípios com C5 variaram de 5.567 a 5.570 por período. Não haverá acesso a áreas restritas, autenticação privilegiada, dados nominais ou identificadores de equipes/pessoas.

A exposição socioeconômica será obtida da tabela 10295 do Sistema IBGE de Recuperação Automática (SIDRA), Censo Demográfico de 2022, variável 13534, correspondente ao rendimento nominal mensal domiciliar per capita mediano, selecionando as categorias totais de sexo, cor ou raça e grupo de idade. O rendimento médio per capita (variável 13431) será considerado em análise complementar. A coleta automatizada da fonte pública já foi validada para 5.570 municípios, sem valores ausentes nas duas variáveis. Os valores são nominais, referidos a julho de 2022, e derivam do questionário da amostra do Censo; suas limitações de precisão serão consideradas.

A população residente municipal de 2022 será obtida da tabela 4709 do SIDRA, variável 93. A coleta foi validada para 5.570 municípios e vinculada às variáveis de renda pelo código IBGE de sete dígitos. Boa Esperança do Norte (MT; código 5101837), criado em 2025, não possui covariáveis municipais separadas no Censo 2022. Suas contagens C5 serão mantidas nas descrições, mas não serão atribuídos valores de renda ou população de outro município; essa observação será excluída somente dos modelos que exigem covariáveis de 2022. A população será utilizada para caracterizar o porte municipal e como covariável contextual candidata. Não será utilizada como denominador do C5 nem interpretada como estimativa populacional de 2025 ou 2026.

### População do estudo e elegibilidade

A população analítica será composta pelos municípios com dados C5 públicos e válidos em cada quadrimestre incluído. O banco socioeconômico auxiliar abrange 5.570 municípios, mas isso não implica que todos terão observação C5 em todos os períodos. Municípios sem resultado público em determinado quadrimestre não serão classificados como zero e não serão considerados como equipes sem desempenho.

Serão incluídas apenas observações cuja origem pública, natureza agregada, classificação, período, município e tipo de equipe possam ser verificados. Arquivos com dados individuais, nominais, identificadores de pessoas ou informações de acesso restrito serão excluídos e interromperão a coleta.

### Desfecho

O desfecho primário candidato será a proporção de equipes classificadas como Ótimo no C5 entre todas as equipes classificadas no mesmo município, quadrimestre e tipo de equipe. O denominador será a soma das equipes nas categorias Ótimo, Bom, Suficiente e Regular. Esse cálculo somente será realizado após confirmar que as quatro categorias são mutuamente exclusivas e exaustivas na exportação oficial.

A metodologia C5 calcula o desempenho da equipe a partir de práticas registradas para pessoas com hipertensão vinculadas à equipe, com quatro domínios de peso igual e regra específica de visita domiciliar para eAP tipo 76 [1]. Neste estudo, entretanto, o desfecho é apenas a contagem agregada de equipes classificadas. O desfecho primário será a proporção de equipes Ótimo entre todas as equipes classificadas (Ótimo, Bom, Suficiente e Regular) no mesmo município, quadrimestre e tipo amplo de equipe. O denominador só será calculado se as quatro categorias forem confirmadas como exaustivas e mutuamente exclusivas. As análises serão estratificadas em eSF e eAP; não será inferida a categoria de eAP tipo 76 se ela não estiver disponível na fonte agregada.

### Exposição principal e covariáveis

A exposição principal será o rendimento nominal mensal domiciliar per capita mediano municipal de 2022, padronizado em unidades de desvio-padrão. O rendimento médio per capita será utilizado em análise de sensibilidade. Macrorregião e logaritmo da população residente municipal de 2022 serão covariáveis contextuais candidatas, com avaliação de colinearidade e parcimônia.

### Análise estatística planejada

Inicialmente, serão descritas a cobertura, a completude e a distribuição das classificações C5 por município, quadrimestre, região e tipo de equipe. Serão calculadas contagens e proporções das quatro categorias, desde que os denominadores sejam válidos.

O modelo principal candidato será uma regressão binomial agrupada para a contagem de equipes Ótimo em relação ao total de equipes classificadas, com rendimento mediano padronizado, quadrimestre como variável categórica e interação entre rendimento e quadrimestre. Macrorregião e logaritmo da população de 2022 serão considerados como covariáveis contextuais.

Como as observações se repetirão nos municípios, será considerada uma abordagem de Equações de Estimação Generalizadas (GEE) binomial, com município como unidade de agrupamento e erros-padrão robustos. Os modelos serão ajustados separadamente para eSF e eAP, se houver dados suficientes e estabilidade. Modelos mistos ou beta-binomiais poderão ser avaliados em análises de sensibilidade, se a estrutura dos dados, a sobredispersão e os diagnósticos justificarem. A distinção eAP 70/76 não será presumida se não estiver na variável pública.

Serão examinados ajuste, sobredispersão, resíduos, observações influentes, estabilidade dos coeficientes e dados ausentes por período. Ausências não serão imputadas como zero. Serão relatadas estimativas com intervalos de confiança de 95%, denominadores e limitações de precisão. Não será feita inferência causal nem inferência individual a partir de dados ecológicos. A escolha final do modelo será documentada antes da análise de associação e após inspeção do esquema real da exportação.

### Ética e governança

O protocolo está limitado a informações públicas e agregadas, sem recrutamento, contato, intervenção, prontuários, microdados individuais ou identificadores pessoais. O enquadramento pretendido é o artigo 26, incisos II e V, da Resolução CNS nº 674/2022, relativo a pesquisas com informações de acesso público e dados exclusivamente agregados sem possibilidade de identificação individual [6]. Esse enquadramento depende de todas as fontes e procedimentos permanecerem integralmente dentro dessas hipóteses; não constitui aprovação ética emitida por CEP/CONEP. Qualquer alteração para dados individuais, restritos ou identificáveis interromperá o fluxo até nova avaliação.

### Reprodutibilidade e uso de inteligência artificial

Os dados brutos públicos serão preservados sem alteração, com URL, data de acesso, filtros, metadados e hashes SHA-256. A preparação das covariáveis, validações, análises, tabelas e figuras será executada por scripts versionados. Nenhum dado, resultado, DOI ou referência será inventado.

O artigo terá um único autor humano, responsável pelas decisões científicas, validação das fontes, interpretação, integridade e aprovação final. Ferramentas de inteligência artificial poderão auxiliar programação, organização, revisão de linguagem e tradução; não serão autoras nem serão apresentadas como segundo avaliador independente.

## Referências

1. Ministério da Saúde (BR). Secretaria de Atenção Primária à Saúde. **Nota Metodológica C5 — Cuidado da Pessoa com Hipertensão**. Publicada em 23 set 2025; atualizada em 2 out 2026. Disponível em: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view
2. Kovacs R, Barreto JOM, da Silva EN, Borghi J, Kristensen SR, Costa DRT, et al. Socioeconomic inequalities in the quality of primary care under Brazil's national pay-for-performance programme: a longitudinal study of family health teams. *Lancet Glob Health*. 2021;9(3):e331–e339. doi:10.1016/S2214-109X(20)30480-0.
3. Souza CDF, Nascimento ALO, Souza CAJ, Machado MF, Araújo MDP, Wanderley RA, et al. Primary care performance measurement in Brazil (Previne Brasil Program), 2022–2023. *BMC Health Serv Res*. 2024;24:949. doi:10.1186/s12913-024-11409-x.
4. Facchini LA, Tomasi E, Thumé E, Nedel FB, Venturin B, Flores-Quispe MDP, et al. Completeness of care provision and inequalities in care for people with hypertension, diabetes, and obesity: an analysis of the Brazilian National Basic Health Units Census. *Cad Saude Publica*. 2026;42(Suppl 2):e00239325. doi:10.1590/0102-311XEN239325.
5. Melo HC, Barros RD. Prevent Brazil Program: trend in primary health care indicators after performance-based financing. *Cad Saude Publica*. 2026;42:e00210825. doi:10.1590/0102-311XEN210825.
6. Albuquerque PVC, Tomasi E. Assessing hypertension care quality in Brazil: gender, race, and socioeconomic intersection in public and private services, 2013 and 2019 national health surveys. *BMC Health Serv Res*. 2024;24:939. doi:10.1186/s12913-024-11358-5.
7. Ministério da Saúde (BR). **Manual do SIAPS — Cofinanciamento da APS: Avaliação**. Disponível em: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/cofinanciamento/
8. Brasil. Conselho Nacional de Saúde. Resolução nº 674, de 6 de maio de 2022. Dispõe sobre a tipificação da pesquisa e a tramitação dos protocolos de pesquisa no Sistema CEP/CONEP. Disponível em: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf
