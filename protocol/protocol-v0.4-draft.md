# Protocolo — versão 0.4 (rascunho para análise transversal)

**Data:** 2026-12-09  
**Status:** rascunho metodológico, não registrado prospectivamente; a análise foi executada em caráter exploratório e requer revisão final do autor antes de qualquer submissão.  
**Autoria:** um autor humano.  
**Desenho:** estudo ecológico transversal com dados públicos agregados do SIAPS, referência principal 2026Q2; quadrimestres anteriores serão descritos, sem inferência temporal.

## 1. Título provisório

**Rendimento domiciliar per capita e classificação de equipes no cuidado à pessoa com hipertensão na Atenção Primária à Saúde brasileira: estudo ecológico transversal com dados públicos do SIAPS, 2026Q2.**

## 2. Justificativa e posicionamento

O C5 do Sistema de Informação para a Atenção Primária à Saúde (SIAPS) classifica equipes segundo práticas registradas no cuidado a pessoas com hipertensão vinculadas às equipes. A classificação é calculada no nível de equipe e disponibilizada publicamente em contagens agregadas por município, quadrimestre e tipo amplo de equipe.

A relação entre contexto socioeconômico e desempenho da APS já foi estudada, inclusive longitudinalmente no PMAQ (Kovacs et al., 2021). Também existem estudos sobre indicadores de hipertensão no Previne Brasil/SISAB, completude do cuidado em UBS e painéis públicos que apresentam rankings e tendências descritivas do C5. Portanto, a contribuição não é afirmar novidade genérica para a associação renda–desempenho, nem repetir rankings municipais. O foco é avaliar a associação ecológica entre rendimento domiciliar per capita municipal e a proporção de equipes eSF classificadas como Ótimo no C5/SIAPS para o retrato público de 2026Q2.

A avaliação bibliográfica exploratória está registrada em `docs/originality-assessment.md`. Ela não equivale a uma revisão sistemática e não garante originalidade.

## 3. Pergunta principal

Entre municípios brasileiros com covariáveis disponíveis no Censo 2022, o rendimento domiciliar per capita mediano municipal está associado à proporção de equipes de Saúde da Família (eSF) classificadas como Ótimo no indicador C5 do SIAPS no quadrimestre 2026Q2?

## 4. Objetivos

### Primário
Estimar a associação ecológica entre rendimento domiciliar per capita mediano municipal de 2022 e proporção de equipes eSF classificadas como Ótimo no C5 no período 2026Q2.

### Secundários
1. Descrever a distribuição municipal das quatro classificações C5 (Regular, Suficiente, Bom e Ótimo) para eSF e eAP no 2026Q2.
2. Descrever a distribuição agregada por quadrimestre em 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2, sem testar tendência ou atribuir diferenças a melhora real do cuidado.
3. Avaliar rendimento médio per capita como sensibilidade do modelo eSF.
4. Descrever modelos de eAP como exploratórios, reconhecendo que o agregado público não separa eAP tipos 70 e 76.
5. Comparar o estimando municipal (peso igual por município) com uma análise binomial agrupada ponderada pelo número de equipes, como sensibilidade de estimando.

## 5. Desenho e unidade de análise

Estudo observacional ecológico transversal, com unidade de análise município. O recorte inferencial principal é 2026Q2. Os quadrimestres anteriores são utilizados apenas para estatística descritiva da classificação disponível na extração.

A unidade de informação pública original é município × quadrimestre × tipo amplo de equipe (eSF/eAP), contendo quatro contagens de equipe por classificação. Não se analisam pessoas, registros individuais, prontuários ou identificadores de equipe.

## 6. Fontes e coleta

### SIAPS — C5
Fonte: módulo público Cofinanciamento da APS — Avaliação, indicador C5, código 104, “Cuidado da Pessoa com Hipertensão”. Endpoint público agregado:
`POST https://apisiaps.saude.gov.br/api/public/componente/indicador-quadrimestre/filtro`.

