# Protocolo — versão 0.4 (rascunho após aquisição dos dados)

- Data: 2026-12-09.
- Status: rascunho de trabalho; não congelado e não registrado prospectivamente.
- Autoria: um único autor humano; IA é assistência técnica/editorial documentada, não autora nem segunda avaliadora independente.
- Desenho: estudo ecológico longitudinal com dados públicos agregados do SIAPS e covariáveis municipais do IBGE.

## 1. Título provisório

**Rendimento domiciliar per capita e evolução da classificação de equipes no cuidado à pessoa com hipertensão na Atenção Primária à Saúde brasileira: estudo ecológico longitudinal com dados públicos do SIAPS, 2025–2026.**

## 2. Pergunta e objetivos

Entre municípios brasileiros, o rendimento domiciliar per capita mediano está associado à proporção de equipes classificadas como Ótimo no indicador C5 do SIAPS, e essa associação varia entre os quadrimestres públicos de 2025–2026?

Objetivo primário: estimar essa associação e sua interação com quadrimestre. Objetivos secundários: descrever as quatro classificações por período, examinar diferenças regionais, estimar heterogeneidade eSF/eAP em modelos separados e usar rendimento médio como análise de sensibilidade.

## 3. Desenho, unidade e período

Estudo ecológico longitudinal. Unidade: município × quadrimestre × tipo de equipe. Períodos: 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2. Quadrimestre categórico. eSF e eAP analisadas separadamente.

## 4. Fonte e aquisição C5

Tela pública: https://siaps.saude.gov.br/publico/painel-avaliacao-quadrimestre

Endpoint público: POST https://apisiaps.saude.gov.br/api/public/componente/indicador-quadrimestre/filtro

Indicador: código 104, “Cuidado da Pessoa com Hipertensão”. Requisições por um quadrimestre e uma UF, sem autenticação ou identificadores. Cada período só é aceito após resposta bem-sucedida das 27 UFs.

A coleta registrada em 2026-12-09 compreende 135 extratos comprimidos (27 UFs × 5 períodos), em data/raw; manifesto e hashes em data/metadata/siaps_c5_manifest.json; base processada em data/processed/c5_municipio_quadrimestre.csv.

## 5. Exposição e covariáveis

Exposição principal: rendimento nominal mensal domiciliar per capita mediano municipal, Censo 2022, SIDRA tabela 10295, variável 13534, em reais nominais de julho de 2022. Rendimento médio per capita (13431) será sensibilidade.

Covariáveis: macrorregião e população residente municipal de 2022, SIDRA tabela 4709, variável 93. População em log. A renda provém do questionário da amostra do Censo e está sujeita a limitações de precisão. Renda mediana/média não é medida de desigualdade.

## 6. Definição do C5 e desfecho

A Nota Metodológica C5 define quatro boas práticas, cada uma com 25 pontos: (1) ao menos uma consulta presencial ou remota com médico ou enfermeiro nos seis meses anteriores; (2) ao menos um registro de aferição da pressão arterial nos seis meses anteriores; (3) registro de peso e altura nos 12 meses anteriores, conforme a regra operacional da nota; e (4) ao menos duas visitas domiciliares por ACS/TACS, separadas por pelo menos 30 dias, nos 12 meses anteriores. Para eAP tipo 76, a prática de visita domiciliar não é condicionante da pontuação.

A nota classifica o resultado do indicador em Ótimo (>75 a 100), Bom (>50 a 75), Suficiente (>25 a 50) e Regular (≤25). O indicador resulta da pontuação de boas práticas registradas para pessoas com hipertensão vinculadas à equipe, agregada no nível da equipe. A classificação não significa que todos os pacientes da equipe tenham pressão controlada.

O desfecho deste estudo é a proporção de equipes classificadas como Ótimo entre todas as equipes classificadas como Ótimo, Bom, Suficiente ou Regular no mesmo município, quadrimestre e categoria de equipe disponibilizada pela API. As quatro contagens foram verificadas como presentes e mutuamente exclusivas nos grupos existentes. Ausência de observação não será codificada como zero.

A API coletada disponibiliza apenas os rótulos agregados eSF e eAP, sem subcategoria de tipo eAP no arquivo normalizado. Portanto, a análise não consegue separar eAP tipo 76 de outros subtipos, caso existam no universo da fonte. Essa limitação será explicitada; não se presumirá que todo registro eAP seja tipo 76. eSF e eAP serão analisadas separadamente, e a interpretação da regra eAP tipo 76 será limitada pelo nível de detalhe da fonte.

C5 representa práticas assistenciais registradas pelas equipes, não prevalência, pressão controlada individual, adesão terapêutica ou eventos cardiovasculares.

## 7. Plano estatístico

1. Verificar proveniência e hashes, chaves, categorias, contagens, cobertura e consistência municipal.
2. Descrever contagens/proporções por período e tipo.
3. Modelo principal: GEE binomial com resposta agregada n_Ótimo/n_total ponderada pelo denominador; município como cluster, correlação exchangeable e erros-padrão robustos.
4. Preditores: renda mediana padronizada, quadrimestre categórico, interação renda × período, macrorregião e log da população 2022.
5. Modelos separados eSF/eAP; reportar OR por 1 DP de renda, IC95%, p e teste de Wald da interação.
6. Sensibilidade com rendimento médio.
7. Não imputar covariáveis censitárias ausentes, não realizar inferência causal ou individual.

## 8. Controle de qualidade

A extração contém 132.256 linhas normalizadas em 33.064 grupos município × período × tipo, cada um com quatro classificações. A inspeção estrutural encontrou nenhuma chave duplicada, nenhuma contagem negativa/não inteira e nenhum grupo incompleto. Todas as 27 UFs responderam em cada período.

Seis grupos não têm covariáveis municipais de 2022: Boa Esperança do Norte (MT), município criado após o Censo, nos períodos 2025Q3, 2026Q1 e 2026Q2 para eSF e eAP. Eles permanecem nas descrições C5 e são excluídos apenas dos modelos que exigem renda/população. Nenhum valor será emprestado de outro município.

## 9. Situação temporal

Os dados foram coletados antes desta versão 0.4. Houve inspeção da estrutura, cobertura e distribuição descritiva para avaliar viabilidade. Portanto, a versão 0.4 não é pré-registro prospectivo; análises inferenciais subsequentes devem ser relatadas como exploratórias.

## 10. Ética e governança

O estudo é limitado a informações públicas e agregadas, sem recrutamento, contato, intervenção, prontuários, microdados, identificadores pessoais ou de equipes. O enquadramento pretendido é o art. 26, incisos II e V, da Resolução CNS nº 674/2022, relativo a hipóteses específicas de informações públicas e dados exclusivamente agregados sem possibilidade de identificação. A aplicação depende de manutenção integral desses requisitos; não constitui aprovação ou parecer emitido por CEP/CONEP. Alteração de fontes/dados/procedimentos exige interromper e reavaliar.

## 11. Autoria e critérios finais

O único autor humano responde por decisões metodológicas, validação, interpretação, integridade e aprovação final. IA pode auxiliar código, organização, checagem e linguagem, sem ser autora ou segunda avaliadora. O artigo só será considerado pronto após conferir fontes/hashes, diagnósticos, referências, limitações e aprovação do autor. Nenhum número, referência ou resultado será inventado.
