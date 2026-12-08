# Protocolo de pesquisa — versão 0.1 (rascunho)

- Data: 2026-12-08.
- Situação: rascunho de viabilidade; não congelado nem registrado prospectivamente.
- Desenho: estudo ecológico longitudinal com dados públicos agregados.
- Autoria: um único autor humano; nome bibliográfico a confirmar pelo autor antes da submissão.

## 1. Título provisório
**Desigualdades territoriais no desempenho do cuidado à pessoa com hipertensão na Atenção Primária à Saúde no Brasil: estudo ecológico longitudinal com dados públicos do SIAPS, 2025–2026.**

O período final será definido antes da extração analítica, conforme os quadrimestres efetivamente publicados e disponíveis na data de congelamento do protocolo. Nenhum período futuro ou não concluído será presumido.

## 2. Justificativa
A hipertensão arterial exige acompanhamento longitudinal. O Ministério da Saúde disponibiliza no Sistema de Informação para a Atenção Primária à Saúde (SIAPS) o indicador C5, destinado a acompanhar práticas de cuidado às pessoas com hipertensão na APS. A nota metodológica vigente descreve quatro boas práticas, pontuação por prática e classificação final de equipes. O painel público do componente Qualidade apresenta contagens agregadas de equipes por classificação.

A pergunta é relevante para a organização dos serviços, mas o indicador deve ser interpretado corretamente: a análise pública proposta mede a distribuição de classificações das equipes, não controle pressórico individual nem desfechos clínicos dos pacientes.

## 3. Pergunta
Como se distribui o desempenho das equipes de Atenção Primária no indicador C5 entre municípios brasileiros e ao longo dos quadrimestres disponíveis desde 2025, e como essa distribuição varia segundo região, porte populacional e tipo de equipe?

## 4. Objetivos
### Primário
Estimar e comparar, por município, quadrimestre e tipo de equipe, a proporção de equipes válidas classificadas como **Ótimo** no indicador C5.

### Secundários
1. Descrever a distribuição entre Regular, Suficiente, Bom e Ótimo.
2. Comparar classificações entre macrorregiões e unidades federativas.
3. Descrever a variação temporal entre quadrimestres disponíveis.
4. Examinar associação com características territoriais públicas, incluindo porte populacional e densidade demográfica, quando fonte e compatibilidade temporal forem confirmadas.
5. Explorar indicadores socioeconômicos adicionais somente se houver fonte pública municipal válida e comparável.

A originalidade não será presumida a partir da ausência de um artigo encontrado em busca preliminar. Será feita busca focada na literatura e em produtos públicos que já apresentam rankings municipais de C5; a contribuição deverá estar na análise longitudinal e na associação territorial predefinida, se os dados permitirem.

## 5. Desenho e unidade de análise
Estudo ecológico longitudinal. Unidade de observação: **município × quadrimestre × tipo de equipe**, com contagens agregadas de equipes por classificação C5. A unidade não será paciente nem equipe individual. Município será identificado pelo código IBGE de sete dígitos.

Serão incluídos municípios com pelo menos uma equipe válida e resultado público no período. O manual SIAPS informa que o painel considera somente equipes válidas para o componente selecionado.

## 6. Elegibilidade
### Inclusão
- Dados públicos do SIAPS relativos ao indicador C5.
- Município identificável por código IBGE.
- Quadrimestre concluído e publicado.
- Tipo de equipe identificável, quando disponível.
- Contagens agregadas por uma das categorias oficiais C5.

### Exclusão
- Dados nominais, individualizados, restritos ou obtidos por credencial não pública.
- Registros sem município ou período identificáveis.
- Duplicações não resolvidas por confronto com metadados.
- Equipes não válidas para o componente, caso apareçam separadamente.
- Linhas com campos essenciais ausentes/inconsistentes sem correção documentável.

Ausência de resultado não será convertida em zero.

## 7. Fontes de dados
### 7.1 Desfecho — SIAPS
Painel público: https://relatorioaps.saude.gov.br/

O manual oficial descreve consulta por componente, quadrimestre, UF e município, visualização do conceito obtido por indicador e exportação XLSX/CSV. Apresenta contagens agregadas de equipes por classificação, por quadrimestre e tipo de equipe, considerando equipes válidas.

A aquisição manual está documentada. Uma API pública estável ou método inteiramente automatizado de exportação ainda não foi confirmado. Isso será um portão de viabilidade técnica.

### 7.2 Covariáveis — IBGE
Serão priorizadas população municipal, densidade demográfica e composição urbana/rural, usando tabelas oficiais do Censo 2022 e/ou estimativas municipais, após confirmar a tabela exata, a cobertura e o procedimento de extração.

Renda domiciliar per capita municipal não será presumida como disponível. Só será utilizada se identificarmos tabela oficial municipal adequada.

### 7.3 Vinculação
A vinculação será feita pelo código IBGE. Serão documentadas compatibilidade territorial e mudanças de limites. Não haverá junção baseada apenas no nome municipal.

## 8. Definição do indicador C5 e desfechos
A definição oficial, os períodos de referência das práticas, as regras específicas por tipo de equipe e os pontos de corte estão documentados em docs/c5-indicator-definition.md e na Nota Metodológica C5 vigente.

O C5 é calculado para equipes (granularidade técnica INE) a partir de práticas de cuidado documentadas para pessoas com hipertensão vinculadas à equipe. A exportação pública municipal não fornece o registro de cada pessoa nem, necessariamente, a linha individual de cada equipe: fornece contagens agregadas de equipes por classificação. Assim, a unidade de análise proposta é a distribuição de classificações no município, quadrimestre e tipo de equipe.

