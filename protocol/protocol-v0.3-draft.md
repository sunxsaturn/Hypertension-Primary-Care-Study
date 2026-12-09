# Protocolo — versão 0.3 (histórico; substituído)

> **Aviso:** este documento preserva a versão longitudinal anterior para rastreabilidade. O protocolo vigente é [protocol-v0.4-draft.md](protocol-v0.4-draft.md), que elimina inferência temporal após a identificação de mudança metodológica no C5 em 2026.


- Data: 2026-12-08. Versão histórica, mantida para rastreabilidade.
- Status: supersedido em 2026-12-09 pelo protocolo v0.4, após revisão de comparabilidade metodológica do C5. Não utilizar como protocolo vigente.
- Autoria: um único autor humano.
- Desenho candidato: estudo ecológico longitudinal de painel municipal com dados públicos agregados.

## 1. Título provisório

**Rendimento domiciliar per capita e evolução do cuidado registrado à pessoa com hipertensão na Atenção Primária à Saúde no Brasil: estudo ecológico longitudinal com dados públicos do SIAPS, 2025–2026.**

## 2. Justificativa, antecedentes e lacuna

O C5 do SIAPS é um indicador específico para o cuidado à pessoa com hipertensão na APS. A metodologia ministerial utiliza práticas registradas para pessoas com hipertensão vinculadas à equipe e resulta em uma classificação de desempenho da equipe, atualizada por quadrimestre. O presente estudo analisará somente as contagens agregadas de equipes por classificação.

A associação entre nível socioeconômico local e desempenho de equipes de APS já foi investigada longitudinalmente no PMAQ por Kovacs et al. (2021), em três rodadas de 2011–2019. Estudos mais recentes também investigaram indicadores de hipertensão no Previne Brasil/SISAB e a completude do cuidado em UBS usando o Censo Nacional das UBS de 2024. Além disso, painéis públicos já apresentam rankings e tendências descritivas do C5. Portanto, o projeto não reivindicará novidade por simplesmente relacionar renda e desempenho, por utilizar desenho ecológico/longitudinal, nem por descrever novamente o ranking C5.

A contribuição potencial é investigar a associação ecológica entre rendimento municipal e distribuição das classificações de equipes no indicador C5 do SIAPS, específico para hipertensão, nos quadrimestres do arranjo atual. A análise confirmatória será restrita a eSF. A categoria pública eAP não distingue os subtipos 70 e 76, embora a regra de visita domiciliar do C5 seja diferente para eAP tipo 76; modelos eAP serão exploratórios e não diretamente comparados a eSF. A avaliação dos antecedentes está documentada em docs/originality-assessment.md.

## 3. Pergunta principal

Entre municípios brasileiros, o rendimento domiciliar per capita mediano do Censo 2022 está associado à proporção de equipes classificadas como Ótimo no indicador C5 do SIAPS, e essa associação varia entre os quadrimestres públicos comparáveis de 2025–2026?

A pergunta não pressupõe que essa associação seja inédita em sentido amplo: o antecedente PMAQ de Kovacs et al. já investigou renda e desempenho longitudinal de equipes da APS. A questão atual é específica ao C5/SIAPS e à distribuição municipal de suas classificações no modelo vigente.

## 4. Objetivos

### Primário
Estimar a associação entre o rendimento domiciliar per capita mediano municipal (Censo 2022) e a proporção de equipes classificadas como Ótimo no C5 ao longo dos quadrimestres, incluindo interação entre rendimento e período.

### Secundários
1. Descrever a distribuição municipal das classificações Regular, Suficiente, Bom e Ótimo por quadrimestre.
2. Estimar diferenças territoriais e regionais na proporção de equipes Ótimo.
3. Testar se a associação entre rendimento e C5 varia entre quadrimestres.
4. Avaliar heterogeneidade por tipo de equipe (eSF/eAP), se a dimensão estiver disponível na exportação pública.
5. Examinar rendimento médio per capita como medida complementar/sensibilidade, caso os dados estejam disponíveis com a mesma definição territorial.

