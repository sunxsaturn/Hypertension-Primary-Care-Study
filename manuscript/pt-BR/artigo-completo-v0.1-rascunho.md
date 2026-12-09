# Renda municipal e classificação de equipes no cuidado à hipertensão na Atenção Primária: análise ecológica de dados agregados do SIAPS, 2025–2026

**Versão:** 0.1 — rascunho integral para revisão científica  
**Data:** 9 de dezembro de 2026  
**Autor:** [preencher nome e afiliação do único autor]

> **Situação editorial:** manuscrito de trabalho, não pronto para submissão. A análise foi automatizada e os modelos convergiram, mas há sensibilidade relevante à forma de mensurar renda e limitações de comparabilidade temporal do SIAPS. A interpretação e a aprovação final cabem ao único autor humano. O protocolo analítico é posterior à coleta e não constitui pré-registro prospectivo.

## Resumo

**Introdução:** O indicador C5 do Sistema de Informação para a Atenção Primária à Saúde (SIAPS) classifica equipes segundo práticas registradas no cuidado às pessoas com hipertensão. Ainda é necessário compreender se a distribuição dessas classificações está associada ao contexto econômico municipal.

**Objetivo:** Estimar a associação entre rendimento domiciliar per capita municipal e a proporção de equipes classificadas como Ótimo no C5, considerando a variação entre quadrimestres e analisando separadamente equipes de Saúde da Família (eSF) e equipes de Atenção Primária (eAP).

**Métodos:** Estudo ecológico longitudinal com dados públicos agregados por município, quadrimestre e categoria de equipe. Foram analisados cinco períodos: 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2. O desfecho foi a proporção de equipes classificadas como Ótimo entre as quatro categorias do C5. A exposição principal foi o rendimento domiciliar per capita mediano do Censo 2022; o rendimento médio foi utilizado em análise de sensibilidade. Modelos binomiais de Equações de Estimação Generalizadas (GEE), com município como cluster, correlação de trabalho exchangeable e erros-padrão robustos, foram ajustados separadamente para eSF e eAP.

**Resultados:** A base reuniu 132.256 registros de classificação em 33.064 grupos município-período-tipo de equipe. A proporção de equipes Ótimo variou de 28,85% para 52,94% nas eSF e de 33,30% para 61,82% nas eAP entre o primeiro período de 2025 e o segundo de 2026. No modelo com rendimento mediano, a associação ajustada nas eSF foi inversa a partir de 2025Q3 (OR por 1 desvio-padrão: 0,76; IC95% 0,65–0,88) e permaneceu em 2026Q2 (OR 0,70; IC95% 0,59–0,82). Nas eAP, as estimativas por período não apresentaram intervalos de confiança que excluíssem 1. A interação renda-quadrimestre foi significativa em ambos os modelos. Entretanto, a análise de sensibilidade com rendimento médio não reproduziu a associação inversa nas eSF.

**Conclusão:** As associações estimadas variaram segundo o tipo de equipe, o período e a medida de renda. A sensibilidade dos resultados à especificação da exposição impede uma conclusão robusta de associação independente entre renda municipal e classificação C5. As tendências descritivas não demonstram melhora do controle pressórico individual nem podem ser interpretadas como efeitos causais.

**Palavras-chave:** Hipertensão; Atenção Primária à Saúde; Indicadores de qualidade em assistência à saúde; Renda; Estudos ecológicos; Sistemas de informação em saúde.

---

## Introdução

A hipertensão arterial exige acompanhamento longitudinal, avaliação clínica periódica e coordenação do cuidado na Atenção Primária à Saúde (APS). Além do acesso às consultas, a organização dos serviços depende de processos consistentes de monitoramento e registro, que permitam acompanhar a continuidade das ações dirigidas às pessoas com condições crônicas. No Brasil, indicadores de desempenho da APS passaram a integrar mecanismos de monitoramento e financiamento, tornando relevante compreender não apenas a distribuição de seus resultados, mas também sua relação com os contextos socioeconômicos dos municípios.

