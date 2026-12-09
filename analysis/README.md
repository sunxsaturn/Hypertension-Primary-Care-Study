# Plano de análise estatística — versão executável

**Status:** base C5 adquirida e validada estruturalmente para cinco quadrimestres. A primeira execução sobre dados reais estimou os quatro modelos GEE sem avisos de convergência. A análise será considerada preliminar até concluir a avaliação de comparabilidade temporal e a definição final do papel do estrato eAP.

## Unidade, desfecho e população

A unidade é município × quadrimestre × tipo amplo de equipe (eSF/eAP). O desfecho é a contagem de equipes classificadas como Ótimo dividida pelo total das quatro classificações C5 (Ótimo, Bom, Suficiente e Regular). Ausência de município em período não é zero.

O painel inclui 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2. As observações foram recuperadas em uma fotografia da API pública em 9 de dezembro de 2026, com 27 UFs em cada quadrimestre. A série contém 132.256 linhas normalizadas e 135 extratos brutos C5 gzip.

## Exposição e covariáveis

- Exposição principal: rendimento domiciliar per capita mediano municipal de 2022, SIDRA 10295, variável 13534, padronizado por desvio-padrão entre os municípios com covariáveis IBGE.
- Sensibilidade: rendimento médio per capita, variável 13431.
- Covariáveis contextuais: macrorregião e logaritmo da população residente de 2022, SIDRA 4709, variável 93.
- O rendimento representa nível de renda, não desigualdade. A população de 2022 não é denominador do C5 nem estimativa para 2025–2026.

Boa Esperança do Norte (MT; IBGE 5101837), criado em 2025, permanece nas descrições C5 sem receber covariáveis de outro município. É excluído somente dos modelos de associação com renda/população de 2022.

## Hierarquia dos modelos

**Modelo inferencial primário:** eSF com rendimento mediano padronizado, quadrimestre categórico, interação rendimento × quadrimestre, macrorregião e log(população 2022). Regressão binomial agrupada via GEE, município como cluster, correlação exchangeable e covariância robusta sandwich.

A escolha de eSF como estrato primário decorre da limitação da fonte pública: a categoria eAP não distingue os subtipos 70 e 76, embora a Nota C5 preveja uma regra diferente para a prática de visita domiciliar na eAP tipo 76. Assim, o modelo agregado de eAP **não será tratado como confirmatório nem diretamente comparável à eSF**.

**Análises secundárias/sensibilidade:**
- eSF com rendimento médio em vez de mediano;
- eAP com rendimento mediano e médio, sempre descritos como exploratórios devido à mistura não observável dos subtipos eAP 70/76.

O script registra a função de cada modelo (primário, sensibilidade ou exploratório), clusters, observações, equipes, períodos, exclusões de covariáveis e avisos. Falha em um modelo exploratório não invalida o modelo primário; falha no GEE primário impede inferência principal.

## Comparabilidade temporal e versões do SIAPS

Os resultados foram recuperados juntos em dezembro de 2026, mas isso não garante por si só que os quadrimestres reflitam uma regra metodológica invariável. O histórico oficial do SIAPS registra reprocessamento de indicadores de janeiro a outubro de 2025 na versão 1.4, em 30/12/2025, e novas funcionalidades/reprocessamentos/correções na versão 2.2, em 23/11/2026. O changelog público da versão 2.2 não especifica se o C5 histórico foi reprocessado. A página oficial do C5 indica atualização em 02/10/2026; o documento atualmente acessível mantém a lista CBO 5151-05 nos registros de PA/antropometria, e o guia atual do e-SUS APS também apresenta esse CBO para o C5.

Por isso, as diferenças entre quadrimestres serão descritas como diferenças na **classificação recuperada do SIAPS** em uma extração comum realizada em dezembro de 2026. Não serão chamadas de melhora real do cuidado nem mudança causal. Antes de congelar o protocolo, deverá ser verificado se houve alteração de fórmula/eligibilidade do C5 ou reprocessamento histórico que afete a comparabilidade. As interações de rendimento × quadrimestre serão reportadas como associações condicionais entre períodos recuperados, com essa limitação explícita.

## Diagnósticos e validações

1. Códigos IBGE, metadados municipais e UF concordantes; chaves únicas.
2. Quatro categorias em cada grupo município × período × tipo; contagens inteiras não negativas.
3. Nenhuma ausência tratada como zero.
4. Todos os cinco quadrimestres presentes nos dois estratos, sem exigir que o mesmo município apareça em todos os períodos.
5. Matriz de desenho de posto completo, ao menos 30 clusters, erros-padrão positivos e finitos.
6. Avisos de convergência são motivo para não aceitar o modelo como estimado.
7. Intervalos de confiança robustos e testes conjuntos da interação rendimento × quadrimestre.
8. Arquivos de resultados e figuras gerados somente por scripts a partir dos dados versionados.

A análise é ecológica e não estima controle pressórico individual, prevalência, adesão terapêutica ou efeito causal.