## 5. Desenho e unidade de análise

Estudo observacional ecológico longitudinal de painel. A unidade de observação será município × quadrimestre × tipo amplo de equipe, com a distribuição de equipes nas quatro categorias C5.

O endpoint público identificado apresenta a dimensão de tipo amplo de equipe como eSF ou eAP. Não foi demonstrada disponibilidade da distinção entre os subtipos de eAP 70 e 76. A análise, portanto, estratificará eSF e eAP, mas não poderá separar os subtipos de eAP se essa informação não constar da exportação pública. Essa limitação é relevante porque a Nota Metodológica C5 contém regra específica para a prática de visita domiciliar na eAP tipo 76.

A população analítica de cada quadrimestre será formada por municípios com registros C5 públicos, válidos e mapeáveis para código IBGE. Ausência de resultado municipal não será codificada como zero; o denominador será construído exclusivamente a partir das contagens classificadas efetivamente recebidas.

## 6. Período candidato

Períodos candidatos:
- 2025 — 1º quadrimestre;
- 2025 — 2º quadrimestre;
- 2025 — 3º quadrimestre;
- 2026 — 1º quadrimestre;
- 2026 — 2º quadrimestre.

O período será confirmado na tela/exportação oficial antes do congelamento do protocolo.

## 7. Desfecho

### Definição do indicador de origem

A Nota Metodológica C5 do Ministério da Saúde (publicada em 23/09/2025; atualizada em 02/10/2026) define quatro práticas de cuidado registradas para pessoas com hipertensão vinculadas à equipe, cada uma com peso de 25 pontos: (1) consulta com médico ou enfermeiro nos últimos seis meses; (2) aferição da pressão arterial nos últimos seis meses; (3) registro de peso e altura no período de doze meses; e (4) duas visitas domiciliares de ACS/TACS com intervalo mínimo de 30 dias no período de doze meses. Para eAP tipo 76, a prática de visita domiciliar não condiciona a pontuação. A classificação do indicador é aplicada ao desempenho da equipe segundo os critérios oficiais.

O C5 é derivado de registros de práticas para pessoas vinculadas à equipe, mas o estudo não acessará pessoas, prontuários ou escore individual. A fonte pública disponibiliza contagens agregadas de equipes em quatro classes; esse será o nível de informação utilizado.

### Desfecho primário

Proporção de equipes classificadas como Ótimo entre todas as equipes classificadas (Ótimo + Bom + Suficiente + Regular) no mesmo município, quadrimestre e tipo amplo de equipe (eSF/eAP). O denominador só será calculado após confirmar que as categorias são exaustivas e mutuamente exclusivas na resposta agregada. Os quatro valores de contagem serão preservados, inclusive zeros explícitos.

### Desfechos secundários

- contagem e proporção de equipes em cada classificação;
- proporção de equipes em Regular/Suficiente;
- distribuição das classificações por região, quadrimestre e tipo amplo de equipe;
- cobertura e completude municipal por quadrimestre.

O desfecho é a distribuição de classificações de equipes baseada em práticas registradas. Não é prevalência de hipertensão, proporção de pacientes com pressão controlada, adesão terapêutica ou evento cardiovascular. Não será interpretado como efeito clínico em indivíduos.

## 8. Exposição principal

Rendimento nominal mensal domiciliar per capita **mediano**, municipal, Censo Demográfico 2022, SIDRA tabela 10295, variável 13534.

A exposição é medida em reais nominais de julho de 2022. A tabela 10295 também disponibiliza o rendimento médio (variável 13431), que poderá ser usado em análise complementar. A tabela distingue sexo, cor/raça e grupo de idade; a consulta deverá selecionar explicitamente as categorias “Total” dessas três classificações.

O rendimento provém do questionário da amostra do Censo 2022. A coleta via API pública SIDRA foi validada para 5.570 municípios, sem valores ausentes para as variáveis mediana e média. Serão documentadas as limitações de precisão amostral. Não será interpretado como medida direta de desigualdade de renda.

## 9. Fontes

### SIAPS

