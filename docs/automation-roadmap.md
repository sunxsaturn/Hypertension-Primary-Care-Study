# Plano de automação

GitHub é a única fonte de verdade. O pipeline executa semanalmente e sob demanda.

## Automação implementada

- [x] Workflow agendado semanalmente e acionável manualmente.
- [x] Inspeção automatizada do portal público SIAPS com Playwright.
- [x] Captura de metadados de rede, controles e estrutura da página; valores de query e corpos de requisição são redigidos.
- [x] Coletor para exportação agregada diretamente endereçável, restrito a HTTPS e hosts oficiais SIAPS.
- [x] Validação de formato CSV/XLSX, limite de tamanho, hash SHA-256 e manifesto de proveniência.
- [x] Commit automático de novos arquivos públicos agregados ao GitHub.
- [x] Artefato de diagnóstico do portal, armazenado no GitHub Actions.
- [x] Validação do repositório e proteção contra colunas de identificação individual.

## Limitação técnica ainda aberta

O manual oficial confirma que o painel permite gerar e baixar CSV/XLSX. Ainda não foi comprovado um endpoint público estável para exportação sem interação. Por isso:
- O workflow inspeciona automaticamente o portal semanalmente.
- O download direto só é habilitado após definir a variável não secreta de repositório `SIAPS_C5_EXPORT_URL` com uma URL pública, permanente e validada.
- Não será usado login, cookie, token, lista nominal ou rota de acesso restrito.
- A ausência da variável não cria dados fictícios; o pipeline registra que a coleta foi pulada.

A automação de browser ainda precisa ser validada pela saída real do probe e adaptada ao DOM/API público efetivamente encontrado.

## Próximos módulos após confirmação do esquema
1. Adaptador de ingestão para CSV/XLSX e validação das quatro categorias C5.
2. Vinculação automatizada ao IBGE.
3. Análise estatística e diagnósticos.
4. Geração de tabelas, figuras e relatórios.
5. Manuscrito PT-BR/EN gerado a partir de resultados versionados.
6. Auditoria automática de citações, números e consistência.
7. Geração do pacote de submissão.

## Portão de autoria

A execução técnica será automatizada. O único portão humano será a validação e aprovação científica final do autor; nenhuma IA ou workflow poderá aprovar conclusões em seu nome.


## Discovery log
Ver `docs/automation-discovery-log.md` para a navegação pública já inspecionada, rotas que foram rejeitadas por pertencerem à Vigilância de Práticas Assistenciais e os próximos passos para localizar o relatório público C5.


## Alteração de fonte socioeconômica — 2026-12-08
A tabela SIDRA 10301 não disponibiliza Gini municipal. O pipeline passa a coletar rendimento domiciliar per capita mediano (13534) e médio (13431), tabela 10295, com recorte total municipal. Essa variável não mede desigualdade; protocolo e interpretação foram ajustados.


## 2026-12-09 — API endpoint probe
- Added an HTTP-level probe for the public C5 quarterly evaluation endpoint found in the SIAPS JavaScript bundle.
- The probe uses only the public route, a homologated quadrimester and C5 indicator code 104.
- Its response is rejected for analytical use if it contains person-level or team-specific identifiers (including CNES/INE).
- This is diagnostic only; no C5 data will be stored or analyzed until the actual API response is confirmed to be aggregate and municipal.


## Pipeline scheduling and C5 probe
The scheduled workflow now runs the direct public C5 API probe before installing Playwright. Browser inspection remains a diagnostic fallback, with its own bounded installation step. Newer commits cancel obsolete pipeline runs to avoid a long-running portal probe blocking current validation and source collection.


## SIAPS C5 network reliability
A national request returned 42 MB for 2025Q1 but timed out at 90 seconds for 2025Q2. The collector now partitions the public request by UF (one quadrimester × one UF), uses bounded concurrency and HTTP retries, and stores only C5 aggregate rows in compressed raw extracts. A period is rejected if any UF request fails; successful empty responses are logged separately from failed/missing states.
