# Hypertension Primary Care Study

**Working title:** Municipal household income and SIAPS C5 hypertension-care team classifications in Brazilian primary health care: an ecological cross-sectional analysis of the 2026Q2 public snapshot.

This repository is the single source of truth for the study protocol, data provenance, code, analyses, outputs, manuscript, supplements, and submission materials.

## Research status

- **Design:** ecological municipal study. Five C5 quadrimesters are described separately; the income-association analysis is cross-sectional and exploratory at 2026Q2 because temporal comparability is not established.
- **Topic:** municipal distribution of SIAPS C5 team classifications (care of people with hypertension) in Brazilian primary health care.
- **Human authorship:** one human author. AI tools provide documented assistance and are not authors.
- **Ethics:** the protocol is restricted to public information and aggregate data that do not permit individual identification. The intended basis for exemption from CEP/CONEP review is Article 26, items II and V, of CNS Resolution 674/2022. This is design-dependent, not a blanket declaration; any use of individual-level, restricted, or identifiable data stops the workflow pending a new ethics assessment.
- **Automation:** data validation, reproducible processing, statistical code, tables, figures, and manuscript consistency checks will be automated where technically and scientifically appropriate. The sole author remains responsible for scientific decisions, source validation, interpretation, and the final manuscript.

## Important measurement boundary

The official C5 methodology calculates a team-level score from care practices documented for people with hypertension linked to the team. Each of four practices contributes 25 points, with a defined exception for the home-visit practice in eAP type 76. The public SIAPS co-financing dashboard exports aggregate counts of valid teams by C5 classification at municipal level, quadrimester, and team type.

This study therefore analyzes **the distribution of team classifications**, not people, hypertension prevalence, individual blood-pressure control, or clinical outcomes. The C5 classification is not a substitute for measured blood-pressure control. eSF and eAP results will be stratified; they will not be pooled without a defensible harmonization.

## Repository map

- protocol/ — protocol versions, eligibility rules, outcomes, statistical plan.
- docs/ — data-source register, C5 definition, ethics rationale, AI-use and governance records.
- data/raw/ — immutable source exports and source metadata; no individual-level data.
- data/processed/ — reproducibly derived aggregate datasets.
- scripts/ — ingestion, validation, processing, and reproducibility utilities.
- analysis/ — analysis specifications and statistical code.
- results/ — machine-generated tables and results, never hand-edited.
- figures/ — machine-generated figures.
- manuscript/pt-BR/ and manuscript/en/ — manuscript versions.
- supplementary/ — reporting checklists and supplementary files.
- .github/workflows/ — automated repository validation.

## Current phase

**Phase 2 — public aggregate acquisition complete; reproducible cross-sectional analysis in final validation.** Five C5 quadrimesters (2025Q1–2026Q2) were collected, covering all 27 UFs in every period. The normalized file contains 132,256 municipality × quadrimester × broad team type × classification rows; 135 state-period raw C5 extracts are preserved as gzip with provenance metadata and SHA-256 hashes. IBGE median/mean income and 2022 population covariates cover 5,570 Census municipalities. Because the official C5 methodology changed in June 2026 and 2026Q2 overlaps that change, the five periods are descriptive only; no longitudinal trend model is performed. The main association model is a municipality-weighted fractional logit for eSF in the public 2026Q2 snapshot. A denominator-weighted grouped-binomial model is reported separately as a team-level estimand sensitivity; eAP analyses are exploratory. Boa Esperança do Norte (created in 2025) remains in descriptive C5 results but has no imputed 2022 covariates and is excluded only from adjusted models. The protocol and manuscript remain drafts.

## Reproducibility principles

1. Never fabricate data, citations, results, or DOI.
2. Preserve raw public exports unchanged, with retrieval date, URL, filters, and file hashes.
3. Keep all transformation and analysis steps in version control.
4. Do not commit patient-level, nominal, restricted, or identifiable data.
5. Do not infer blood-pressure control from C5 classification.
6. Do not claim causality from an ecological observational design.
7. Document every AI-assisted contribution and verify factual claims against primary sources.
8. Do not declare the manuscript publication-ready while material data, methodological, or validation issues remain.

See protocol/protocol-v0.4-draft.md, docs/temporal-comparability-review.md, docs/c5-indicator-definition.md, docs/data-source-register.md, and docs/ethics-and-governance.md.


## Originality direction

A preliminary search identified public third-party C5 municipal rankings and descriptive time comparisons. A simple map/ranking or unadjusted national trend is therefore not the planned contribution. The revised question tests whether municipal median income is associated with the distribution of C5 team classifications in the published 2026Q2 snapshot. Earlier quadrimesters remain descriptive only because temporal comparability is not established. See docs/originality-assessment.md and protocol/protocol-v0.4-draft.md.
