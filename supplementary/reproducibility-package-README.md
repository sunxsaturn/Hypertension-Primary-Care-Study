# Material suplementar S1 — dados agregados e código de reprodução

**Estudo:** rendimento domiciliar per capita mediano municipal e classificação C5/SIAPS das equipes de Saúde da Família, Brasil, 2026Q2.

Este pacote foi preparado para apoiar a avaliação por pares. Contém exclusivamente estatísticas públicas agregadas, arquivos municipais do Censo 2022, manifestos de proveniência, código e resultados da análise transversal vigente. Não contém microdados, prontuários, nomes, identificadores individuais ou identificadores de equipes, nem histórico Git ou metadados de conta.

## Escopo e unidade analítica

A análise principal é um estudo ecológico transversal do retrato público C5/SIAPS de 2026Q2, com município como unidade analítica. A exposição é o rendimento domiciliar per capita mediano municipal do Censo 2022. O desfecho é a proporção municipal de equipes eSF classificadas como Ótimo no C5. Os modelos ajustam por macrorregião e logaritmo da população de 2022.

A análise principal usa regressão logística fracionária, peso igual por município e spline cúbico natural de quatro graus de liberdade para renda. A eAP é analisada separadamente e de modo exploratório. Os demais quadrimestres são descritos apenas; não se estima tendência longitudinal porque a comparabilidade temporal do C5/SIAPS não está estabelecida.

## Estrutura do pacote

- `data/raw/`: extratos públicos brutos do SIAPS e respostas públicas do IBGE/SIDRA.
- `data/processed/`: tabela municipal C5 normalizada e covariáveis municipais do Censo 2022.
- `data/metadata/`: URLs, filtros, datas de recuperação, contagens e hashes SHA-256.
- `scripts/analyze_c5.py`: pipeline de análise descritiva e transversal.
- `tests/test_analyze_c5.py`: testes da análise transversal vigente.
- `analysis/README.md`: definição de variáveis, especificações e limites de interpretação.
- `results/`: manifestos e resultados atuais de 2026Q2.
- `figures/`: figura descritiva gerada pelo código.

Arquivos e resultados de análises longitudinais supersedidas foram excluídos intencionalmente deste pacote.

## Reprodução

Requer Python 3.12 e as dependências descritas em `requirements-automation.txt`.

Na raiz deste pacote, execute:

```bash
python -m pip install -r requirements-automation.txt
python -m unittest discover -s tests -p "test_analyze_c5.py" -v
python scripts/analyze_c5.py
```

O pacote inclui 13 testes unitários específicos da análise transversal vigente. Eles podem ser executados com o comando acima. No pipeline completo do repositório de desenvolvimento, incluindo testes de coleta, validação e análise, foram aprovados 41 testes em 12/12/2026; esses testes adicionais não integram este pacote suplementar.

O script de análise confere os hashes dos 135 extratos SIAPS por UF e quadrimestre, além dos arquivos municipais IBGE, valida as quatro classes C5, as chaves municipais e os totais, e interrompe a execução caso a integridade dos dados não corresponda aos manifestos. As saídas são regeneradas em `results/` e `figures/`.

O manifesto `results/analysis-run-manifest.json` registra o ambiente de software, integridade das fontes, amostras, especificações, testes de Wald e limites de interpretação.

## Interpretação

O indicador C5 descreve práticas assistenciais registradas pelas equipes. Não mede pressão arterial controlada individualmente, prevalência de hipertensão, adesão terapêutica ou eventos cardiovasculares. A associação ecológica não demonstra causalidade nem permite inferências individuais. A spline foi selecionada após inspeção dos dados; as inferências são exploratórias.

O pacote contém dados agregados provenientes de fontes públicas. A publicação em repositório persistente com DOI deverá seguir o fluxo editorial e as orientações da revista após eventual aceite do manuscrito.