O indicador C5 do Sistema de Informação para a Atenção Primária à Saúde (SIAPS), denominado Cuidado da Pessoa com Hipertensão, classifica equipes de APS segundo práticas assistenciais registradas. A metodologia oficial contempla quatro boas práticas com pesos iguais: consulta com médico ou enfermeiro, registro de aferição da pressão arterial, registro de peso e altura e visitas domiciliares por agentes comunitários de saúde ou técnicos em agentes comunitários de saúde. Cada prática corresponde a 25 pontos, com regra específica para equipes de Atenção Primária tipo 76 quanto à visita domiciliar. A classificação resultante é atribuída à equipe com base nos registros referentes às pessoas com hipertensão vinculadas a ela; não equivale, portanto, à proporção de pacientes com pressão arterial controlada nem a um desfecho clínico individual [1].

Estudos brasileiros recentes já investigaram desigualdades e tendências na qualidade do cuidado à hipertensão na APS. A análise do Censo Nacional das Unidades Básicas de Saúde de 2024 examinou a completude de ações de cuidado relacionadas à hipertensão, diabetes e obesidade em 44.938 unidades, identificando diferenças segundo características dos serviços e dos municípios [2]. Outro estudo ecológico analisou tendências de indicadores municipais de desempenho da APS entre 2018 e 2024, com dados do SISAB, incluindo indicadores relativos ao acompanhamento de pessoas com hipertensão [3]. Esses trabalhos demonstram que desigualdades e tendências no cuidado à hipertensão já são temas da literatura brasileira, embora utilizem fontes, períodos, unidades e desfechos distintos.

O C5 foi incorporado ao SIAPS em 2025, e versões posteriores do sistema documentaram correções na apresentação de dados e equipes avaliadas. Consequentemente, séries históricas extraídas retrospectivamente devem ser interpretadas com cautela, sobretudo quando não existem cópias arquivadas das versões históricas do banco para comparação [4–6]. Além disso, painéis públicos já oferecem rankings municipais e tendências descritivas do C5. Uma nova descrição nacional, por si só, acrescentaria pouca informação.

Uma questão complementar é investigar se o contexto econômico municipal está associado à distribuição das classificações das equipes e se essa associação varia entre os quadrimestres. O rendimento domiciliar per capita mediano pode caracterizar o nível de recursos econômicos de um município, mas não constitui medida direta de desigualdade e não permite inferir condições individuais. Diante disso, este estudo estimou a associação entre rendimento municipal e proporção de equipes classificadas como Ótimo no C5, com modelos separados para eSF e eAP. A análise é ecológica e exploratória; não busca estimar controle pressórico individual nem atribuir causalidade.

## Métodos

### Desenho e unidade de análise

Foi conduzido estudo observacional ecológico longitudinal com dados municipais agregados. A unidade analítica foi município × quadrimestre × categoria de equipe disponibilizada pela fonte (eSF ou eAP). Foram incluídos cinco períodos disponíveis no SIAPS: 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2. As observações representam distribuições municipais de classificações de equipes em cada período; não permitem rastrear individualmente a mesma equipe ou as mesmas pessoas ao longo do tempo.

### Fontes de dados e aquisição

O desfecho foi obtido do endpoint público de avaliação quadrimestral do SIAPS, utilizando o código 104, “Cuidado da Pessoa com Hipertensão”. As consultas foram particionadas por quadrimestre e unidade federativa, sem autenticação privilegiada, cookies, listas nominais ou identificadores de pessoas ou equipes. A coleta de 9 de dezembro de 2026 incluiu 135 extratos públicos comprimidos, correspondentes às 27 unidades federativas nos cinco períodos. Todas as 27 unidades federativas responderam em cada período.

Os dados brutos foram preservados em arquivos comprimidos, acompanhados por manifesto e hashes SHA-256. A base processada contém 132.256 linhas e 33.064 grupos município × quadrimestre × tipo de equipe. A inspeção estrutural identificou quatro categorias em todos os grupos, sem chaves duplicadas, contagens negativas ou contagens não inteiras.