A coleta nacional foi concluída para 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2. Todas as 27 UFs responderam em cada período. O banco normalizado contém 132.256 linhas (quatro classificações por observação município × período × tipo amplo de equipe), com 135 respostas brutas de C5 filtradas e comprimidas, manifesto e SHA-256. A cobertura municipal com C5 variou de 5.567 a 5.570 municípios por período. Ausência de município em um período não é tratada como zero.

### IBGE — renda
SIDRA tabela 10295, Censo 2022: rendimento domiciliar per capita mediano (variável 13534, exposição principal) e médio (variável 13431, sensibilidade), com categorias totais de sexo, cor/raça e idade. A coleta tem 5.570 municípios, sem valores ausentes nas duas variáveis. Valores nominais de julho de 2022; medem nível de rendimento, não desigualdade.

### IBGE — população
SIDRA tabela 4709, variável 93, população residente do Censo 2022. A população será usada para caracterizar porte municipal e como covariável contextual, não como denominador do C5 nem como estimativa para 2026.

### Município criado após o Censo
Boa Esperança do Norte (MT; código IBGE 5101837), criado em 2025, consta na base C5 atual, mas não tinha observação municipal independente no Censo 2022. Suas contagens de C5 são mantidas nas descrições, mas não se imputam renda/população de outro município. Essa localidade fica fora dos modelos que exigem covariáveis de 2022. O número de municípios do modelo eSF é, portanto, 5.543.

## 7. Desfecho

Proporção municipal de equipes eSF classificadas como Ótimo em 2026Q2 entre todas as equipes eSF classificadas no município: Ótimo/(Ótimo + Bom + Suficiente + Regular). As quatro categorias são fornecidas em contagens agregadas, com chaves validadas e contagens inteiras não negativas.

O C5 deriva de práticas registradas para pessoas com hipertensão vinculadas à equipe. O desfecho deste estudo, porém, é a distribuição de classificações de equipes. Não é prevalência de hipertensão, proporção de indivíduos com pressão controlada, adesão terapêutica ou desfecho cardiovascular.

## 8. Exposição e covariáveis

- **Exposição principal:** rendimento domiciliar per capita mediano municipal (SIDRA 10295, variável 13534), padronizado em desvios-padrão.
- **Sensibilidade:** rendimento médio per capita municipal (variável 13431), padronizado.
- **Ajustes contextuais:** macrorregião e logaritmo da população residente municipal de 2022 (SIDRA 4709, variável 93).

O modelo é ecológico; não permite inferir associação individual. A população de 2022 não representa a população estimada de 2026.

## 9. Plano estatístico

### Modelo inferencial primário — eSF
Fractional logit (GLM binomial para resposta fracionária), com uma observação por município e peso igual por município. Resposta: proporção de eSF Ótimo em 2026Q2. Exposição: rendimento mediano padronizado. Ajustes: macrorregião e log(população 2022).

A associação com rendimento é modelada por spline cúbica natural com quatro graus de liberdade, para permitir uma forma não linear. O teste global conjunto dos termos de renda avalia a associação da spline; o teste de desvio de linearidade compara a representação linear com a flexível. As predições marginais ajustadas serão apresentadas em percentis da distribuição municipal de renda.

**Nota sobre seleção da forma funcional:** a spline foi escolhida após inspeção de ajuste e teste de não linearidade nesta análise exploratória; não foi hipótese pré-registrada. O resultado será explicitamente descrito como exploratório e necessita confirmação externa.

### Covariância e inferência
Covariância sandwich HC0, solicitada explicitamente, com fator de escala n/(n-1), conforme documentação do GLM no statsmodels 0.15.0. HC1/HC2/HC3 não são implementados para GLM nessa versão e podem ser convertidos silenciosamente em HC0. Resultados serão relatados com IC95%.

