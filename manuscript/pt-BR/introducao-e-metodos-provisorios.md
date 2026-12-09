# Manuscrito provisório — introdução e métodos planejados

> **Status editorial:** rascunho de trabalho. A base C5 ainda não foi obtida e validada; por isso, este documento não contém resultados, conclusões ou afirmações de execução analítica. A redação final dos métodos depende da exportação pública oficial e do congelamento do protocolo.

## Título provisório

**Rendimento domiciliar per capita e evolução da classificação de equipes no cuidado à pessoa com hipertensão na Atenção Primária à Saúde brasileira: estudo ecológico longitudinal com dados públicos do SIAPS, 2025–2026.**

## Introdução

A hipertensão arterial exige acompanhamento longitudinal, avaliação clínica periódica e coordenação do cuidado na Atenção Primária à Saúde (APS). Além do acesso a consultas, a organização dos serviços depende de processos consistentes de monitoramento e registro, que permitam acompanhar a continuidade das ações dirigidas às pessoas com condições crônicas. No Brasil, indicadores de desempenho da APS passaram a integrar mecanismos de monitoramento e financiamento, tornando relevante compreender não apenas a evolução de seus resultados, mas também sua distribuição entre municípios e contextos socioeconômicos.

O indicador C5 do Sistema de Informação para a Atenção Primária à Saúde (SIAPS), denominado Cuidado da Pessoa com Hipertensão, classifica equipes de APS segundo práticas assistenciais registradas. A metodologia oficial contempla quatro práticas com pesos iguais e apuração quadrimestral, com regra específica para equipes de Atenção Primária do tipo 76 quanto à prática de visita domiciliar [1]. Essa classificação, entretanto, representa desempenho da equipe com base em registros de práticas e não equivale à prevalência de hipertensão, à adesão terapêutica ou ao controle individual da pressão arterial. Essa distinção é central para a interpretação epidemiológica dos dados.

Estudos brasileiros recentes mostram que a qualidade e a completude do cuidado à hipertensão na APS variam segundo características territoriais e dos serviços. A análise do Censo Nacional das Unidades Básicas de Saúde de 2024, com 44.938 unidades, avaliou a completude de 14 ações relacionadas à hipertensão e identificou desigualdades segundo características municipais e organizacionais [2]. Outro estudo ecológico analisou tendências de sete indicadores municipais da APS entre 2018 e 2024, com dados do SISAB, incluindo o acompanhamento de pessoas com hipertensão [3]. Além disso, análises das Pesquisas Nacionais de Saúde de 2013 e 2019 descreveram desigualdades na qualidade do cuidado segundo gênero, raça/cor e condição socioeconômica [4]. Esses trabalhos oferecem contexto importante, mas utilizam fontes, períodos, unidades de análise e desfechos diferentes do indicador C5 do SIAPS.

Painéis públicos já apresentam rankings municipais e tendências descritivas do C5. Assim, uma nova descrição nacional, um mapa ou uma classificação dos municípios por desempenho acrescentaria pouco à informação disponível. Uma questão ainda pertinente é investigar se o contexto econômico municipal se associa à distribuição das classificações de equipes e se essa associação varia entre quadrimestres. O rendimento domiciliar per capita mediano pode caracterizar o nível de recursos econômicos de um município, embora não represente diretamente desigualdade de renda e não permita inferir condições individuais.

Diante disso, este estudo pretende analisar a associação entre o rendimento domiciliar per capita mediano municipal, medido no Censo Demográfico de 2022, e a proporção de equipes classificadas como Ótimo no C5 ao longo de quadrimestres públicos comparáveis de 2025 e 2026. A análise será ecológica, não causal, e se limitará a dados públicos agregados. O objetivo não é estimar controle pressórico individual, mas caracterizar como o desempenho registrado das equipes se distribui em municípios com diferentes contextos econômicos.

## Métodos

### Desenho e unidade de análise

