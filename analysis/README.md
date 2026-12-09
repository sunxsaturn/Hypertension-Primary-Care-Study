# Plano de análise estatística — versão candidata

**Status:** base C5 adquirida e validada estruturalmente para cinco quadrimestres. A análise reproduzível está em execução/validação sobre os dados reais; nenhum resultado inferencial é declarado antes da conclusão dos modelos e diagnósticos.

## Unidade de análise

Município × quadrimestre × tipo de equipe, se o arquivo oficial fornecer essa dimensão. O identificador municipal será o código IBGE de sete dígitos. O painel candidato compreende os quadrimestres 2025.1, 2025.2, 2025.3, 2026.1 e 2026.2, sujeitos à confirmação de comparabilidade e homologação na fonte oficial.

## Desfecho

Contagem de equipes classificadas como Ótimo no C5. O denominador candidato será o total de equipes classificadas nas quatro categorias (Regular, Suficiente, Bom e Ótimo) no mesmo município, quadrimestre e tipo de equipe. O cálculo só será permitido após comprovar que as categorias são exaustivas e mutuamente exclusivas na exportação.

Ausência de registro, município não exibido ou quadrimestre indisponível nunca será codificado como zero. A classificação C5 será interpretada como desempenho de equipe baseado em práticas registradas, não como controle pressórico individual.

## Exposição e covariáveis

- **Exposição principal:** rendimento nominal mensal domiciliar per capita mediano municipal de 2022 (SIDRA 10295, variável 13534), padronizado em unidades de desvio-padrão.
- **Sensibilidade:** rendimento médio per capita de 2022 (variável 13431).
- **Covariáveis contextuais candidatas:** macrorregião e logaritmo da população residente municipal de 2022 (SIDRA 4709, variável 93). População de 2022 caracteriza porte municipal, não substitui estimativa de 2025–2026.
- **Tempo:** quadrimestre como variável categórica, sem pressupor tendência linear em uma série curta.

A base harmonizada de renda e população possui 5.570 municípios e foi unida por código IBGE.

## Modelo candidato

Regressão binomial agrupada para equipes Ótimo versus demais classificações, com rendimento mediano padronizado, quadrimestre e interação rendimento × quadrimestre. Região e log(população 2022) serão covariáveis contextuais candidatas, avaliadas por parcimônia e colinearidade.

Como há observações repetidas dos municípios, a opção principal candidata é GEE binomial, município como cluster e erros-padrão robustos. Modelo misto ou beta-binomial poderá ser avaliado como sensibilidade quando estrutura, sobredispersão e convergência justificarem.

eSF e eAP serão analisadas separadamente sempre que possível, respeitando a regra de pontuação específica da eAP tipo 76. Não será feita análise combinada sem harmonização metodológica explícita.

## Controle de qualidade e diagnósticos

1. Preservar exportação SIAPS bruta, URL, filtros, data, tamanho, SHA-256 e manifesto de proveniência.
2. Validar classificação, contagens inteiras não negativas, chaves únicas e consistência de município/quadrimestre/tipo de equipe.
3. Confirmar se as quatro categorias totalizam o número de equipes classificadas.
4. Descrever completude por período, município, região e tipo de equipe; não imputar ausência como zero.
5. Verificar sobredispersão, ajuste, resíduos, observações influentes e estabilidade dos coeficientes.
6. Documentar reprocessamentos do SIAPS e mudanças na nota metodológica.
7. Gerar todas as tabelas e figuras por código a partir de dados versionados.

## Relato e interpretação

Apresentar medidas de associação com intervalos de confiança de 95%, estimativas absolutas/previstas quando apropriado e denominadores explícitos. Não interpretar associação como causalidade e não realizar inferência individual a partir de dados ecológicos.

O código de análise só será finalizado após validar o esquema real da exportação C5. Não serão produzidas tabelas de resultados com dados simulados, valores hipotéticos ou números digitados manualmente.
