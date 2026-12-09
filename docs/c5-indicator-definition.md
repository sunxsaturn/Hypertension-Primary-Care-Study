# Definição operacional do indicador C5 — cuidado da pessoa com hipertensão

**Fonte canônica:** Ministério da Saúde, Nota Metodológica C5 — Cuidado da Pessoa com Hipertensão, página oficial com atualização indicada em 02/10/2026.

URL: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view

## Conceito e nível de mensuração

O C5 monitora o cuidado contínuo de pessoas com hipertensão na APS por meio de práticas assistenciais registradas para pessoas vinculadas às equipes. A nota metodológica descreve atualização dos registros e avaliação quadrimestral. O cálculo de origem é realizado no nível da equipe; a identificação técnica de equipe no sistema não será extraída nem utilizada neste estudo.

A classificação do C5 é um resultado derivado de práticas registradas no acompanhamento de pessoas hipertensas vinculadas à equipe. O desfecho deste projeto é ainda mais agregado: contagens públicas de equipes nas quatro categorias de classificação por município, quadrimestre e tipo amplo de equipe (eSF/eAP). O estudo não recebe nem reconstrói registros individuais, pontuações individuais, prontuários ou identificadores de equipes.

O C5 não é uma medida direta da pressão arterial controlada de cada pessoa, não estima prevalência, adesão terapêutica ou eventos clínicos. Sua mensuração depende da documentação assistencial e pode ser afetada por atraso, incompletude ou mudanças na regra de extração.

## Quatro boas práticas

A nota técnica atribui 25 pontos a cada prática:

1. Pelo menos uma consulta presencial ou remota com médico ou enfermeiro nos últimos seis meses.
2. Pelo menos um registro de aferição da pressão arterial nos últimos seis meses.
3. Registro de peso e altura no mesmo atendimento/registro elegível, dentro dos últimos doze meses, conforme a redação e regra operacional da nota vigente.
4. Pelo menos duas visitas domiciliares realizadas por ACS/TACS, com intervalo mínimo de 30 dias, nos últimos doze meses.

**Exceção:** para equipe de Atenção Primária (eAP), tipo 76, a prática 4 não é considerada como condicionante de pontuação. Os resultados e a interpretação por tipo de equipe devem respeitar essa regra. Não combinar eSF e eAP sem estratificação ou harmonização explicitamente justificada.

## Classificações oficiais

A nota vigente descreve os seguintes intervalos:

| Classificação | Pontuação |
|---|---:|
| Ótimo | >75 a 100 |
| Bom | >50 a 75 |
| Suficiente | >25 a 50 |
| Regular | ≤25 |

Os limites são aplicados à pontuação do indicador conforme a nota oficial. A análise deste estudo não recalculará o escore individual de pessoas nem o escore de cada INE a partir de prontuários. Utilizará somente a distribuição agregada de equipes por classificação que o painel público disponibilizar.

## O que o projeto poderá medir

O desfecho do estudo é a proporção/contagem de equipes públicas classificadas em cada categoria do C5, por município, quadrimestre e tipo de equipe, conforme o esquema exportado.

O estudo **não** poderá estimar:
- prevalência de hipertensão;
- número de pacientes controlados;
- proporção individual de pacientes com PA controlada;
- adesão individual;
- incidência de complicações cardiovasculares;
- qualidade clínica individual de qualquer paciente.

## Limites de interpretação

- Classificação C5 é uma medida de desempenho da equipe baseada em boas práticas registradas.
- Dados agregados não permitem inferir o cuidado ou o controle pressórico de cada paciente.
- Resultados municipais são ecológicos e não podem ser atribuídos a indivíduos.
- Considerar apenas equipes válidas para o componente introduz potencial diferença entre a população de equipes elegíveis e o conjunto total de equipes existentes.
- O período de avaliação quadrimestral não deve ser confundido com o período de observação de cada prática (seis ou doze meses).

## Controle de versão

Antes do congelamento do protocolo, arquivar no repositório a cópia da nota metodológica efetivamente utilizada, registrar data de acesso e SHA-256. Se a nota mudar, registrar a versão e avaliar se é necessária análise por período ou uma regra de harmonização.


## Fonte pública utilizada no projeto

O endpoint público identificado para o relatório de Cofinanciamento da APS — Avaliação é:

`POST https://apisiaps.saude.gov.br/api/public/componente/indicador-quadrimestre/filtro`

A resposta de teste para C5 utiliza o array `conceitoPorIndicadorQualidade`, selecionando `coTipoIndicador=104` e o rótulo “Cuidado da Pessoa com Hipertensão”. A estrutura agregada apresenta código municipal SIAPS de seis dígitos, UF, quadrimestre, tipo amplo de equipe (`eSF` ou `eAP`) e contagens para cada uma das quatro classificações. O código municipal é vinculado ao código IBGE de sete dígitos por correspondência unívoca na tabela municipal de 2022 e conferência da UF.

O esquema observado não distingue subtipos de eAP 70 e 76. Portanto, não se deve atribuir uma classificação ou regra específica a esses subtipos a partir do agregado eAP. A exceção de pontuação para eAP tipo 76 é descrita como limitação do nível agregado.

A identificação do endpoint e uma resposta de teste HTTP 200 não substituem a validação da série longitudinal. O conjunto será considerado apto somente depois de confirmar os cinco quadrimestres, a cobertura por município/tipo, ausência de chaves duplicadas, categorias exaustivas e integridade dos arquivos brutos e processados.