A exposição socioeconômica foi obtida da tabela 10295 do Sistema IBGE de Recuperação Automática (SIDRA), Censo Demográfico de 2022, variável 13534, correspondente ao rendimento nominal mensal domiciliar per capita mediano. Foi utilizada a categoria total para sexo, cor ou raça e grupo de idade, em valores nominais de julho de 2022. O rendimento médio per capita, variável 13431, foi usado em análise de sensibilidade. As covariáveis de renda foram obtidas para 5.570 municípios.

A população residente municipal de 2022 foi obtida da tabela 4709 do SIDRA, variável 93. A população foi utilizada para caracterizar o porte municipal e como covariável contextual, não como denominador do C5 nem como estimativa populacional de 2025 ou 2026. A vinculação entre fontes foi realizada pelo código IBGE municipal de sete dígitos.

Seis grupos município-período-tipo não dispunham de covariáveis censitárias de 2022, por corresponderem a Boa Esperança do Norte (MT), município criado após o Censo. Esses grupos foram mantidos nas descrições do C5 e excluídos apenas dos modelos que exigiam renda e população. Não foram imputados valores nem utilizadas covariáveis de municípios vizinhos ou de origem.

### Definição do indicador e desfecho

A Nota Metodológica C5 define quatro práticas assistenciais: (1) ao menos uma consulta presencial ou remota com médico ou enfermeiro nos seis meses anteriores; (2) ao menos um registro de aferição da pressão arterial nos seis meses anteriores; (3) registro de peso e altura nos 12 meses anteriores, conforme a regra operacional da nota; e (4) ao menos duas visitas domiciliares por ACS/TACS, separadas por pelo menos 30 dias, nos 12 meses anteriores. Cada prática corresponde a 25 pontos. Para eAP tipo 76, a visita domiciliar não é condicionante da pontuação. As categorias são Ótimo (>75 a 100), Bom (>50 a 75), Suficiente (>25 a 50) e Regular (≤25) [1].

O desfecho primário foi a proporção de equipes classificadas como Ótimo entre todas as equipes com classificação informada no mesmo município, quadrimestre e categoria de equipe. O denominador correspondeu à soma das contagens de equipes nas quatro categorias (Ótimo, Bom, Suficiente e Regular). A ausência de registro municipal não foi interpretada como zero equipes ou zero desempenho.

A base pública utilizada apresenta apenas os rótulos amplos eSF e eAP, sem detalhamento de subtipos de eAP. Assim, não foi possível separar eAP tipo 76 de outros possíveis subtipos nem verificar a composição interna do grupo eAP. Os modelos foram ajustados separadamente para eSF e eAP, sem presumir que todos os registros eAP fossem do tipo 76.

### Exposição principal e covariáveis

A exposição principal foi o rendimento nominal mensal domiciliar per capita mediano municipal do Censo 2022, padronizado em unidades de desvio-padrão (DP). Na amostra municipal disponível, a média foi de R$ 899,45 e o desvio-padrão de R$ 349,04, em valores nominais de julho de 2022. O rendimento médio per capita foi utilizado como especificação alternativa. A macrorregião e o logaritmo da população residente municipal de 2022 foram incluídos como covariáveis de ajuste. O rendimento mediano e o rendimento médio caracterizam nível de renda, não desigualdade de renda.

### Análise estatística

Foram calculadas contagens e proporções das quatro classificações por quadrimestre e tipo de equipe. Em seguida, foram ajustados modelos binomiais de Equações de Estimação Generalizadas (GEE), com a proporção agregada de equipes Ótimo como resposta e o número total de equipes classificadas como peso da observação. O município foi especificado como unidade de agrupamento, com estrutura de correlação de trabalho exchangeable e erros-padrão robustos tipo sandwich [7].

Os preditores incluíram rendimento municipal padronizado, quadrimestre como variável categórica, interação entre rendimento e quadrimestre, macrorregião e logaritmo padronizado da população municipal de 2022. Foram estimados modelos separados para eSF e eAP. As estimativas foram expressas como odds ratio (OR) de classificação Ótimo por aumento de 1 DP no rendimento, para cada quadrimestre, com intervalos de confiança de 95% (IC95%). A interação renda × quadrimestre foi avaliada por teste de Wald conjunto.

