> **SUPERSEDIDO — NÃO UTILIZAR COMO PROTOCOLO VIGENTE.** A versão 0.5 especificava análise longitudinal GEE com interação por quadrimestre. Essa abordagem foi abandonada após revisão das mudanças metodológicas do C5 e do reprocessamento SIAPS 2.2. Consulte `protocol/protocol-v0.6-cross-sectional-draft.md`.

# Protocolo — versão 0.5 (pós-análise; rascunho exploratório)

- Data: 2026-12-09.
- Status: versão documental posterior à coleta e à análise inicial; não é pré-registro e não deve ser apresentada como protocolo prospectivamente congelado.
- Autoria: um único autor humano. IA é apoio técnico/editorial documentado, não autora nem segunda avaliadora independente.
- Desenho: estudo ecológico longitudinal com dados públicos agregados do SIAPS e covariáveis municipais do IBGE.

## 1. Pergunta e objetivo

Entre municípios brasileiros com registros disponíveis, o rendimento domiciliar per capita mediano do Censo 2022 está associado à proporção de equipes classificadas como Ótimo no C5 do SIAPS, e essa associação varia entre os quadrimestres disponíveis de 2025–2026?

Objetivo primário: estimar a associação ecológica ajustada e sua interação com quadrimestre, separadamente para eSF e eAP. Objetivo secundário: avaliar a sensibilidade ao uso do rendimento médio municipal.

## 2. Fontes e janela

SIAPS, endpoint público de avaliação quadrimestral, indicador 104 “Cuidado da Pessoa com Hipertensão”. Períodos: 2025Q1, 2025Q2, 2025Q3, 2026Q1 e 2026Q2. Extração retrospectiva única em 2026-12-09, com 27 UFs respondentes em cada período e 135 arquivos públicos brutos gzip.

Exposição principal: rendimento domiciliar per capita mediano, SIDRA 10295, variável 13534, Censo 2022, reais nominais de julho de 2022. Sensibilidade: rendimento médio (variável 13431). Covariável: população residente (SIDRA 4709, variável 93), transformada em log; macrorregião também incluída.

## 3. C5 e desfecho

O C5 considera quatro boas práticas, cada uma com 25 pontos: consulta com médico/enfermeiro; aferição de pressão arterial; registro de peso e altura; e visitas domiciliares por ACS/TACS. A visita domiciliar não é condicionante da pontuação para eAP tipo 76. Faixas: Ótimo (>75 a 100), Bom (>50 a 75), Suficiente (>25 a 50), Regular (≤25).

Desfecho: proporção de equipes Ótimo entre as equipes classificadas no mesmo município, quadrimestre e categoria de equipe disponibilizada (eSF/eAP). Ausência de registro não é zero. O rótulo eAP não discrimina subtipo, logo não se presumirá que todas as equipes eAP observadas sejam tipo 76.

## 4. Validação da base

A extração tem 132.256 linhas normalizadas, em 33.064 grupos município × quadrimestre × tipo, 5.570 municípios na união territorial e 135 extratos brutos. A validação estrutural não identificou chaves duplicadas, categorias ausentes ou contagens negativas/não inteiras. Seis grupos (Boa Esperança do Norte, MT, município criado após o Censo 2022) não possuem covariáveis de renda/população e foram excluídos apenas dos modelos ajustados.

## 5. Plano analítico efetivamente executado

GEE binomial da proporção agregada de equipes Ótimo, ponderada pelo número total de equipes classificadas, município como cluster, correlação de trabalho exchangeable e erros-padrão robustos. Preditores: renda padronizada, quadrimestre categórico, interação renda × quadrimestre, macrorregião e log da população de 2022. Modelos separados para eSF e eAP. Estimativas expressas como OR por 1 DP maior de renda e IC95%. Teste de Wald conjunto para a interação. Rendimento médio como análise de sensibilidade.

Os modelos de renda mediana e média convergiram. Os valores de p por quadrimestre não foram ajustados por multiplicidade. As análises inferenciais foram realizadas após coleta e inspeção descritiva e são exploratórias, não confirmatórias.

## 6. Comparabilidade da série e alterações do SIAPS

A análise utiliza uma única extração retrospectiva realizada em 2026-12-09 para todos os períodos. O C5 foi incorporado ao SIAPS na versão 1.3 (25/11/2025). As versões 1.7 (19/03/2026) e 2.0.2 (02/09/2026) documentam correções relativas à apresentação de dados do C5 e à apresentação pública das equipes avaliadas. Essas notas não demonstram necessariamente alteração dos critérios ou resultados subjacentes, mas impedem assumir estabilidade perfeita da apresentação/cobertura histórica.

Não existem snapshots históricos independentes no estudo para quantificar eventuais reprocessamentos. Portanto, a variação entre quadrimestres é descrita como diferença observada na extração retrospectiva e não como melhora temporal real, efeito de política ou mudança causal.

## 7. Resultados inferenciais e interpretação

Modelo principal (rendimento mediano):
- eSF: OR por 1 DP (IC95%) 2025Q1 0,899 (0,750–1,079); 2025Q2 0,871 (0,743–1,022); 2025Q3 0,756 (0,648–0,883); 2026Q1 0,698 (0,592–0,822); 2026Q2 0,699 (0,594–0,822). Interação χ²(4)=71,50; p<0,001.
- eAP: 2025Q1 1,046 (0,736–1,488); 2025Q2 1,311 (0,992–1,733); 2025Q3 1,208 (0,923–1,580); 2026Q1 1,299 (0,968–1,742); 2026Q2 1,279 (0,955–1,713). Interação χ²(4)=20,80; p<0,001.

Sensibilidade com rendimento médio:
- eSF: as estimativas específicas por período não reproduziram a associação inversa observada no modelo principal.
- eAP: associações positivas modestas surgiram em alguns períodos; devem ser tratadas como exploratórias.
  
A discrepância entre as medidas de renda é limitação inferencial relevante. Não se selecionará a especificação mais favorável. Não serão feitas afirmações causais, individuais ou de controle pressórico individual a partir da classificação C5.

## 8. Ética e autoria

O estudo permanece restrito a informações públicas e agregadas, sem recrutamento, contato, intervenção, prontuários, microdados ou identificadores pessoais/de equipe. O possível enquadramento no art. 26, II e V, da Resolução CNS nº 674/2022 depende da manutenção integral dessas condições e não constitui aprovação ou parecer formal CEP/CONEP. Qualquer alteração na natureza dos dados ou procedimentos exige reavaliação.

O único autor humano responde pela validação, interpretação e aprovação final. IA pode auxiliar código e edição, sem autoria ou papel de avaliadora independente.

## 9. Critérios para conclusão editorial

Antes de submeter, devem ser concluídos: (1) diagnósticos de sensibilidade da relação renda-desfecho, incluindo forma funcional e observações influentes; (2) revisão do pressuposto de comparabilidade dos períodos; (3) verificação manual das notas metodológicas e referências; (4) revisão do enquadramento ético conforme a instituição e a revista; (5) preenchimento de financiamento e conflitos de interesse; (6) aprovação final do único autor. Nenhum resultado, DOI ou referência poderá ser inventado.