Será conduzido um estudo observacional ecológico longitudinal, com estrutura de painel municipal. A unidade de análise prevista é município × quadrimestre × tipo de equipe, caso a exportação oficial permita estratificação por tipo. Os períodos candidatos são o primeiro, segundo e terceiro quadrimestres de 2025 e o primeiro e segundo quadrimestres de 2026. A inclusão de cada período dependerá da confirmação de sua disponibilidade, homologação e comparabilidade na fonte oficial.

### Fontes de dados

O desfecho será obtido do painel público do SIAPS, no módulo Cofinanciamento da APS — Avaliação, relatório “Qualidade – Conceito Obtido por Indicador”. O manual oficial descreve consultas por quadrimestre, unidade federativa e município, além da exportação de resultados agregados em CSV ou XLSX [5]. Será utilizado exclusivamente o indicador C5, sem acesso a áreas restritas, autenticação privilegiada, registros nominais ou dados individuais.

A exposição socioeconômica será obtida da tabela 10295 do Sistema IBGE de Recuperação Automática (SIDRA), Censo Demográfico de 2022, variável 13534, correspondente ao rendimento nominal mensal domiciliar per capita mediano, selecionando as categorias totais de sexo, cor ou raça e grupo de idade. O rendimento médio per capita (variável 13431) será considerado em análise complementar. A coleta automatizada da fonte pública já foi validada para 5.570 municípios, sem valores ausentes nas duas variáveis. Os valores são nominais, referidos a julho de 2022, e derivam do questionário da amostra do Censo; suas limitações de precisão serão consideradas.

A população residente municipal de 2022 será obtida da tabela 4709 do SIDRA, variável 93. A coleta foi validada para 5.570 municípios e vinculada às variáveis de renda pelo código IBGE de sete dígitos. A população será utilizada para caracterizar o porte municipal e como covariável contextual candidata. Não será utilizada como denominador do C5 nem interpretada como estimativa populacional de 2025 ou 2026.

### População do estudo e elegibilidade

A população analítica será composta pelos municípios com dados C5 públicos e válidos em cada quadrimestre incluído. O banco socioeconômico auxiliar abrange 5.570 municípios, mas isso não implica que todos terão observação C5 em todos os períodos. Municípios sem resultado público em determinado quadrimestre não serão classificados como zero e não serão considerados como equipes sem desempenho.

Serão incluídas apenas observações cuja origem pública, natureza agregada, classificação, período, município e tipo de equipe possam ser verificados. Arquivos com dados individuais, nominais, identificadores de pessoas ou informações de acesso restrito serão excluídos e interromperão a coleta.

### Desfecho

O desfecho primário candidato será a proporção de equipes classificadas como Ótimo no C5 entre todas as equipes classificadas no mesmo município, quadrimestre e tipo de equipe. O denominador será a soma das equipes nas categorias Ótimo, Bom, Suficiente e Regular. Esse cálculo somente será realizado após confirmar que as quatro categorias são mutuamente exclusivas e exaustivas na exportação oficial.

O C5 classifica as equipes de acordo com a metodologia ministerial vigente: quatro práticas de peso igual, com exceção operacional para a eAP tipo 76 quanto à prática de visita domiciliar [1]. Resultados de eSF e eAP serão estratificados sempre que possível. Não serão interpretados como prevalência, controle pressórico individual, adesão medicamentosa ou desfechos cardiovasculares.

### Exposição principal e covariáveis

A exposição principal será o rendimento nominal mensal domiciliar per capita mediano municipal de 2022, padronizado em unidades de desvio-padrão. O rendimento médio per capita será utilizado em análise de sensibilidade. Macrorregião e logaritmo da população residente municipal de 2022 serão covariáveis contextuais candidatas, com avaliação de colinearidade e parcimônia.

### Análise estatística planejada

Inicialmente, serão descritas a cobertura, a completude e a distribuição das classificações C5 por município, quadrimestre, região e tipo de equipe. Serão calculadas contagens e proporções das quatro categorias, desde que os denominadores sejam válidos.