A análise de sensibilidade repetiu a especificação utilizando rendimento médio per capita. Os valores de p para efeitos específicos de cada quadrimestre são exploratórios e não foram ajustados para multiplicidade. A coleta e a inspeção descritiva precederam a formulação final do plano analítico; portanto, as análises inferenciais não são confirmatórias nem pré-registradas prospectivamente. Os modelos principais e de sensibilidade convergiram. As análises foram executadas em Python 3.12.16, pandas 2.3.3, NumPy 2.5.5, SciPy 1.18.1, statsmodels 0.14.6 e Matplotlib 3.11.2.

### Comparabilidade temporal

A série deve ser interpretada como uma comparação de períodos a partir de uma única extração retrospectiva realizada em 9 de dezembro de 2026. O SIAPS incorporou o C5 em sua versão 1.3, liberada em 25 de novembro de 2025. As notas de versão posteriores documentam correções relacionadas à exibição de dados do C5 e à apresentação de equipes avaliadas no acesso público, incluindo ajustes em março e setembro de 2026 [4–6]. Essas notas não demonstram, por si só, que os critérios clínicos ou os pontos do C5 tenham sido alterados; contudo, indicam que apresentação, disponibilidade e cobertura dos dados históricos podem ter sido afetadas por atualizações do sistema.

Como não foram preservadas extrações históricas independentes de cada quadrimestre no momento original de sua publicação, não foi possível quantificar eventuais reprocessamentos, retroalimentações ou mudanças de cobertura. Portanto, as diferenças entre períodos não foram interpretadas como evolução causal ou melhora temporal do cuidado.

### Ética e governança

O estudo utiliza exclusivamente informações públicas agregadas, sem recrutamento, contato, intervenção, prontuários, microdados individuais ou identificadores pessoais ou de equipes. O enquadramento pretendido considera as hipóteses específicas do artigo 26, incisos II e V, da Resolução CNS nº 674/2022, relativas a informações de acesso público e dados exclusivamente agregados sem possibilidade de identificação individual [8]. A aplicação dessas hipóteses depende de todas as fontes e procedimentos permanecerem dentro desse escopo; este manuscrito não declara aprovação formal nem parecer emitido por CEP/CONEP. Qualquer alteração para uso de dados individuais, restritos ou identificáveis exigirá reavaliação antes da utilização.

### Autoria e uso de inteligência artificial

O estudo possui um único autor humano, responsável pela concepção, decisões metodológicas, validação das fontes, interpretação, integridade e aprovação final. Ferramentas de inteligência artificial generativa foram utilizadas como apoio à programação, organização, edição e revisão linguística. Essas ferramentas não são autoras nem foram consideradas avaliadoras científicas independentes. O autor deve verificar e aprovar integralmente todas as análises e afirmações antes de qualquer submissão.

## Resultados

### Cobertura e composição da base

A base processada reuniu 132.256 linhas, equivalentes a 33.064 grupos município × quadrimestre × tipo de equipe. A união territorial alcançou 5.570 municípios. As 27 unidades federativas responderam em todos os períodos. Não foram identificadas chaves duplicadas, contagens negativas ou não inteiras, nem grupos incompletos quanto às quatro categorias de classificação. Seis grupos não possuíam covariáveis municipais de 2022 e permaneceram apenas nas análises descritivas.

As observações eSF estavam presentes em aproximadamente 5.540 municípios por quadrimestre. As observações eAP estavam presentes em aproximadamente 1.065 a 1.073 municípios por quadrimestre, cobertura substancialmente menor que a de eSF.

### Distribuição das classificações C5

**Tabela 1. Distribuição das classificações C5 por quadrimestre e tipo de equipe.**

