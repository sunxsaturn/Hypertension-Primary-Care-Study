# Registro de fontes de dados

Atualizado em 2026-12-08. Distingue disponibilidade documentada de dados ainda não obtidos.

| Fonte | Finalidade | Evidência de acesso/granularidade | Status | Próxima ação |
|---|---|---|---|---|
| SIAPS — painel público Cofinanciamento APS | Distribuição municipal de classificações C5 | Manual descreve consulta por quadrimestre, UF, município, conceito por indicador e exportação CSV/XLSX; contagens por classificação e tipo de equipe; considera equipes válidas | Exportação pública documentada | Obter arquivo real; validar cobertura e esquema; testar automatização |
| Nota Metodológica C5 | Definição do indicador | Página do Ministério da Saúde atualizada em 02/10/2026; define práticas, pontuação e classificações | Fonte oficial identificada | Arquivar PDF vigente e conferir o texto exato de cada regra |
| IBGE/SIDRA — tabela 10295 | Exposição socioeconômica municipal: rendimento domiciliar per capita mediano (13534) e médio (13431) | Metadados públicos indicam município N6 (5.570 localidades), 2022 e categorias totais de sexo, cor/raça e grupo de idade | Fonte candidata identificada; coleta automatizada pendente | Testar API SIDRA, confirmar cobertura e categorias; registrar JSON e hashes |
| IBGE/SIDRA — tabela 4709 | População residente municipal no Censo 2022 (variável 93) | API pública SIDRA, nível N6 | Coleta automatizada adicionada; execução pendente | Validar cobertura e manifesto |
| CNS — Resolução 674/2022 | Enquadramento ético | Art. 26, II e V | Texto oficial localizado | Manter procedimentos dentro das hipóteses |
| CONEP — Ofício Circular 12/2023 | Interpretação do art. 26 | Orienta a aplicação do artigo para procedimentos integralmente enquadrados | Documento oficial localizado | Citar a orientação oficial |

| IBGE/SIDRA — tabela 10295 | Rendimento domiciliar per capita médio e mediano (variáveis 13431 e 13534) | API pública SIDRA, 5.570 municípios, categorias totais | Coleta automatizada validada, 5.570 linhas e sem ausências nas duas variáveis | Preservar manifesto e avaliar precisão amostral |

## Links oficiais
1. Painel SIAPS: https://relatorioaps.saude.gov.br/
2. Manual SIAPS — Cofinanciamento APS: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/cofinanciamento/
3. Versão SIAPS 1.8: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-1-8/
4. SIDRA população municipal, tabela 4709: https://sidra.ibge.gov.br/tabela/4709
5. Nota Metodológica C5: https://www.gov.br/saude/pt-br/composicao/saps/publicacoes/fichas-tecnicas/equipe-de-atencao-primaria-e-saude-da-familia/nota-metodologica-c5-cuidado-da-pessoa-com-hipertensao/view
6. Censo 2022: https://www.ibge.gov.br/estatisticas/sociais/populacao/22827-censo-demografico-2022.html
7. Resolução CNS 674/2022: https://www.gov.br/conselho-nacional-de-saude/pt-br/atos-normativos/resolucoes/2022/resolucao-no-674.pdf
8. Ofício Circular 12/2023/CONEP: https://www.gov.br/conselho-nacional-de-saude/pt-br/camaras-tecnicas-e-comissoes/conep/legislacao/oficios-circulares/oficio-circular-no-12-de-27-de-julho-de-2023.pdf

## C5 — definições verificadas na nota vigente
- Quatro práticas, cada uma com 25 pontos.
- Consulta com médico/enfermeiro dentro dos últimos seis meses.
- Registro de aferição da pressão arterial dentro dos últimos seis meses.
- Registro de peso e altura dentro dos últimos doze meses, conforme regra operacional oficial.
- Duas visitas domiciliares ACS/TACS com intervalo mínimo de 30 dias dentro dos últimos doze meses.
- A prática de visita domiciliar não é condicionante de pontuação para eAP tipo 76.
- Classificações: Ótimo >75–100; Bom >50–75; Suficiente >25–50; Regular ≤25.
- Granularidade técnica: INE; o projeto usa somente agregados municipais exportados.
- Indicador reflete práticas registradas e é sensível à qualidade/atraso de registros; não é equivalente a controle pressórico individual.

## Outras notas documentadas
- O painel permite selecionar até três quadrimestres simultaneamente.
- Consulta até município, com exportação XLSX/CSV.
- Considera somente equipes válidas para o componente selecionado.
- Apresenta contagens por classificação, quadrimestre e tipo de equipe.
- A versão 1.8 (28/05/2026) implementou a visualização pública dos dados. A inclusão de numerador e denominador no arquivo do Componente Qualidade do módulo Transferência de Arquivos não deve ser confundida com o esquema do relatório público.
- Exportação manual está documentada; API pública estável para aquisição automatizada ainda não foi comprovada.


## Correção do indicador de renda

A tabela SIDRA 10301 (Gini, variável 13418) não apresenta nível municipal; seus níveis são Brasil, Grande Região e UF. Não será usada como variável municipal.

A exposição candidata passou a ser o rendimento domiciliar per capita mediano municipal (SIDRA 10295, variável 13534), com a variável de rendimento médio (13431) como complementar. São valores nominais de 2022 e estimativas do questionário da amostra; não representam desigualdade de renda. A API precisa ser testada antes de aceitar os arquivos.


## População municipal
A população residente de 2022 será obtida pela tabela SIDRA 4709, variável 93, no nível N6. A fonte é pública e agregada. Os códigos municipais serão ligados por IBGE de sete dígitos.


## SIAPS public C5 API
The public app bundle defines a quarterly evaluation method and a public dashboard filter route. A dedicated HTTP probe now tests the published public paths with C5 code 104 and homologated quadrimesters. It records response schema and safety diagnostics only; collection is not enabled until an aggregate municipal schema is confirmed.
