# Documento histórico — introdução e métodos preliminares

> A versão integral mais recente está em [artigo-completo-v0.1-rascunho.md](artigo-completo-v0.1-rascunho.md). Este arquivo é mantido como registro da primeira redação e não deve ser usado isoladamente para submissão.

> **Status editorial (9 de dezembro de 2026):** rascunho de trabalho atualizado após aquisição e validação estrutural da base pública agregada C5. As tabelas descritivas preliminares foram calculadas; as estimativas inferenciais automatizadas ainda exigem conferência de modelo, pressupostos e interpretação pelo único autor. O protocolo v0.4 é posterior à coleta e não constitui pré-registro.

## Título provisório

**Rendimento domiciliar per capita e evolução da classificação de equipes no cuidado à pessoa com hipertensão na Atenção Primária à Saúde brasileira: estudo ecológico longitudinal com dados públicos do SIAPS, 2025–2026.**

## Introdução

A hipertensão arterial exige acompanhamento longitudinal, avaliação clínica periódica e coordenação do cuidado na Atenção Primária à Saúde (APS). Além do acesso a consultas, a organização dos serviços depende de processos consistentes de monitoramento e registro, que permitam acompanhar a continuidade das ações dirigidas às pessoas com condições crônicas. No Brasil, indicadores de desempenho da APS passaram a integrar mecanismos de monitoramento e financiamento, tornando relevante compreender não apenas a evolução de seus resultados, mas também sua distribuição entre municípios e contextos socioeconômicos.

O indicador C5 do Sistema de Informação para a Atenção Primária à Saúde (SIAPS), denominado Cuidado da Pessoa com Hipertensão, classifica equipes de APS segundo práticas assistenciais registradas. A metodologia oficial contempla quatro boas práticas de 25 pontos cada: consulta com médico/enfermeiro, registro de aferição da pressão arterial, registro de peso e altura e visitas domiciliares por ACS/TACS. As classificações são Ótimo (>75 a 100), Bom (>50 a 75), Suficiente (>25 a 50) e Regular (≤25). Para eAP tipo 76, a visita domiciliar não é condicionante da pontuação [1]. Essa classificação, entretanto, representa desempenho da equipe com base em registros de práticas e não equivale à prevalência de hipertensão, à adesão terapêutica ou ao controle individual da pressão arterial. Essa distinção é central para a interpretação epidemiológica dos dados.

Estudos brasileiros recentes mostram que a qualidade e a completude do cuidado à hipertensão na APS variam segundo características territoriais e dos serviços. A análise do Censo Nacional das Unidades Básicas de Saúde de 2024, com 44.938 unidades, avaliou a completude de 14 ações relacionadas à hipertensão e identificou desigualdades segundo características municipais e organizacionais [2]. Outro estudo ecológico analisou tendências de sete indicadores municipais da APS entre 2018 e 2024, com dados do SISAB, incluindo o acompanhamento de pessoas com hipertensão [3]. Além disso, análises das Pesquisas Nacionais de Saúde de 2013 e 2019 descreveram desigualdades na qualidade do cuidado segundo gênero, raça/cor e condição socioeconômica [4]. Esses trabalhos oferecem contexto importante, mas utilizam fontes, períodos, unidades de análise e desfechos diferentes do indicador C5 do SIAPS.

Painéis públicos já apresentam rankings municipais e tendências descritivas do C5. Assim, uma nova descrição nacional, um mapa ou uma classificação dos municípios por desempenho acrescentaria pouco à informação disponível. Uma questão ainda pertinente é investigar se o contexto econômico municipal se associa à distribuição das classificações de equipes e se essa associação varia entre quadrimestres. O rendimento domiciliar per capita mediano pode caracterizar o nível de recursos econômicos de um município, embora não represente diretamente desigualdade de renda e não permita inferir condições individuais.

