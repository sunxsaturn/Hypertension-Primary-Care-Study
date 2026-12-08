# Hypertension Primary Care Study

**Working title:** Geographic inequalities in the performance of longitudinal hypertension care in Brazilian primary health care: an ecological study using public SIAPS data.

This repository is the single source of truth for the study protocol, data provenance, code, analyses, outputs, manuscript, supplements, and submission materials.

## Research status

- **Design:** ecological study using publicly available, aggregate municipal data.
- **Topic:** performance in the SIAPS C5 indicator (care of people with hypertension) in Brazilian primary health care.
- **Human authorship:** one human author. AI tools provide documented assistance and are not authors.
- **Ethics:** the protocol is restricted to public information and aggregate data that do not permit individual identification. The intended basis for exemption from CEP/CONEP review is Article 26, items II and V, of CNS Resolution 674/2022. This is a design-dependent determination, not a blanket declaration; any change involving individual-level or restricted data stops the workflow pending a new ethics assessment.
- **Automation:** data validation, reproducible processing, statistical code, tables, figures, and manuscript consistency checks will be automated where technically and scientifically appropriate. The sole author remains responsible for decisions, source validation, interpretation, and the final manuscript.

## Important measurement boundary

The public SIAPS co-financing dashboard reports aggregate counts of valid teams by indicator classification at municipal level and by quadrimester. It does **not** provide patient-level blood-pressure control, individual clinical records, or necessarily the underlying individual-team observations in its public export. Therefore, this study will describe **team performance on the C5 indicator**, not hypertension prevalence, blood-pressure control, or individual patient outcomes.

Teams will be stratified by type where the official dashboard permits it. C5 scoring rules differ for eSF and eAP teams; these groups will not be pooled without an explicit, justified harmonization.

## Repository map

- protocol/ — protocol versions, eligibility rules, outcomes, statistical plan.
- docs/ — data-source register, ethics rationale, AI-use and governance records.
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

**Phase 0 — data feasibility and protocol development.** No results have been analyzed. The protocol is a draft and must not be represented as prospectively registered or finalized. The first technical gate is to verify that the public SIAPS CSV/XLSX export can be acquired reproducibly and contains the fields needed for municipality, quadrimester, team type, C5 classification, and team counts.

## Reproducibility principles

1. Never fabricate data, citations, results, or DOI.
2. Preserve raw public exports unchanged, with retrieval date, URL, filters, and file hashes.
3. Keep all transformation and analysis steps in version control.
4. Do not commit patient-level, nominal, restricted, or identifiable data.
5. Do not infer blood-pressure control from C5 classification.
6. Do not claim causality from an ecological observational design.
7. Document every AI-assisted contribution and verify factual claims against primary sources.
8. Do not declare the manuscript publication-ready while material data, methodological, or validation issues remain.

See the protocol draft at protocol/protocol-v0.1.md, the source register at docs/data-source-register.md, and the ethics rationale at docs/ethics-and-governance.md.