### Sensibilidades e análises exploratórias
- eSF fractional logit linear com rendimento mediano e, em sensibilidade, rendimento médio.
- GLM binomial agrupado com sucessos = equipes Ótimo e fracassos = demais classificações. Essa análise pondera implicitamente municípios pelo número de equipes e representa estimando diferente do modelo com peso igual por município.
- eAP fractional logit e binomial agrupado são exploratórios, pois a variável pública não separa eAP tipos 70 e 76, para os quais a regra de visita domiciliar difere.
- Os quadrimestres 2025Q1–2026Q2 são apenas descritos. Não serão estimadas associações renda × tempo nem tendências inferenciais.

### Diagnósticos
Serão avaliados matriz de desenho de posto completo, convergência, erros-padrão positivos e finitos, influência, intervalos de confiança e dispersão de Pearson. Dispersão de Pearson acima de 1,5 será sinalizada como possível sobredispersão e limita a interpretação do modelo binomial agrupado. Ausências não serão imputadas como zero.

## 10. Comparabilidade temporal e versão da regra C5

A série dos cinco quadrimestres foi recuperada numa única extração em dezembro de 2026, mas isso não garante comparabilidade histórica. O histórico oficial registra reprocessamento de indicadores de janeiro a outubro de 2025 na versão 1.4 (30/12/2025) e reprocessamentos/correções na versão 2.2 (23/11/2026), sem especificar publicamente se o C5 histórico foi recalculado. A nota C5 assinada em junho de 2026 alterou a elegibilidade profissional específica para registro de aferição da pressão arterial: o detalhamento atual deixa de listar CBO 5151-05 nessa prática e inclui o grupo 3222, que abrange TACS (CBO 3222-55); CBO 5151-05 permanece em outras práticas, como antropometria e visita domiciliar.

Como 2026Q2 abrange maio–agosto de 2026 e atravessa a atualização de junho, a fonte pública agregada não permite separar observações pré/pós-regra. Assim, o resultado é uma associação transversal com a classificação disponível na extração 2026Q2 em dezembro de 2026. As diferenças entre quadrimestres anteriores serão apenas descritivas e não serão interpretadas como melhora real do cuidado.

## 11. Ética, autoria e IA

O estudo utiliza somente relatórios públicos agregados e variáveis territoriais do IBGE, sem recrutamento, intervenção, prontuários, microdados pessoais ou identificadores de pessoas/unidades. O enquadramento pretendido é o art. 26, incisos II e V, da Resolução CNS 674/2022, condicionado à manutenção desse escopo. Isto não é aprovação formal de CEP/CONEP nem decisão emitida por Comitê; exigências institucionais/editoriais serão conferidas separadamente.

O artigo terá um único autor humano, responsável pelas decisões científicas, validação, interpretação e aprovação. IA pode apoiar programação e revisão, mas não será autora nem segundo avaliador independente. O uso de IA será declarado conforme a política da revista.

## 12. Limitações centrais

1. Desenho ecológico transversal; não permite inferência individual ou causal.
2. C5 é uma classificação baseada em práticas documentadas de equipe, não controle pressórico individual.
3. A agregação pública eAP não separa os subtipos 70 e 76.
4. Renda e população são do Censo 2022; Boa Esperança do Norte foi criada em 2025 e não tem covariáveis separadas de 2022.
5. O C5 pode ter sido reprocessado e a regra de elegibilidade profissional mudou em junho de 2026; a extração transversal 2026Q2 não separa os períodos internos à janela.
6. A forma spline foi escolhida a partir dos dados e requer confirmação independente.

## 13. Situação do manuscrito

A coleta pública e validação estrutural estão concluídas. A análise estatística foi executada de modo reproduzível na branch `research/final-c5-article`; os resultados e figuras serão preservados em `results/` e `figures/`. O protocolo continua rascunho, ainda não congelado nem registrado prospectivamente. O manuscrito não deve ser considerado pronto para submissão até revisão humana final, validação da interpretação, conferência de referências e adaptação às instruções da revista.
