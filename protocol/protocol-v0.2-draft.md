# Protocolo — versão 0.2 (rascunho condicionado à viabilidade)

- Data: 2026-12-08.
- Status: rascunho revisado após avaliação preliminar de originalidade; não congelado e não registrado prospectivamente.
- Autoria: um único autor humano.
- Desenho candidato: estudo ecológico longitudinal de painel municipal com dados públicos agregados.

## 1. Título provisório

**Desigualdade de renda e evolução do cuidado registrado à pessoa com hipertensão na Atenção Primária à Saúde no Brasil: estudo ecológico longitudinal com dados públicos do SIAPS, 2025–2026.**

## 2. Justificativa e lacuna

O indicador C5 do SIAPS classifica equipes de APS segundo práticas registradas no acompanhamento de pessoas com hipertensão. A Nota Metodológica C5 descreve quatro boas práticas de peso igual e avaliação quadrimestral.

Já existem páginas públicas que apresentam ranking municipal do C5 e uma tendência nacional descritiva. Portanto, o projeto não pretende produzir apenas mais um ranking ou repetir uma comparação transversal simples. A contribuição potencial será testar a associação entre desigualdade de renda municipal e a distribuição/evolução das classificações das equipes ao longo dos quadrimestres disponíveis.

## 3. Pergunta principal

Entre municípios brasileiros, a desigualdade de renda municipal está associada à proporção de equipes classificadas como Ótimo no C5, e essa associação se modifica ao longo dos quadrimestres disponíveis entre 2025 e 2026?

## 4. Objetivos

### Primário
Estimar a associação entre o Índice de Gini municipal do rendimento domiciliar per capita (Censo 2022) e a proporção de equipes classificadas como Ótimo no C5 ao longo dos quadrimestres, incluindo interação entre Gini e período.

### Secundários
1. Descrever a distribuição municipal de Regular, Suficiente, Bom e Ótimo por quadrimestre.
2. Estimar diferenças territoriais e regionais na proporção de equipes Ótimo.
3. Testar se a associação entre Gini e C5 varia entre quadrimestres.
4. Avaliar heterogeneidade por tipo de equipe (eSF/eAP), se a dimensão estiver disponível na exportação pública.
5. Explorar associações com população municipal e porte populacional, caso uma fonte oficial, versionada e compatível esteja disponível.

## 5. Desenho e unidade de análise

Estudo ecológico longitudinal. Unidade de análise proposta: município × quadrimestre, com estratificação por tipo de equipe quando disponível.

A população de observações será formada por municípios que tenham resultado C5 público agregado em cada quadrimestre elegível. Ausência de resultado não será codificada como zero.

## 6. Período candidato

Períodos inicialmente identificados na documentação pública:
- 2025 — 1º quadrimestre;
- 2025 — 2º quadrimestre;
- 2025 — 3º quadrimestre;
- 2026 — 1º quadrimestre;
- 2026 — 2º quadrimestre.

O período será confirmado na tela/exportação oficial antes do congelamento do protocolo.

## 7. Desfecho

### Primário
Proporção de equipes com classificação Ótimo no C5 entre todas as equipes classificadas no mesmo município, quadrimestre e tipo de equipe (quando disponível).

### Secundários
- contagem e proporção de equipes em cada classificação;
- proporção de equipes em Regular/Suficiente;
- distribuição do escore categorizado por região e quadrimestre.

O desfecho é a classificação de desempenho das equipes baseada em boas práticas registradas. Não é prevalência de hipertensão, controle da pressão arterial de indivíduos, adesão terapêutica ou evento cardiovascular.

## 8. Exposição principal

Índice de Gini da distribuição do rendimento domiciliar per capita mensal, municipal, Censo Demográfico 2022, tabela SIDRA 10301 (a confirmar na chamada da API oficial).