A fonte é o módulo público de Cofinanciamento da APS — Avaliação, relatório “Qualidade – Conceito Obtido por Indicador”. A tela pública e o endpoint de consulta agregada foram identificados. A consulta nacional usa somente filtros públicos de quadrimestre, com UF e município vazios, e seleciona C5 pelo código 104 (“Cuidado da Pessoa com Hipertensão”). Os registros esperados contêm município, UF, quadrimestre, tipo amplo de equipe, rótulo do indicador e quatro contagens de classificação.

A coleta automatizada foi concluída para os cinco períodos predefinidos. As 27 UFs responderam em cada quadrimestre; não houve estado sem resposta nem sem registros C5. O arquivo processado contém 132.256 linhas normalizadas, e 135 respostas brutas filtradas para C5 foram arquivadas com hashes. A cobertura municipal variou de 5.567 a 5.570 municípios por período. Foram usadas apenas respostas públicas agregadas, sem autenticação privilegiada, dados nominais, CNES ou INE. A comparabilidade metodológica temporal ainda precisa ser avaliada antes do congelamento final do protocolo. O SIAPS registra reprocessamento de indicadores de janeiro a outubro de 2025 na versão 1.4 (30/12/2025) e reprocessamentos/correções na versão 2.2 (23/11/2026); o changelog público não especifica se o C5 histórico foi recalculado. Os quadrimestres serão interpretados como resultados disponíveis numa extração comum de dezembro de 2026, não necessariamente como uma série de desempenho metodologicamente invariável.

### IBGE/SIDRA — renda
Tabela 10295, período 2022, variáveis 13431 (rendimento médio) e 13534 (rendimento mediano), com nível territorial N6 (município) e categorias totais de sexo, cor/raça e grupo de idade. Coleta validada em 5.570 municípios; arquivos brutos, processados e manifestos com SHA-256 estão em data/raw/, data/processed/ e data/metadata/.

### IBGE/SIDRA — população
Tabela 4709, período 2022, variável 93 (população residente), nível N6. A coleta e a junção por código IBGE de sete dígitos foram automatizadas para 5.570 municípios. Boa Esperança do Norte (MT; código 5101837), criado em 2025, não existia como município separado no Censo 2022. Sua classificação C5 será preservada nas descrições, mas não receberá rendimento ou população de 2022 de outro território e será excluída apenas dos modelos que exigem essas covariáveis. A população será usada para caracterizar o porte municipal e como covariável contextual candidata; não será o denominador do C5 nem substitui estimativas populacionais de 2025–2026.

## 10. Plano analítico candidato

1. Validar contagens das quatro categorias C5, completude e chaves município/período/tipo de equipe.
2. Calcular a proporção municipal de equipes Ótimo e respectivos intervalos de confiança.
3. Descrever a distribuição e a evolução das classificações por quadrimestre.
4. Padronizar rendimento mediano em desvio-padrão para interpretação.
5. Modelo principal candidato: regressão binomial agrupada para a contagem de equipes Ótimo em relação ao total de equipes classificadas (Ótimo versus Bom/Suficiente/Regular), com rendimento mediano padronizado, quadrimestre como fator categórico e interação rendimento × quadrimestre. Região e logaritmo da população residente de 2022 serão covariáveis contextuais candidatas, com avaliação de colinearidade, sobreajuste e parcimônia.
6. Como há observações repetidas por município, a opção principal candidata é GEE binomial com município como cluster e erros-padrão robustos. Serão avaliadas convergência, sobredispersão, tamanho efetivo de clusters, ajuste e influência. Modelo misto ou beta-binomial só será considerado como sensibilidade quando houver justificativa empírica e estabilidade.
7. O modelo inferencial primário será estimado em eSF, com rendimento mediano como exposição principal. O modelo eSF com rendimento médio será análise de sensibilidade. Os modelos eAP (mediano e médio) serão exploratórios, pois a fonte pública não separa eAP tipos 70 e 76, para os quais a regra de visita domiciliar difere. Não será realizada estratificação artificial de eAP tipo 70 versus 76 sem dado público correspondente.
8. Avaliar sobredispersão, ajuste, resíduos e influência. Se o modelo não for adequado, manter análise descritiva e usar alternativa pré-especificada.
9. Não fazer inferência causal.