| Período | Tipo | Equipes classificadas | Ótimo, n (%) | Bom, n (%) | Suficiente, n (%) | Regular, n (%) |
|---|---|---:|---:|---:|---:|---:|
| 2025Q1 | eSF | 54.417 | 15.700 (28,85) | 33.336 (61,26) | 4.525 (8,32) | 856 (1,57) |
| 2025Q1 | eAP | 5.837 | 1.944 (33,30) | 1.176 (20,15) | 119 (2,04) | 2.598 (44,51) |
| 2025Q2 | eSF | 54.680 | 18.275 (33,42) | 32.130 (58,76) | 3.815 (6,98) | 460 (0,84) |
| 2025Q2 | eAP | 5.807 | 2.225 (38,32) | 1.229 (21,16) | 100 (1,72) | 2.253 (38,80) |
| 2025Q3 | eSF | 54.961 | 24.156 (43,95) | 28.110 (51,15) | 2.393 (4,35) | 302 (0,55) |
| 2025Q3 | eAP | 5.859 | 2.634 (44,96) | 1.119 (19,10) | 76 (1,30) | 2.030 (34,65) |
| 2026Q1 | eSF | 54.968 | 26.074 (47,43) | 26.931 (48,99) | 1.801 (3,28) | 162 (0,29) |
| 2026Q1 | eAP | 5.778 | 3.018 (52,23) | 1.109 (19,19) | 60 (1,04) | 1.591 (27,54) |
| 2026Q2 | eSF | 54.968 | 29.101 (52,94) | 24.382 (44,36) | 1.380 (2,51) | 105 (0,19) |
| 2026Q2 | eAP | 5.730 | 3.542 (61,82) | 1.017 (17,75) | 55 (0,96) | 1.116 (19,48) |

A proporção de equipes Ótimo aumentou descritivamente de 28,85% para 52,94% nas eSF e de 33,30% para 61,82% nas eAP entre 2025Q1 e 2026Q2. Em ambos os tipos, a participação da categoria Regular diminuiu. Essas diferenças representam a distribuição das classificações na extração retrospectiva e não demonstram, isoladamente, melhora do controle pressórico individual ou melhora causal da qualidade do cuidado.

### Associação entre rendimento mediano e classificação Ótimo

Os modelos principais incluíram 5.544 municípios e 27.713 observações município-período para eSF, correspondentes a 273.988 equipes classificadas. Para eAP, foram incluídos 1.114 municípios, 5.345 observações município-período e 29.005 equipes classificadas.

**Tabela 2. Associação ajustada entre rendimento mediano municipal e classificação Ótimo, por tipo de equipe e quadrimestre.**

| Tipo | Período | OR por 1 DP | IC95% | p |
|---|---|---:|---:|---:|
| eSF | 2025Q1 | 0,899 | 0,750–1,079 | 0,252 |
| eSF | 2025Q2 | 0,871 | 0,743–1,022 | 0,091 |
| eSF | 2025Q3 | 0,756 | 0,648–0,883 | 0,0004 |
| eSF | 2026Q1 | 0,698 | 0,592–0,822 | <0,0001 |
| eSF | 2026Q2 | 0,699 | 0,594–0,822 | <0,0001 |
| eAP | 2025Q1 | 1,046 | 0,736–1,488 | 0,802 |
| eAP | 2025Q2 | 1,311 | 0,992–1,733 | 0,057 |
| eAP | 2025Q3 | 1,208 | 0,923–1,580 | 0,169 |
| eAP | 2026Q1 | 1,299 | 0,968–1,742 | 0,081 |
| eAP | 2026Q2 | 1,279 | 0,955–1,713 | 0,099 |

No modelo eSF, as estimativas por 1 DP de maior rendimento mediano foram próximas da ausência de associação nos dois primeiros períodos e inversas a partir de 2025Q3. A interação entre rendimento e quadrimestre foi estatisticamente significativa (χ² de Wald = 71,50; 4 graus de liberdade; p<0,001). No modelo eAP, os intervalos de confiança das estimativas específicas de cada período incluíram 1, embora a interação renda-quadrimestre também tenha sido significativa (χ² de Wald = 20,80; 4 graus de liberdade; p<0,001). A significância do teste global de interação não implica que cada estimativa por período seja individualmente diferente de 1.

### Análise de sensibilidade com rendimento médio

**Tabela 3. Análise de sensibilidade utilizando rendimento domiciliar per capita médio.**