### Desfecho primário
Proporção de equipes classificadas como Ótimo no C5 por município, quadrimestre e tipo de equipe: contagem agregada de equipes Ótimo dividida pelo total de equipes classificadas no mesmo estrato.

O denominador será a soma das contagens Regular, Suficiente, Bom e Ótimo somente se a exportação confirmar que as categorias são exaustivas e mutuamente exclusivas.

### Desfechos secundários
- Contagem e proporção em cada classificação.
- Proporção de equipes classificadas como Bom ou Ótimo.
- Distribuição por macrorregião, UF, quadrimestre e tipo de equipe.

Não será chamado de “taxa de controle da hipertensão”, “proporção de pacientes controlados” ou “qualidade clínica individual”. Os termos usados serão “classificação C5 das equipes” e “distribuição municipal das classificações”.

## 9. Exposições e covariáveis
Exposição geográfica principal: macrorregião brasileira.

Covariáveis candidatas: população, densidade demográfica, proporção urbana (se disponível), tipo de equipe e quadrimestre. Outras covariáveis socioeconômicas só serão adicionadas se houver fonte pública municipal, definição e ano de referência documentados. A seleção será feita antes de observar associações.

## 10. Plano estatístico
1. Validar integridade, duplicações, completude, códigos IBGE e soma das categorias.
2. Descrever contagens e proporções por categoria, região, UF, quadrimestre e tipo de equipe.
3. Calcular intervalos de confiança binomiais apropriados.
4. Elaborar mapas apenas para áreas observadas; não interpolar municípios sem dados.
5. Modelo candidato: regressão binomial para contagem de equipes Ótimo em relação ao total classificado, com efeitos de macrorregião, período, tipo de equipe e covariáveis predefinidas. Medidas repetidas por município serão consideradas por modelo misto ou método equivalente, conforme estrutura e quantidade de períodos disponíveis.
6. Avaliar sobredispersão, ajuste, resíduos, colinearidade e observações influentes.
7. Se o modelo não convergir ou premissas não forem atendidas, aplicar alternativa documentada e manter a análise descritiva como núcleo.
8. Não interpretar associação como causalidade.

### Sensibilidades
- Análise separada por tipo de equipe.
- Exclusão de observações com denominador muito pequeno, com limiar definido antes da análise de associação.
- Análise restrita ao último quadrimestre completo.
- Comparação antes/depois de reprocessamentos quando houver versões históricas.

## 11. Dados ausentes e qualidade
- Ausência de exportação não significa zero.
- Não haverá imputação de desfecho.
- Covariáveis ausentes serão descritas; análise completa será considerada quando justificável.
- Dados brutos serão preservados sem edição.
- Cada arquivo terá URL, filtros, data/hora, nome, tamanho e SHA-256.
- Transformações serão executadas por scripts versionados.

## 12. Risco de viés e limitações
Limitações esperadas: falácia ecológica; qualidade e reprocessamento do SIAPS; equipes válidas para cofinanciamento podem diferir de outras equipes; mudanças metodológicas; série temporal curta; ausência de dados individuais; incompatibilidade temporal de covariáveis censitárias.

O C5 reflete práticas registradas e classificações de equipes; não equivale a controle clínico da hipertensão em pacientes.

## 13. Ética e proteção de dados
O protocolo restringe-se a informações públicas e dados agregados sem possibilidade de identificação individual. Não haverá contato, recrutamento, intervenção, prontuários ou bases nominais.

O enquadramento pretendido é o art. 26, incisos II e V, da Resolução CNS nº 674/2022, consideradas as orientações do Ofício Circular nº 12/2023/CONEP. A dispensa depende de todos os procedimentos permanecerem nessas hipóteses. Inclusão de dados individuais, nominais, restritos ou identificáveis interrompe o fluxo até nova avaliação.

Não será declarada aprovação ética. O manuscrito descreverá a base normativa e o escopo efetivamente utilizado. Exigências documentais da revista serão verificadas antes da submissão.

## 14. Autoria e IA
Haverá um único autor humano, responsável pela concepção, decisões metodológicas, validação das fontes, interpretação, integridade e versão final.

IA poderá auxiliar programação, organização de referências, tabelas, figuras, revisão textual e verificações. Não será autora nem segunda avaliadora independente. O uso será registrado com ferramenta/modelo quando conhecido, tarefa, data e validação humana.

## 15. Relato
O manuscrito seguirá STROBE e considerará limitações específicas de estudos ecológicos. Fontes, definições, scripts, ambiente e desvios serão documentados.

## 16. Portões antes do congelamento
- [ ] Obter arquivo CSV/XLSX real do C5.
- [ ] Confirmar município, período, tipo, classificação e contagem.
- [ ] Confirmar cobertura nacional sem credencial privilegiada.
- [ ] Confirmar quadrimestres e política de reprocessamento.
- [ ] Arquivar e versionar Nota Metodológica C5 vigente.
- [ ] Confirmar tabelas IBGE e variáveis exatas.
- [ ] Testar aquisição automatizada ou documentar limitação.
- [ ] Busca de originalidade focada na mesma pergunta/indicador e nos rankings públicos existentes.
- [ ] Congelar plano analítico antes de associações.
- [ ] Aprovação humana e tag Git antes da análise principal.

## 17. Resultados
Nenhuma análise foi realizada nesta versão. Não há resultados, estimativas ou conclusões. Qualquer número ilustrativo será identificado como exemplo, nunca como achado.