## 11. Portões de viabilidade

- [x] Identificar a tela pública do Cofinanciamento e o endpoint agregado C5 (código 104).
- [x] Confirmar resposta pública HTTP 200 em consulta nacional de teste para o 2º quadrimestre de 2026.
- [x] Identificar no objeto de C5 a dimensão municipal (código SIAPS de seis dígitos), UF, quadrimestre, tipo amplo de equipe e quatro contagens de classificação.
- [x] Confirmar que os registros C5 inspecionados não expõem campos de identificação individual, CNES ou INE.
- [x] Concluir a coleta automatizada dos cinco quadrimestres e arquivar 135 respostas brutas filtradas somente para C5, hashes e manifesto.
- [x] Validar resposta das 27 UFs em todos os cinco períodos, códigos IBGE, chaves agregadas únicas, contagens inteiras não negativas e presença das quatro classes.
- [x] Confirmar que o esquema público fornece as quatro contagens C5 em cada linha agregada; não foi identificado campo independente de total de equipes na mesma estrutura para reconciliação externa.
- [ ] Verificar comparabilidade metodológica e reprocessamentos entre quadrimestres, incluindo alterações documentadas de regras e revisões retroativas da fonte.
- [ ] Congelar o conjunto analítico, critérios de inclusão e plano final antes de examinar associações.
- [x] Coletar rendimento mediano e médio via API pública SIDRA, tabela 10295 (5.570 municípios, sem ausências nas duas variáveis).
- [x] Coletar população residente de 2022 via SIDRA 4709, variável 93 (5.570 municípios).
- [x] Vincular renda e população por código IBGE e validar cobertura municipal idêntica (5.570 linhas).
- [x] Confirmar cobertura C5 por município/período/tipo de equipe e documentar ausências (27 UFs respondentes em cada período; 5.567–5.570 municípios com dados por quadrimestre).
- [x] Atualizar busca exploratória com estudo longitudinal PMAQ sobre renda e desempenho de equipes (Kovacs et al., 2021), estudo de indicadores do Previne Brasil (Souza et al., 2024) e estudos recentes de 2026 sobre completude do cuidado e tendências do SISAB.
- [ ] Congelar o protocolo antes de qualquer análise de associação.

Se os dados C5 públicos não permitirem painel municipal comparável, o estudo será reformulado ou interrompido; não serão usados endpoints restritos ou individualizados.

## 12. Ética

O desenho pretende utilizar exclusivamente informações públicas e dados agregados, sem identificação individual. O enquadramento pretendido é o art. 26, incisos II e V, da Resolução CNS nº 674/2022, condicionado à manutenção integral desse escopo. Não será declarada aprovação ética nem dispensa definitiva antes da confirmação das características de todas as fontes e operações.

## 13. Autoria e IA

Um único autor humano, responsável pelas decisões metodológicas, validação das fontes, interpretação, integridade e aprovação final. IA e automações apoiam tarefas técnicas, mas não constituem segundo avaliador independente nem autor científico.

## 14. Situação dos resultados

A base longitudinal C5 foi coletada e validada estruturalmente. Uma primeira execução do GEE sobre dados reais estimou eSF mediano, eSF médio e os dois modelos eAP sem avisos de convergência. O modelo confirmatório será eSF mediano; eSF médio é sensibilidade; eAP é exploratório pela impossibilidade de separar os subtipos 70/76. A interpretação temporal permanece condicionada à investigação de reprocessamentos e versões metodológicas do SIAPS. Os dados de renda/população do IBGE abrangem 5.570 municípios. Boa Esperança do Norte é preservada nos dados C5 descritivos, sem covariáveis de 2022 imputadas, e será excluída apenas dos modelos de renda/população. Esta versão permanece um rascunho; ainda não foi congelada nem registrada prospectivamente.