Diante disso, este estudo pretende analisar a associação entre o rendimento domiciliar per capita mediano municipal, medido no Censo Demográfico de 2022, e a proporção de equipes classificadas como Ótimo no C5 ao longo de quadrimestres públicos comparáveis de 2025 e 2026. A análise será ecológica, não causal, e se limitará a dados públicos agregados. O objetivo não é estimar controle pressórico individual, mas caracterizar como o desempenho registrado das equipes se distribui em municípios com diferentes contextos econômicos.

## Métodos

### Desenho e unidade de análise

Foi conduzido um estudo observacional ecológico longitudinal, com estrutura de painel municipal. A unidade de análise é município × quadrimestre × categoria de equipe disponibilizada pela fonte (eSF ou eAP). Foram incluídos 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2, todos homologados no catálogo público e com resposta das 27 UFs.

### Fontes de dados

O desfecho foi coletado do endpoint público de avaliação quadrimestral do SIAPS (https://apisiaps.saude.gov.br/api/public/componente/indicador-quadrimestre/filtro), utilizando exclusivamente o código 104, “Cuidado da Pessoa com Hipertensão”. As requisições foram particionadas por quadrimestre e unidade federativa, sem autenticação privilegiada, cookies, listas nominais ou dados individuais. Foram incluídos 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2, com resposta bem-sucedida das 27 UFs em cada período. Os extratos C5 agregados, manifestos e hashes SHA-256 estão versionados no repositório. O manual oficial do SIAPS documenta a consulta e avaliação por quadrimestre [5].

A exposição socioeconômica foi obtida da tabela 10295 do Sistema IBGE de Recuperação Automática (SIDRA), Censo Demográfico de 2022, variável 13534, correspondente ao rendimento nominal mensal domiciliar per capita mediano, selecionando as categorias totais de sexo, cor ou raça e grupo de idade. O rendimento médio per capita (variável 13431) foi reservado para análise de sensibilidade. A coleta automatizada da fonte pública já foi validada para 5.570 municípios, sem valores ausentes nas duas variáveis. Os valores são nominais, referidos a julho de 2022, e derivam do questionário da amostra do Censo; suas limitações de precisão serão consideradas.

A população residente municipal de 2022 foi obtida da tabela 4709 do SIDRA, variável 93. A coleta foi validada para 5.570 municípios e vinculada às variáveis de renda pelo código IBGE de sete dígitos. A população é utilizada para caracterizar o porte municipal e como covariável contextual de ajuste. Não será utilizada como denominador do C5 nem interpretada como estimativa populacional de 2025 ou 2026.

### População do estudo e elegibilidade

A população analítica compreende os municípios com dados C5 públicos e válidos em cada quadrimestre incluído. A extração reuniu 132.256 linhas normalizadas em 33.064 grupos município × quadrimestre × tipo de equipe, abrangendo uma união de 5.570 códigos municipais. Cada quadrimestre teve resposta bem-sucedida das 27 UFs. Municípios sem resultado público em determinado quadrimestre não serão classificados como zero.

Serão incluídas apenas observações cuja origem pública, natureza agregada, classificação, período, município e tipo de equipe possam ser verificados. Arquivos com dados individuais, nominais, identificadores de pessoas ou informações de acesso restrito serão excluídos e interromperão a coleta.

### Desfecho

O desfecho primário é a proporção de equipes classificadas como Ótimo no C5 entre todas as equipes classificadas no mesmo município, quadrimestre e categoria de equipe disponibilizada (eSF ou eAP). O denominador é a soma das contagens nas categorias Ótimo, Bom, Suficiente e Regular. A validação da base encontrou todas as quatro categorias em cada grupo e nenhuma chave duplicada.

O C5 agrega a pontuação das boas práticas registradas para pessoas com hipertensão vinculadas à equipe. A fonte pública deste estudo apresenta apenas os rótulos eSF e eAP, sem separar subtipos de eAP; assim, não é possível verificar se todos os registros eAP correspondem ao tipo 76 nem aplicar estratificação interna. Essa limitação impede atribuir indiscriminadamente a regra de visita domiciliar a todos os registros eAP. Os modelos serão separados entre eSF e eAP. Os resultados não serão interpretados como prevalência, controle pressórico individual, adesão medicamentosa ou desfechos cardiovasculares.

### Exposição principal e covariáveis

A exposição principal é o rendimento nominal mensal domiciliar per capita mediano municipal de 2022, padronizado em unidades de desvio-padrão. O rendimento médio per capita é utilizado em análise de sensibilidade. Macrorregião e logaritmo da população residente municipal de 2022 são covariáveis contextuais de ajuste.

### Análise estatística

Foram descritas a cobertura, a completude e a distribuição das classificações C5 por quadrimestre e categoria de equipe. Foram calculadas contagens e proporções das quatro categorias, com denominadores definidos pela soma das classificações observadas.

O modelo principal é uma GEE binomial para a proporção agregada de equipes Ótimo, ponderada pelo número total de equipes classificadas, com município como cluster, estrutura de correlação de trabalho exchangeable e erros-padrão robustos. Foram incluídos rendimento mediano padronizado, quadrimestre categórico, interação rendimento × quadrimestre, macrorregião e logaritmo padronizado da população de 2022. Os modelos são ajustados separadamente para eSF e eAP.

Como as observações se repetem nos municípios, será utilizada GEE binomial, com município como unidade de agrupamento, correlação de trabalho exchangeable e erros-padrão robustos. Não foram definidos modelos mistos ou beta-binomiais como análises adicionais nesta versão do plano.

Serão examinados ajuste, convergência, estabilidade dos coeficientes e dados ausentes por período. Ausências não serão imputadas como zero. As estimativas serão relatadas com intervalos de confiança de 95%, denominadores e limitações de precisão. Não será feita inferência causal nem inferência individual a partir de dados ecológicos. A análise inferencial foi iniciada após a coleta e inspeção descritiva; por isso, seus resultados serão caracterizados como exploratórios, e não como confirmatórios pré-registrados.

### Ética e governança

O protocolo está limitado a informações públicas e agregadas, sem recrutamento, contato, intervenção, prontuários, microdados individuais ou identificadores pessoais. O enquadramento pretendido é o artigo 26, incisos II e V, da Resolução CNS nº 674/2022, relativo a pesquisas com informações de acesso público e dados exclusivamente agregados sem possibilidade de identificação individual [6]. Esse enquadramento depende de todas as fontes e procedimentos permanecerem integralmente dentro dessas hipóteses; não constitui aprovação ética emitida por CEP/CONEP. Qualquer alteração para dados individuais, restritos ou identificáveis interromperá o fluxo até nova avaliação.

### Reprodutibilidade e uso de inteligência artificial

Os dados brutos públicos serão preservados sem alteração, com URL, data de acesso, filtros, metadados e hashes SHA-256. A preparação das covariáveis, validações, análises, tabelas e figuras será executada por scripts versionados. Nenhum dado, resultado, DOI ou referência será inventado.

O artigo terá um único autor humano, responsável pelas decisões científicas, validação das fontes, interpretação, integridade e aprovação final. Ferramentas de inteligência artificial poderão auxiliar programação, organização, revisão de linguagem e tradução; não serão autoras nem serão apresentadas como segundo avaliador independente.

## Resultados descritivos preliminares — versão anterior ao manuscrito integral

A validação estrutural da base processada identificou 132.256 linhas, sem chaves duplicadas, contagens negativas ou não inteiras, e sem grupos incompletos quanto às quatro classificações. A unidade de análise agregada produziu 33.064 grupos município × quadrimestre × tipo de equipe. Seis grupos não puderam ser vinculados às covariáveis municipais do Censo de 2022 por se referirem a Boa Esperança do Norte (MT), município criado após o Censo; essas observações permanecem nas descrições C5 e não recebem renda ou população imputadas.

**Tabela 1. Distribuição nacional das classificações C5 por período e tipo de equipe.**

| Período | Tipo | Equipes classificadas | Ótimo, n (%) | Bom, n (%) | Suficiente, n (%) | Regular, n (%) |
|---|---|---:|---:|---:|---:|---:|
| 2025Q1 | eSF | 54.417 | 15.700 (28,85) | 33.336 (61,26) | 4.525 (8,32) | 856 (1,57) |
| 2025Q1 | eAP | 5.837 | 1.944 (33,30) | 1.176 (20,15) | 119 (2,04) | 2.598 (44,51) |
| 2025Q2 | eSF | 54.680 | 18.275 (33,42) | 32.130 (58,76) | 3.815 (6,98) | 460 (0,84) |
| 2025Q2 | eAP | 5.807 | 2.225 (38,32) | 1.229 (21,16) | 100 (1,72) | 2.253 (38,80) |
| 2025Q3 | eSF | 54.961 | 24.156 (43,95) | 28.110 (51,15) | 2.393 (4,35) | 302 (0,55) |
| 2025Q3 | eAP | 5.859 | 2.634 (44,96) | 1.119 (19,10) | 76 (1,30) | 2.030 (34,65) |
| 2026Q1 | eSF | 54.968 | 26.074 (47,43) | 26.931 (48,99) | 1.801 (3,28) | 162 (0,29) |
| 2026Q1 | eAP | 5.778 | 3.018 (52,23) | 1.109 (19,19) | 60 (1,04) | 1.591 (27,53) |
| 2026Q2 | eSF | 54.968 | 29.101 (52,94) | 24.382 (44,36) | 1.380 (2,51) | 105 (0,19) |
| 2026Q2 | eAP | 5.730 | 3.542 (61,82) | 1.017 (17,75) | 55 (0,96) | 1.116 (19,48) |

Entre 2025Q1 e 2026Q2, a proporção de equipes classificadas como Ótimo aumentou de 28,85% para 52,94% nas eSF e de 33,30% para 61,82% nas eAP. Essa variação é descritiva. Não demonstra melhora do controle pressórico individual nem identifica sua causa; diferenças de registro, elegibilidade, composição das equipes, reprocessamento e alterações operacionais devem ser consideradas.

As estimativas ajustadas da associação entre rendimento municipal e C5 serão incluídas após execução e verificação dos modelos GEE. Nenhuma associação causal ou interpretação individual será apresentada.

## Referências

1. Ministério da Saúde (BR). Secretaria de Atenção Primária à Saúde. **Nota Metodológica C5 — Cuidado da Pessoa com Hipertensão**. Brasília: Ministério da Saúde; versão disponível em 2026. Disponível em: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view
2. Facchini LA, Tomasi E, Thumé E, Nedel FB, Venturin B, Flores-Quispe MDP, et al. Completeness of care provision and inequalities in care for people with hypertension, diabetes, and obesity: an analysis of the Brazilian National Basic Health Units Census. *Cad Saude Publica*. 2026;42(Suppl 2):e00239325. doi:10.1590/0102-311XEN239325.
3. Melo HC, Barros RD. Prevent Brazil Program: trend in primary health care indicators after performance-based financing. *Cad Saude Publica*. 2026;42:e00210825. doi:10.1590/0102-311XEN210825.
4. Albuquerque PVC, Tomasi E. Assessing hypertension care quality in Brazil: gender, race, and socioeconomic intersection in public and private services, 2013 and 2019 national health surveys. *BMC Health Serv Res*. 2024;24:939. doi:10.1186/s12913-024-11358-5.
5. Ministério da Saúde (BR). **Manual do SIAPS — Cofinanciamento da APS: Avaliação**. Disponível em: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/cofinanciamento/
6. Brasil. Conselho Nacional de Saúde. Resolução nº 674, de 6 de maio de 2022. Dispõe sobre a tipificação da pesquisa e a tramitação dos protocolos de pesquisa no Sistema CEP/CONEP. Disponível em: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf
