# Log de descoberta da automação SIAPS

Atualizado: 2026-12-08

Este arquivo preserva descobertas técnicas relevantes de forma versionada; artefatos temporários do GitHub Actions não são a fonte permanente de metodologia.

## Probe público — 2026-12-08

### O que foi confirmado

- A página pública de relatórios do e-Gestor responde sem autenticação.
- A seção SIAPS mostra dois links diferentes: Cofinanciamento da APS — Avaliação e Vigilância de Práticas Assistenciais.
- O link genérico para o SIAPS é `https://siaps.saude.gov.br/publico`.
- A interface do SIAPS carrega a aplicação pública e apresenta versão 2.2.
- A documentação oficial do módulo de Cofinanciamento descreve uma opção específica **Qualidade – Conceito Obtido por Indicador**, com filtros de quadrimestre, UF e município e exportação CSV/XLSX.
- O manual afirma que somente equipes válidas para o componente entram no cálculo e que os resultados podem sofrer reprocessamento.

### Limite identificado

Ao abrir diretamente `https://siaps.saude.gov.br/publico`, a aplicação redirecionou o navegador automatizado para:

`https://siaps.saude.gov.br/publico/praticas-assistenciais/atendimentos-individuais`

Nesse caminho, o navegador observou chamadas públicas de catálogos do módulo de Vigilância de Práticas Assistenciais. Essas chamadas **não são fonte do desfecho C5** e não foram coletadas nem usadas.

Foram observadas chamadas sem autenticação para `/api/public/praticas-assistenciais/catalogos/*`, mas elas fornecem catálogos do módulo de práticas assistenciais, não o relatório público de Cofinanciamento. Chamadas de informação de usuário/renovação de sessão retornaram 401; nenhuma autenticação foi tentada.

### Decisão de segurança metodológica

- Não usar endpoints de Vigilância como substituto do C5.
- Não usar rotas de acesso restrito, nem variáveis CNES/INE disponíveis no módulo restrito.
- Não inferir dados por endpoint não documentado.
- Não baixar arquivos até que a rota seja comprovadamente referente ao relatório público de Cofinanciamento e a exportação seja validada como agregada.
- Não criar registros artificiais, valores imputados ou dados simulados.

### Próximas ações automáticas

1. Inspecionar o menu público da aplicação SIAPS e os bundles JavaScript públicos para identificar a rota oficial do Cofinanciamento.
2. Confirmar que a tela acessível é **Qualidade – Conceito Obtido por Indicador**.
3. Selecionar apenas filtros públicos agregados: quadrimestre, UF e município.
4. Testar a exportação CSV/XLSX e validar estrutura, classificações C5 e contagens agregadas.
5. Persistir arquivo bruto, filtros, data/hora, URL, SHA-256 e manifesto no GitHub.
6. Somente então implementar o adaptador de ingestão e as análises.

## Execuções do GitHub Actions

- CI estrutural: concluído com sucesso no commit `141891b`.
- Probe público corrigido: workflow `48188348914` concluído com sucesso; artefato de diagnóstico criado e inspecionado.
- Probe ampliado de menu e bundle público: workflow `48188602245` iniciado no commit `5cc51cf`; seu resultado será registrado após a conclusão.

## Fontes oficiais

- Manual SIAPS, capítulo 6 — Cofinanciamento da APS — Avaliação: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/cofinanciamento/
- Manual SIAPS, capítulo de versão 2.2: https://sisaps.saude.gov.br/sistemas/siaps/docs/manual/release-2-0/
- Página pública do e-Gestor APS: https://relatorioaps.saude.gov.br/
