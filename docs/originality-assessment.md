# Avaliação preliminar de originalidade

Data da busca: 2026-12-08. Status: preliminar; não substitui busca bibliográfica sistemática nem garante originalidade.

## Achado que elimina a pergunta descritiva simples

Foram localizados painéis públicos de terceiros que já exibem ranking municipal do indicador C5 do SIAPS, com resultados por município e UF, contagens por classificação e dados do 2º quadrimestre de 2026. Um dos painéis também relata mudança descritiva da proporção de equipes em Ótimo entre o 1º quadrimestre de 2025 e o 2º quadrimestre de 2026.

Consequência: um artigo limitado a mapear os municípios com maior/menor C5, comparar apenas uma fotografia nacional de 2026 ou apresentar tendência nacional não ajustada entre quadrimestres seria pouco original e não será mantido como pergunta principal.

## Literatura relacionada localizada

### Rankings públicos do C5
- Saúde Brasil 360 / E-Gestão, página de ranking municipal C5, baseada em dados SIAPS e IBGE: https://egestao.esus.com.br/radar-aps/indicador/c5
- GestorGPT, página de análise e ranking municipal C5: https://gestorgpt.com.br/financiamento-aps/indicadores/hipertensao

Esses produtos são fontes de contexto e sinais de pesquisa prévia, não serão tratados como artigos científicos revisados por pares nem como fontes dos dados primários.

### Estudos científicos próximos, mas com desfecho diferente
- “Completeness of care provision and inequalities in care for people with hypertension, diabetes, and obesity: an analysis of the Brazilian National Basic Health Units Census.” O estudo utilizou o Censo Nacional das UBS de 2024 para avaliar a completude das ações de cuidado em UBS. Não é a mesma medida do C5 do SIAPS e não responde à pergunta longitudinal municipal proposta.

## Pergunta reformulada

Entre municípios brasileiros, a nível de rendimento domiciliar per capita municipal está associada à proporção de equipes classificadas como Ótimo no C5, e essa associação se modifica ao longo dos quadrimestres disponíveis entre 2025 e 2026?

A contribuição potencial será:
1. análise longitudinal municipal;
2. exposição socioeconômica municipal predefinida (rendimento domiciliar per capita mediano do Censo 2022);
3. interação entre rendimento domiciliar per capita e quadrimestre;
4. estratificação por tipo de equipe, se a exportação pública fornecer essa dimensão, dada a regra específica da eAP tipo 76.

## Condições para prosseguir

A pergunta somente será mantida se o SIAPS público disponibilizar contagens mutuamente exclusivas das classificações C5 por município e quadrimestre; a série incluir períodos comparáveis suficientes; a dimensão do tipo de equipe estiver disponível ou houver justificativa aceitável; a tabela municipal de Gini puder ser extraída por API oficial; e a busca bibliográfica ampliada não localizar estudo equivalente.

Se a extração C5 pública não permitir painel municipal, o estudo não seguirá com C5 como desfecho. Não serão utilizados endpoints individualizados/restritos para salvar o projeto.

## Limitações previstas

- O rendimento domiciliar per capita mediano municipal do Censo 2022 vem de resultados preliminares da amostra e poderá ter limitações de precisão e cobertura.
- O período de cinco quadrimestres é curto para inferência temporal de longo prazo.
- O C5 mede práticas registradas para pessoas hipertensas vinculadas a equipes; não mede diretamente pressão arterial controlada, adesão ou desfecho clínico.
- A análise ecológica não permite inferir associações individuais.
- Produtos de ranking podem ter usado regras de processamento diferentes; não serão tratados como validação independente do SIAPS.


## Correção de granularidade da exposição socioeconômica — 2026-12-08

A tabela SIDRA 10301 do Censo 2022, variável 13418, não oferece nível municipal: seus níveis territoriais publicados são Brasil, Grande Região e UF. Ela não pode sustentar uma exposição municipal de Gini.

O estudo não usará Gini municipal do Censo 2022. A exposição foi alterada para rendimento domiciliar per capita mediano municipal, tabela SIDRA 10295, variável 13534, com rendimento médio (13431) como medida complementar. Essa variável tem abrangência municipal N6 (5.570 localidades) e mede nível de rendimento, não desigualdade. A troca da exposição exige revisão do enquadramento bibliográfico e do protocolo antes de qualquer análise.