A divulgação do Censo 2022 Trabalho e Rendimento foi descrita pelo IBGE como resultado preliminar da amostra. A análise deverá registrar esse caráter preliminar, a cobertura municipal, valores ausentes e limitações de precisão. A exposição será tratada como medida contextual de 2022, não como variável anual atualizada.

## 9. Fontes

### SIAPS
Painel público do Cofinanciamento da APS — Avaliação. O manual descreve o componente “Qualidade – Conceito Obtido por Indicador”, consulta por quadrimestre, UF e município e exportação CSV/XLSX.

Ainda não foi demonstrado que a rota pública identificada entrega a página C5 correta. A inspeção automatizada identifica uma rota de componente no JavaScript público, mas a navegação direta redireciona para a Vigilância de Práticas Assistenciais. A coleta C5 permanece bloqueada até a navegação correta ser comprovada.

### IBGE/SIDRA
Tabela 10301, Censo 2022, Índice de Gini municipal. A tabela/variável e a disponibilidade de municípios deverão ser verificadas por API oficial e registradas antes da análise.

## 10. Plano analítico candidato

1. Validar as contagens das quatro categorias, completude e chaves de município/período/tipo de equipe.
2. Calcular a proporção municipal de equipes Ótimo e os respectivos intervalos de confiança.
3. Descrever a distribuição e sua evolução por quadrimestre.
4. Padronizar Gini em desvio-padrão para interpretação das associações.
5. Modelo principal candidato: regressão binomial para contagem de equipes Ótimo em relação ao total de equipes classificadas, com Gini, quadrimestre e interação Gini × quadrimestre.
6. Considerar dependência intra-município por GEE binomial ou modelo misto, conforme estrutura, convergência e diagnósticos.
7. Separar eSF e eAP quando a informação estiver disponível; a boa prática de visita domiciliar (D) não é condicionante para a eAP tipo 76.
8. Avaliar sobredispersão, ajuste, resíduos e influência. Se o modelo não for adequado, manter análise descritiva e usar alternativa pré-especificada.
9. Não fazer inferência causal.

## 11. Portão de viabilidade (obrigatório antes de congelar)

- [ ] Localizar e abrir o painel público de Cofinanciamento correto, sem acessar área restrita.
- [ ] Confirmar a tela “Qualidade – Conceito Obtido por Indicador”.
- [ ] Confirmar que C5 está disponível como indicador e que os quatro conceitos são exportados.
- [ ] Confirmar município, quadrimestre, contagem e tipo de equipe (ou documentar ausência).
- [ ] Confirmar comparabilidade metodológica dos cinco quadrimestres.
- [ ] Baixar um arquivo real agregado de teste; registrar URL, filtros, data/hora e hash.
- [ ] Confirmar cobertura municipal e ausência de dados individualizados.
- [ ] Consultar API SIDRA oficial para tabela 10301, variável e localidades.
- [ ] Verificar missingness/precisão do Gini municipal.
- [ ] Executar busca bibliográfica ampliada e busca de produtos de dados.
- [ ] Congelar protocolo e plano estatístico antes da análise de desfecho.

Se o acesso público não oferecer uma série municipal comparável, o estudo não seguirá com C5 como desfecho, e nenhum dado restrito/individualizado será utilizado para contornar a limitação.

## 12. Ética

O desenho pretende utilizar exclusivamente dados públicos e agregados, sem identificação individual. O enquadramento pretendido é o art. 26, incisos II e V, da Resolução CNS nº 674/2022, condicionado à manutenção integral desse escopo. Não será declarada aprovação ética nem alegada dispensa como fato antes da confirmação das características reais de todos os dados usados.

## 13. Autoria e IA

Um único autor humano, responsável por decisões metodológicas, validação das fontes, interpretação e aprovação final. IA e automações podem apoiar tarefas técnicas, mas não constituem segundo avaliador independente nem autor científico.

## 14. Situação dos resultados

Nenhum resultado analítico foi produzido. Esta versão é um plano de pesquisa condicionado à prova de viabilidade do C5 e do Gini municipal.