O modelo principal candidato será uma regressão binomial agrupada para a contagem de equipes Ótimo em relação ao total de equipes classificadas, com rendimento mediano padronizado, quadrimestre como variável categórica e interação entre rendimento e quadrimestre. Macrorregião e logaritmo da população de 2022 serão considerados como covariáveis contextuais.

Como as observações se repetirão nos municípios, será considerada uma abordagem de Equações de Estimação Generalizadas (GEE) binomial, com município como unidade de agrupamento e erros-padrão robustos. Modelos mistos ou beta-binomiais poderão ser avaliados em análises de sensibilidade, se a estrutura dos dados, a sobredispersão e os diagnósticos justificarem. eSF e eAP serão analisadas separadamente quando a fonte permitir.

Serão examinados ajuste, sobredispersão, resíduos, observações influentes, estabilidade dos coeficientes e dados ausentes por período. Ausências não serão imputadas como zero. Serão relatadas estimativas com intervalos de confiança de 95%, denominadores e limitações de precisão. Não será feita inferência causal nem inferência individual a partir de dados ecológicos. A escolha final do modelo será documentada antes da análise de associação e após inspeção do esquema real da exportação.

### Ética e governança

O protocolo está limitado a informações públicas e agregadas, sem recrutamento, contato, intervenção, prontuários, microdados individuais ou identificadores pessoais. O enquadramento pretendido é o artigo 26, incisos II e V, da Resolução CNS nº 674/2022, relativo a pesquisas com informações de acesso público e dados exclusivamente agregados sem possibilidade de identificação individual [6]. Esse enquadramento depende de todas as fontes e procedimentos permanecerem integralmente dentro dessas hipóteses; não constitui aprovação ética emitida por CEP/CONEP. Qualquer alteração para dados individuais, restritos ou identificáveis interromperá o fluxo até nova avaliação.

### Reprodutibilidade e uso de inteligência artificial

Os dados brutos públicos serão preservados sem alteração, com URL, data de acesso, filtros, metadados e hashes SHA-256. A preparação das covariáveis, validações, análises, tabelas e figuras será executada por scripts versionados. Nenhum dado, resultado, DOI ou referência será inventado.

O artigo terá um único autor humano, responsável pelas decisões científicas, validação das fontes, interpretação, integridade e aprovação final. Ferramentas de inteligência artificial poderão auxiliar programação, organização, revisão de linguagem e tradução; não serão autoras nem serão apresentadas como segundo avaliador independente.

## Referências

1. Ministério da Saúde (BR). Secretaria de Atenção Primária à Saúde. **Nota Metodológica C5 — Cuidado da Pessoa com Hipertensão**. Brasília: Ministério da Saúde; versão disponível em 2026. Disponível em: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view
2. Facchini LA, Tomasi E, Thumé E, Nedel FB, Venturin B, Flores-Quispe MDP, et al. Completeness of care provision and inequalities in care for people with hypertension, diabetes, and obesity: an analysis of the Brazilian National Basic Health Units Census. *Cad Saude Publica*. 2026;42(Suppl 2):e00239325. doi:10.1590/0102-311XEN239325.
3. Melo HC, Barros RD. Prevent Brazil Program: trend in primary health care indicators after performance-based financing. *Cad Saude Publica*. 2026;42:e00210825. doi:10.1590/0102-311XEN210825.
4. Albuquerque PVC, Tomasi E. Assessing hypertension care quality in Brazil: gender, race, and socioeconomic intersection in public and private services, 2013 and 2019 national health surveys. *BMC Health Serv Res*. 2024;24:939. doi:10.1186/s12913-024-11358-5.
5. Ministério da Saúde (BR). **Manual do SIAPS — Cofinanciamento da APS: Avaliação**. Disponível em: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/cofinanciamento/
6. Brasil. Conselho Nacional de Saúde. Resolução nº 674, de 6 de maio de 2022. Dispõe sobre a tipificação da pesquisa e a tramitação dos protocolos de pesquisa no Sistema CEP/CONEP. Disponível em: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf
