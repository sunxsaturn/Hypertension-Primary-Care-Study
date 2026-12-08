# Plano de automação

GitHub é a única fonte de verdade: protocolo, metadados, dados agregados, scripts, análises, resultados e manuscritos serão versionados aqui.

## Fase 0 — viabilidade
- [x] Documentação do painel público SIAPS localizada.
- [x] Exportação pública CSV/XLSX documentada.
- [x] Definição e classificações C5 documentadas na nota metodológica.
- [ ] Obter arquivo C5 real para teste de esquema.
- [ ] Confirmar cobertura de municípios, quadrimestres e tipos.
- [ ] Confirmar método automatizado de exportação/API pública estável.
- [ ] Confirmar política de reprocessamento e histórico de versões.

## Fase 1 — protocolo
- [ ] Versionar a Nota Metodológica C5 vigente.
- [ ] Fixar período exato.
- [ ] Fixar tabelas e variáveis IBGE.
- [ ] Completar busca de originalidade, incluindo rankings e produtos públicos C5 existentes.
- [ ] Fixar análise estatística.
- [ ] Aprovação humana.
- [ ] Congelar com tag Git antes da análise principal.

## Fase 2 — ingestão
- [ ] Aquisição pública automatizada, se método estável e permitido.
- [ ] Preservar arquivos brutos.
- [ ] Registrar URL, filtros, data/hora, tamanho e SHA-256.
- [ ] Normalizar para o esquema agregado documentado.
- [ ] Validar chaves, categorias, contagens e cobertura.

## Fase 3 — análise
- [ ] Estatística descritiva e IC.
- [ ] Modelo binomial para contagens agregadas.
- [ ] Diagnósticos e sensibilidades.
- [ ] Mapas e figuras reproduzíveis.
- [ ] Tabelas geradas por código.

## Fase 4 — manuscrito
- [ ] Redação PT-BR baseada nos resultados versionados.
- [ ] Tradução/adaptação EN.
- [ ] Checklist STROBE.
- [ ] Verificação cruzada de referências, números, tabelas e figuras.
- [ ] Declarações de autoria, IA, financiamento e conflitos.
- [ ] Adequação à revista.

A automação não remove a responsabilidade científica do autor. O pipeline não publicará conclusões sem aprovação humana.
