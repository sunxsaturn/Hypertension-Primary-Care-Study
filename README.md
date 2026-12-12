# Hypertension Primary Care Study

**Título adotado:** Rendimento domiciliar per capita mediano e classificação das equipes de Saúde da Família no cuidado à hipertensão: estudo ecológico transversal do indicador C5/SIAPS no Brasil, 2026.

Este repositório é a fonte única de verdade do protocolo, dados públicos, proveniência, código, análises, resultados, manuscrito e materiais de submissão.

## Situação em 12 de dezembro de 2026

- **Desenho vigente:** estudo ecológico transversal exploratório para 2026Q2; os demais períodos são descritos separadamente.
- **Desfecho:** distribuição das classificações de equipes no C5 do SIAPS; não mede pressão controlada individual, prevalência ou desfechos clínicos.
- **Dados C5:** cinco quadrimestres (2025Q1–2026Q2), 27/27 UFs respondentes em cada período, 135 arquivos públicos brutos comprimidos e 132.256 linhas normalizadas.
- **Validação estrutural:** 33.064 grupos município × quadrimestre × tipo; nenhuma chave duplicada; as quatro classificações estão presentes em cada grupo; contagens não negativas e inteiras.
- **Covariáveis IBGE:** renda mediana, renda média e população do Censo 2022, 5.570 municípios. Seis grupos C5 não possuem covariáveis censitárias porque se referem a município criado após o Censo; não há imputação.
- **Análise vigente:** fractional logit municipal com spline de renda mediana para eSF; eAP exploratória; análise linear e renda média como sensibilidades. A spline foi selecionada após inspeção dos dados.
- **Protocolo vigente:** versão 0.6, pós-coleta e pós-análise; não é pré-registro prospectivo. As análises inferenciais são exploratórias.
- **Autoria:** um único autor humano. IA é assistência técnica/editorial documentada, não autora nem segundo avaliador independente.

- **Manuscrito RESS v1.5:** revisão editorial concluída em 12/12/2026; 2.133 palavras no corpo (Introdução–Discussão), resumo de 196 palavras, 17 referências e três tabelas de resultados. A cópia DOCX cega está formatada e foi renderizada/inspecionada.
- **Pendências pré-submissão:** gerar e conferir o espelho anonimizado do repositório; inserir o endereço real no manuscrito; confirmar a análise ética institucional e as declarações CRediT/ICMJE; aprovação final pelo autor. O DOI do conjunto congelado será acrescentado após o depósito em repositório persistente, conforme o fluxo editorial aplicável.

## Limite de mensuração

O indicador C5 classifica equipes segundo práticas assistenciais registradas. Este estudo descreve essas classificações e sua associação ecológica com o contexto econômico municipal. Não permite inferir controle pressórico individual nem causalidade. eSF e eAP não serão combinadas indiscriminadamente.

## Estrutura

- protocol/ — versões do protocolo.
- docs/ — fontes, C5, ética, originalidade e governança de IA.
- data/raw/ — extratos públicos brutos, preservados e comprimidos.
- data/processed/ — bases agregadas e covariáveis municipais.
- data/metadata/ — manifestos, URLs, filtros, datas e SHA-256.
- scripts/ — coleta, normalização e validação.
- analysis/ — análise estatística reproduzível.
- results/ — tabelas, estimativas e relatórios gerados por código.
- figures/ — figuras geradas por código.
- manuscript/pt-BR/ e manuscript/en/ — manuscritos.
- supplementary/ — materiais suplementares.
- .github/workflows/ — validação e pipeline automatizado.

## Reprodução

Instale requirements-automation.txt e execute:

~~~bash
python -m unittest discover -s tests -v
python scripts/validate_project.py
python scripts/analyze_c5.py
~~~

O pipeline GitHub Actions executa a coleta pública, validação, análise e geração das saídas. Dados brutos são preservados; arquivos processados e resultados só são atualizados quando as etapas de validação passam.

## Regras de integridade

1. Nunca fabricar dados, citações, DOI, estimativas ou resultados.
2. Não adicionar dados pessoais, nominais, prontuários, microdados ou identificadores pessoais/de equipe.
3. Não converter ausência de observação em zero.
4. Não imputar covariáveis de 2022 para municípios inexistentes no Censo 2022.
5. Não interpretar classificação C5 como controle pressórico individual.
6. Não alegar causalidade em desenho ecológico.
7. Registrar alterações de método, fonte e código.
8. Não declarar o manuscrito pronto sem validação científica e aprovação do autor humano.

Manuscrito cego vigente para avaliação na RESS (v1.5): [manuscript/pt-BR/artigo-RESS-v1.5-submissao-cega.md](manuscript/pt-BR/artigo-RESS-v1.5-submissao-cega.md). Versão anterior integral: [artigo-completo-v1.1-para-revisao-autoral.md](manuscript/pt-BR/artigo-RESS-v1.5-submissao-cega.md). Tradução inglesa documental: [english-manuscript-v1.0-translation-review.md](manuscript/en/english-manuscript-v1.0-translation-review.md). A versão 0.3 e as versões 0.1/0.2 permanecem no histórico; a versão 0.1 longitudinal foi supersedida e não deve ser usada para submissão. O manuscrito 1.1 incorpora metadados informados, ausência de financiamento/conflitos e declarações provisórias. Nome bibliográfico registrado: Maurício Nascimento Giamassi. Ainda faltam confirmação das contribuições e do uso de IA, verificação das exigências éticas institucionais/editoriais, seleção da revista, tradução integral para inglês e aprovação final do autor. Protocolo vigente em protocol/protocol-v0.6-cross-sectional-draft.md. Consulte também docs/data-source-register.md, docs/originality-assessment.md, docs/ethics-and-governance.md e analysis/README.md.


**Limite temporal essencial:** todos os quadrimestres históricos foram recuperados em uma única extração em 09/12/2026. As notas de versão do SIAPS documentam correções de apresentação/cobertura; as diferenças entre períodos não devem ser interpretadas como melhora confirmada do cuidado.