| Tipo | Período | OR por 1 DP | IC95% | p |
|---|---|---:|---:|---:|
| eSF | 2025Q1 | 1,097 | 0,967–1,244 | 0,150 |
| eSF | 2025Q2 | 1,094 | 0,954–1,256 | 0,199 |
| eSF | 2025Q3 | 0,979 | 0,840–1,141 | 0,786 |
| eSF | 2026Q1 | 0,903 | 0,766–1,065 | 0,224 |
| eSF | 2026Q2 | 0,903 | 0,776–1,051 | 0,189 |
| eAP | 2025Q1 | 1,069 | 0,831–1,377 | 0,603 |
| eAP | 2025Q2 | 1,256 | 1,024–1,540 | 0,028 |
| eAP | 2025Q3 | 1,173 | 0,965–1,425 | 0,109 |
| eAP | 2026Q1 | 1,252 | 1,022–1,534 | 0,030 |
| eAP | 2026Q2 | 1,220 | 1,003–1,484 | 0,047 |

A interação entre rendimento médio e quadrimestre foi significativa para eSF (χ² de Wald = 35,45; 4 graus de liberdade; p<0,001) e eAP (χ² de Wald = 16,82; 4 graus de liberdade; p=0,002). Entretanto, a associação inversa observada nas eSF no modelo principal não foi reproduzida com o rendimento médio. Nas eAP, algumas estimativas específicas do modelo de sensibilidade apresentaram associação positiva, mas com magnitudes modestas e intervalos próximos de 1. Os valores de p específicos por quadrimestre não foram ajustados para multiplicidade e devem ser considerados exploratórios.

## Discussão

### Principais achados

A análise identificou três achados centrais. Primeiro, a participação de equipes classificadas como Ótimo aumentou descritivamente entre os períodos disponíveis, tanto para eSF quanto para eAP. Segundo, a associação ajustada entre rendimento mediano e classificação Ótimo variou ao longo dos períodos e diferiu entre categorias de equipe: nas eSF, as estimativas tornaram-se inversas a partir de 2025Q3; nas eAP, os intervalos de confiança das estimativas específicas incluíram a ausência de associação. Terceiro, a análise de sensibilidade com rendimento médio não reproduziu o padrão inverso das eSF, indicando dependência relevante da especificação da exposição.

Esses resultados não sustentam uma conclusão simples de que municípios mais ricos apresentem melhor ou pior desempenho. A interação renda-quadrimestre sugere heterogeneidade temporal na associação modelada, mas a interpretação dessa heterogeneidade é limitada pela sensibilidade à medida de renda, pelo desenho ecológico e pela história recente de implementação e atualização do SIAPS.

### Interpretação do indicador C5

O C5 é um indicador de práticas assistenciais documentadas para equipes com pessoas com hipertensão vinculadas. Ele reúne consulta, aferição de pressão arterial, avaliação antropométrica e visitas domiciliares, com regras específicas para eAP tipo 76 [1]. Uma equipe classificada como Ótimo não implica que todas as pessoas vinculadas tenham pressão arterial controlada. Do mesmo modo, a mudança na proporção de equipes Ótimo pode refletir alteração na documentação, no cadastro de pessoas vinculadas, na elegibilidade, na composição das equipes ou no processamento da informação.

A distribuição muito diferente das categorias eSF e eAP e a menor cobertura municipal observada para eAP reforçam que os dois grupos não devem ser combinados. Como a base não separa subtipos de eAP, também não foi possível avaliar separadamente a exceção metodológica da eAP tipo 76.

### Sensibilidade da associação à medida de renda

A principal cautela inferencial é a diferença entre os modelos com rendimento mediano e médio. Embora as duas medidas caracterizem a renda municipal e tenham correlação elevada na base censitária, a direção e a significância de parte das associações ajustadas diferiram. Isso pode decorrer da distribuição assimétrica da renda, da influência de valores extremos, de diferenças entre medidas de tendência central ou de especificação inadequada da relação funcional. A análise atual não permite identificar qual mecanismo explica a divergência.

