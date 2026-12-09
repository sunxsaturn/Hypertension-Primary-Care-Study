# Definição operacional do indicador C5 — cuidado da pessoa com hipertensão

**Fonte canônica:** Ministério da Saúde, Nota Metodológica C5 — Cuidado da Pessoa com Hipertensão, página oficial com atualização indicada em 02/10/2026.

URL: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view

## Conceito

O C5 monitora o cuidado da pessoa com hipertensão na APS por meio de boas práticas registradas. A nota metodológica descreve atualização mensal dos registros e avaliação quadrimestral. A granularidade técnica do indicador é a equipe identificada pelo INE.

O indicador não é uma medida direta de pressão arterial controlada nem um desfecho clínico. A pontuação depende de práticas assistenciais registradas e pode ser influenciada por qualidade, atraso ou completude da documentação.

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


## Comparação de versão e implicação analítica — revisão de 2026-12-09

A versão anterior da nota, SEI nº 0050086608, publicada em 23/09/2025, e a versão atualmente publicada, SEI nº 0056042518, assinada em 19/06/2026 e 21/06/2026, mantêm os quatro domínios gerais, o peso de 25 pontos por domínio e as faixas de classificação. Contudo, a versão vigente modificou os grupos de CBO considerados elegíveis para registros de procedimentos:

- Para aferição da pressão arterial, o detalhamento da versão anterior incluía o CBO 5151-05 (Agente Comunitário de Saúde); a versão vigente não o inclui mais nessa tabela específica e amplia os grupos profissionais considerados elegíveis.
- A versão vigente acrescenta grupos profissionais, incluindo o CBO 3224, às regras gerais de procedimentos e às tabelas de elegibilidade específicas.
- A versão vigente amplia também os grupos profissionais elegíveis para a prática de antropometria.

A Nota Metodológica C5 vigente continua prevendo regra específica para eAP tipo 76: a visita domiciliar não condiciona a pontuação. A API pública usada neste projeto apresenta somente o tipo amplo eAP, sem distinção verificável entre eAP 70 e 76. Por isso, os resultados eAP são exploratórios.

**Implicação:** a manutenção das quatro práticas e dos pesos não prova equivalência dos cálculos entre versões, pois o conjunto de registros profissionais elegíveis foi alterado. O período 2026Q2 (maio–agosto) atravessa a data de assinatura da nota vigente. O SIAPS não informa no agregado a versão da regra aplicada a cada quadrimestre nem a competência exata de implantação/reprocessamento. Os cinco períodos são apresentados somente descritivamente; não se estima tendência temporal nem interação renda × período. A análise de associação usa o retrato público atual de 2026Q2 e é interpretada como exploratória, com ressalva de que o período contém meses anteriores e posteriores à assinatura da nova nota.

A comparação detalhada, com cronologia das versões SIAPS e links para as duas notas oficiais, está em `docs/temporal-comparability-review.md`.
