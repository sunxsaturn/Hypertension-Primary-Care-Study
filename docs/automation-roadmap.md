# Automação e governança do estudo

GitHub é a fonte única de verdade. O workflow executa semanalmente e sob demanda.

## Pipeline

1. Coleta pública IBGE/SIDRA de renda mediana/média e população.
2. Junção municipal por código IBGE de sete dígitos.
3. Coleta C5 no endpoint SIAPS público, particionada por quadrimestre e UF, com concorrência limitada e tentativas HTTP.
4. Aceitação de um período somente após resposta bem-sucedida das 27 UFs.
5. Retenção dos extratos C5 agregados, comprimidos, com manifesto e hashes SHA-256.
6. Validação de esquema, categorias, chaves, contagens e ausência de identificadores pessoais/de equipe.
7. Testes unitários, compilação e validação estrutural.
8. Análise transversal 2026Q2: fractional logit municipal com spline de renda mediana para eSF; eAP exploratória; sensibilidades lineares, renda média e binomial agrupado; sem inferência temporal.
9. Commit automático de dados públicos e resultados apenas após sucesso das etapas.

## Limites científicos e de segurança

- Apenas hosts/endpoints públicos oficiais; nenhuma credencial, cookie privilegiado ou área restrita.
- Proibidos prontuários, microdados, identificadores pessoais, CNES/INE e listas nominais.
- Falha de UF impede concluir o quadrimestre; ausência não é zero.
- Município sem covariável Censo 2022 permanece sem imputação.
- Saídas nunca são geradas a partir de dados simulados para publicação.
- IA não aprova decisões científicas nem é segundo avaliador independente.
- O único autor humano responde pela interpretação, integridade e aprovação final.

## Situação temporal e pré-registro

A coleta e a inspeção inicial dos dados ocorreram antes do protocolo v0.4. Portanto, a versão 0.4 não é pré-registro prospectivo. As análises inferenciais devem ser relatadas como exploratórias, e mudanças posteriores devem ser registradas. Automação reproduz procedimentos, mas não transforma o estudo em pré-registrado.

## Saídas geradas

- results/c5-distribution-by-period-and-team-type.csv
- results/c5-coverage-by-period-and-team-type.csv
- results/c5-income-spline-key-percentiles-2026Q2.csv
- results/c5-income-spline-marginal-predictions-2026Q2.csv
- results/cross-sectional-model-coefficients-2026Q2.csv
- results/analysis-run-manifest.json
- results/c5_cross_sectional_results.md
- figures/

A geração é integralmente por scripts. Interpretação científica, redação final e aprovação continuam sob responsabilidade do único autor humano.