Assim, não é apropriado selecionar apenas a estimativa mais favorável à hipótese. A associação inversa nas eSF deve ser considerada um achado exploratório e sensível à definição da exposição. Análises adicionais com transformação logarítmica, avaliação de não linearidade, inspeção de observações influentes e especificações alternativas deverão ser realizadas antes de qualquer conclusão mais firme.

### Comparabilidade dos dados ao longo do tempo

A interpretação temporal é especialmente limitada pelo histórico do SIAPS. O C5 foi incorporado ao sistema em novembro de 2025, e notas de versões posteriores documentaram correções na apresentação de dados do próprio indicador e de equipes avaliadas no acesso público [4–6]. Embora essas notas não provem que os critérios ou os resultados do C5 tenham sido alterados, elas demonstram que a interface e a cobertura exibida passaram por ajustes.

A presente análise utilizou uma única extração retrospectiva de dezembro de 2026 para todos os quadrimestres. Portanto, não foi possível comparar, para um mesmo quadrimestre, a versão dos dados disponível na data original com a versão posteriormente recuperada. A elevação da proporção de equipes Ótimo não deve ser descrita como ganho real de qualidade ou como efeito de política pública. Pode representar, em parte, mudanças de disponibilidade, processamento, cobertura ou registro.

### Relação com a literatura

A análise de Facchini e colaboradores, baseada no Censo Nacional das UBS de 2024, examinou a completude de ações de cuidado da hipertensão, diabetes e obesidade e suas desigualdades entre unidades e contextos [2]. O estudo de Melo e Barros analisou tendências de indicadores municipais de APS entre 2018 e 2024, incluindo acompanhamento de hipertensão, com dados do SISAB [3]. Ambos demonstram que desigualdades na organização e na qualidade do cuidado à hipertensão já foram abordadas no Brasil.

A contribuição específica deste estudo é mais restrita: examinar a distribuição municipal das classificações de equipes do C5 do SIAPS em cinco quadrimestres de 2025–2026 e sua associação ecológica com medidas de renda do Censo 2022. A contribuição não reside em demonstrar pela primeira vez desigualdades na APS, em descrever a hipertensão no Brasil ou em criar um ranking municipal. Dada a curta série e as atualizações da fonte, a originalidade potencial deve ser entendida como incremental e metodologicamente condicionada.

### Pontos fortes e limitações

Entre os pontos fortes estão o uso de fonte oficial pública, a cobertura das 27 unidades federativas, a preservação dos extratos brutos com hashes, a validação automatizada das chaves e categorias, o uso de covariáveis municipais do IBGE e a disponibilização do código para reprodução. Os modelos foram ajustados separadamente para eSF e eAP, respeitando diferenças de cobertura.

As limitações são substanciais. O desenho ecológico não permite inferir associações individuais ou causalidade. A renda do Censo 2022 é uma estimativa municipal derivada do questionário da amostra e pode apresentar imprecisão; além disso, não representa necessariamente a situação econômica durante os períodos do SIAPS. A população de 2022 também não corresponde à população contemporânea dos períodos analisados. A série abrange apenas cinco quadrimestres e foi construída a partir de uma única extração retrospectiva, sem snapshots históricos que permitam quantificar reprocessamentos. A categoria eAP agrega subtipos e cobre número bem menor de municípios que eSF. Por fim, as estimativas são sensíveis à escolha entre rendimento mediano e médio, e os testes específicos por período não foram corrigidos para múltiplas comparações.

### Implicações para pesquisa e gestão

Os resultados sugerem que a interpretação dos indicadores de qualidade da APS deve considerar simultaneamente as características territoriais, as diferenças entre categorias de equipe e a estabilidade dos sistemas de informação. A classificação C5 pode apoiar o monitoramento de processos de cuidado, mas não deve ser utilizada isoladamente como substituto de desfechos clínicos. Estudos futuros poderão combinar snapshots históricos versionados, medidas de renda com maior alinhamento temporal, informações sobre elegibilidade e composição das equipes e indicadores clínicos agregados devidamente validados, sem inferência individual indevida.

## Conclusão

