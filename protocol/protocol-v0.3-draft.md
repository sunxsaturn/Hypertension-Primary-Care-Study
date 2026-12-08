# Protocolo — versão 0.3 (rascunho condicionado à viabilidade)

- Data: 2026-12-08.
- Status: rascunho revisto após a confirmação de que o Gini da tabela 10301 não é municipal. Não congelado nem registrado prospectivamente.
- Autoria: um único autor humano.
- Desenho candidato: estudo ecológico longitudinal de painel municipal com dados públicos agregados.

## 1. Título provisório

**Rendimento domiciliar per capita e evolução do cuidado registrado à pessoa com hipertensão na Atenção Primária à Saúde no Brasil: estudo ecológico longitudinal com dados públicos do SIAPS, 2025–2026.**

## 2. Justificativa e lacuna

O indicador C5 do SIAPS classifica equipes de APS segundo práticas registradas no acompanhamento de pessoas com hipertensão. A Nota Metodológica C5 descreve quatro boas práticas de peso igual e avaliação quadrimestral.

Já existem páginas públicas que apresentam ranking municipal do C5 e uma tendência nacional descritiva. Portanto, o projeto não pretende produzir apenas mais um ranking ou repetir uma comparação transversal simples. A contribuição potencial será testar se o rendimento domiciliar per capita municipal se associa à distribuição e evolução das classificações das equipes ao longo dos quadrimestres disponíveis.

## 3. Pergunta principal

Entre municípios brasileiros, o rendimento domiciliar per capita mediano está associado à proporção de equipes classificadas como Ótimo no C5, e essa associação se modifica ao longo dos quadrimestres disponíveis entre 2025 e 2026?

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

Estudo ecológico longitudinal. Unidade de análise proposta: município × quadrimestre, com estratificação por tipo de equipe quando disponível.

A população de observações será formada por municípios com resultado C5 público agregado em cada quadrimestre elegível. Ausência de resultado não será codificada como zero.

## 6. Período candidato

Períodos candidatos:
- 2025 — 1º quadrimestre;
- 2025 — 2º quadrimestre;
- 2025 — 3º quadrimestre;
- 2026 — 1º quadrimestre;
- 2026 — 2º quadrimestre.

O período será confirmado na tela/exportação oficial antes do congelamento do protocolo.

## 7. Desfecho

### Primário
Proporção de equipes com classificação Ótimo no C5 entre todas as equipes classificadas no mesmo município, quadrimestre e tipo de equipe, quando disponível.

### Secundários
- contagem e proporção de equipes em cada classificação;
- proporção de equipes em Regular/Suficiente;
- distribuição das classificações por região e quadrimestre.

O desfecho é a classificação de desempenho das equipes baseada em boas práticas registradas. Não é prevalência de hipertensão, controle pressórico individual, adesão terapêutica ou evento cardiovascular.

## 8. Exposição principal

Rendimento nominal mensal domiciliar per capita **mediano**, municipal, Censo Demográfico 2022, SIDRA tabela 10295, variável 13534.

A exposição é medida em reais nominais de julho de 2022. A tabela 10295 também disponibiliza o rendimento médio (variável 13431), que poderá ser usado em análise complementar. A tabela distingue sexo, cor/raça e grupo de idade; a consulta deverá selecionar explicitamente as categorias “Total” dessas três classificações.

O rendimento provém do questionário da amostra do Censo 2022. Serão documentadas a cobertura municipal, valores ausentes e limitações de precisão. Não será interpretado como medida direta de desigualdade de renda.

## 9. Fontes

### SIAPS
Painel público do Cofinanciamento da APS — Avaliação. O manual descreve o componente “Qualidade – Conceito Obtido por Indicador”, consulta por quadrimestre, UF e município e exportação CSV/XLSX.

A aquisição C5 ainda não foi comprovada. A coleta permanece bloqueada até localizar a navegação correta e validar uma exportação pública agregada por município, quadrimestre, classificação e tipo de equipe, sem credenciais ou dados individualizados.

### IBGE/SIDRA
Tabela 10295, período 2022, variáveis 13431 (rendimento médio) e 13534 (rendimento mediano), com nível territorial N6 (município) e categorias totais de sexo, cor/raça e grupo de idade.

## 10. Plano analítico candidato

1. Validar contagens das quatro categorias C5, completude e chaves município/período/tipo de equipe.
2. Calcular a proporção municipal de equipes Ótimo e respectivos intervalos de confiança.
3. Descrever a distribuição e a evolução das classificações por quadrimestre.
4. Padronizar rendimento mediano em desvio-padrão para interpretação.
5. Modelo principal candidato: regressão binomial para contagem de equipes Ótimo em relação ao total de equipes classificadas, com rendimento mediano, quadrimestre e interação rendimento × quadrimestre.
6. Considerar dependência intra-município por GEE binomial ou modelo misto, conforme a estrutura, convergência e diagnósticos.
7. Separar eSF/eAP quando a informação estiver disponível; a prática de visita domiciliar não é condicionante para a eAP tipo 76.
8. Avaliar sobredispersão, ajuste, resíduos e influência. Se o modelo não for adequado, manter análise descritiva e usar alternativa pré-especificada.
9. Não fazer inferência causal.

## 11. Portões de viabilidade

- [ ] Abrir o painel público correto de Cofinanciamento sem acessar área restrita.
- [ ] Confirmar a tela “Qualidade – Conceito Obtido por Indicador”.
- [ ] Confirmar C5 e as quatro classificações.
- [ ] Confirmar município, quadrimestre, contagem e tipo de equipe.
- [ ] Confirmar comparabilidade dos quadrimestres.
- [ ] Obter exportação pública agregada de teste, URL, filtros, data/hora e SHA-256.
- [ ] Confirmar cobertura municipal e ausência de dados individuais.
- [ ] Coletar rendimento mediano e médio via API pública SIDRA, tabela 10295.
- [ ] Confirmar 5.570 municípios ou documentar cobertura/ausências.
- [ ] Completar busca bibliográfica de originalidade.
- [ ] Congelar o protocolo antes de qualquer análise de associação.

Se os dados C5 públicos não permitirem painel municipal comparável, o estudo será reformulado ou interrompido; não serão usados endpoints restritos ou individualizados.

## 12. Ética

O desenho pretende utilizar exclusivamente informações públicas e dados agregados, sem identificação individual. O enquadramento pretendido é o art. 26, incisos II e V, da Resolução CNS nº 674/2022, condicionado à manutenção integral desse escopo. Não será declarada aprovação ética nem dispensa definitiva antes da confirmação das características de todas as fontes e operações.

## 13. Autoria e IA

Um único autor humano, responsável pelas decisões metodológicas, validação das fontes, interpretação, integridade e aprovação final. IA e automações apoiam tarefas técnicas, mas não constituem segundo avaliador independente nem autor científico.

## 14. Situação dos resultados

Nenhum resultado analítico foi produzido. Esta versão é um plano condicionado à prova de viabilidade do C5 e da variável socioeconômica.