A associação entre rendimento domiciliar per capita municipal e proporção de equipes classificadas como Ótimo no C5 variou entre quadrimestres e categorias de equipe. A associação inversa observada nas eSF com rendimento mediano não foi reproduzida pela medida de rendimento médio, enquanto as estimativas específicas nas eAP foram imprecisas. As diferenças descritivas entre períodos não demonstram melhora do controle pressórico nem efeito causal. Em razão da sensibilidade à exposição e das limitações de comparabilidade retrospectiva do SIAPS, os achados devem ser interpretados como exploratórios e não sustentam uma conclusão robusta de associação socioeconômica independente.

## Declarações

**Aprovação ética:** estudo planejado com informações públicas e agregadas, sem dados individuais identificáveis. O possível enquadramento no artigo 26 da Resolução CNS nº 674/2022 depende da manutenção integral desse escopo e não equivale a parecer formal de CEP/CONEP.

**Consentimento:** não aplicável ao uso exclusivo de dados públicos agregados, condicionado à confirmação de que nenhum dado individual identificável foi utilizado.

**Disponibilidade dos dados e código:** bases agregadas, manifestos, hashes, scripts, resultados e documentos metodológicos estão disponíveis em https://github.com/sunxsaturn/Hypertension-Primary-Care-Study.

**Contribuição do autor:** autor único responsável pela concepção, metodologia, programação, validação, análise, interpretação, redação e aprovação final. A descrição deverá ser ajustada à contribuição efetivamente realizada pelo autor.

**Uso de inteligência artificial:** ferramentas de IA generativa auxiliaram programação, organização e edição linguística. O único autor humano é responsável por verificar fontes, código, resultados e conclusões, e por cumprir as políticas da revista escolhida.

**Financiamento:** [declarar existência ou ausência de financiamento].

**Conflitos de interesse:** [declarar].

**Agradecimentos:** [opcional].

## Referências

1. Ministério da Saúde (BR). Secretaria de Atenção Primária à Saúde. **Nota Metodológica C5 — Cuidado da Pessoa com Hipertensão**. Publicada em 23 set 2025; atualizada em 2 out 2026. Brasília: Ministério da Saúde. Disponível em: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view

2. Facchini LA, Tomasi E, Thumé E, Nedel FB, Venturin B, Flores-Quispe MDP, et al. Completeness of care provision and inequalities in care for people with hypertension, diabetes, and obesity: an analysis of the Brazilian National Basic Health Units Census. *Cad Saude Publica*. 2026;42(Suppl 2):e00239325. doi:10.1590/0102-311XEN239325.

3. Melo HC, Barros RD. Prevent Brazil Program: trend in primary health care indicators after performance-based financing. *Cad Saude Publica*. 2026;42:e00210825. doi:10.1590/0102-311XEN210825.

4. Ministério da Saúde (BR). Secretaria de Informação e Saúde Digital. **SIAPS — Versão 1.3**. 25 nov 2025. Disponível em: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-1-3/

5. Ministério da Saúde (BR). Secretaria de Informação e Saúde Digital. **SIAPS — Versão 1.7**. 19 mar 2026. Disponível em: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-1-7/

6. Ministério da Saúde (BR). Secretaria de Informação e Saúde Digital. **SIAPS — Versão 2.0** (inclui correção 2.0.2, 2 set 2026). Disponível em: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-2-0/

7. Liang KY, Zeger SL. Longitudinal data analysis using generalized linear models. *Biometrika*. 1986;73(1):13–22. doi:10.1093/biomet/73.1.13.

8. Brasil. Conselho Nacional de Saúde. Resolução nº 674, de 6 de maio de 2022. Dispõe sobre a tipificação da pesquisa e a tramitação dos protocolos de pesquisa no Sistema CEP/CONEP. Disponível em: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf.

9. Instituto Brasileiro de Geografia e Estatística. **SIDRA: Tabela 10295 — rendimento domiciliar per capita; Tabela 4709 — população residente**. Censo Demográfico 2022. Disponível em: https://sidra.ibge.gov.br/tabela/10295 e https://sidra.ibge.gov.br/tabela/4709.

