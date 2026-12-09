#!/usr/bin/env python3
"""Validate repository structure and normalized aggregate C5 data."""

from __future__ import annotations
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md",
    "protocol/protocol-v0.4-draft.md",
    "protocol/protocol-v0.6-cross-sectional-draft.md",
    "analysis/analyze_c5_income.py",
    "scripts/analyze_c5.py",
    "tests/test_c5_analysis.py",
    "tests/test_analyze_c5.py",
    "protocol/protocol-v0.1.md",
    "docs/data-source-register.md",
    "docs/temporal-comparability-review.md",
    "docs/ethics-and-governance.md",
    "docs/ai-use-policy.md",
    "docs/automation-roadmap.md",
    "data/README.md",
    "analysis/README.md",
    "manuscript/pt-BR/README.md",
    "manuscript/pt-BR/artigo-completo-v0.2-transversal-rascunho.md",
    "manuscript/en/README.md",
    "supplementary/README.md",
    "docs/c5-indicator-definition.md",
    "scripts/probe_siaps_portal.py",
    "scripts/collect_siaps_export.py",
    "scripts/collect_ibge_income.py",
    "scripts/collect_ibge_population.py",
    "scripts/probe_siaps_c5_api.py",
    "scripts/collect_siaps_c5.py",
    "tests/test_collect_siaps_c5.py",
    "scripts/prepare_ibge_covariates.py",
    "docs/originality-assessment.md",
    "docs/ibge-data-source.md",
    "protocol/protocol-v0.2-draft.md",
    "tests/test_project_validation.py",
    "tests/test_ibge_income.py",
    "tests/test_ibge_population.py",
    "tests/test_ibge_covariates.py",
    "requirements-automation.txt",
    ".github/workflows/automated-research-pipeline.yml",
]
DATA_FILE = ROOT / "data/processed/c5_municipio_quadrimestre.csv"
REQUIRED_COLUMNS = {
    "municipality_ibge_code", "municipality_name", "uf", "region",
    "quadrimester", "team_type", "classification", "team_count",
}
ALLOWED_CLASSIFICATIONS = {"Regular", "Suficiente", "Bom", "Ótimo"}
FORBIDDEN_COLUMNS = {
    "cpf", "cns", "patient_id", "person_id", "patient_name",
    "person_name", "full_name", "date_of_birth", "medical_record",
    "prontuario", "citizen_id",
}
KEY_COLUMNS = ("municipality_ibge_code", "quadrimester", "team_type", "classification")


def validate_layout() -> list[str]:
    return [f"Required file is missing: {p}" for p in REQUIRED_FILES if not (ROOT / p).is_file()]


def validate_data(path: Path) -> list[str]:
    if not path.exists():
        print("DATA CHECK: skipped (normalized dataset not added yet).")
        return []
    errors: list[str] = []
    seen: set[tuple[str, ...]] = set()
    with path.open("r", encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        columns = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - columns
        if missing:
            return [f"Missing required columns: {sorted(missing)}"]
        forbidden = {c.lower() for c in columns} & FORBIDDEN_COLUMNS
        if forbidden:
            errors.append(f"Forbidden person-level columns: {sorted(forbidden)}")
        for line, row in enumerate(reader, start=2):
            code = (row.get("municipality_ibge_code") or "").strip()
            if len(code) != 7 or not code.isdigit():
                errors.append(f"Line {line}: municipality_ibge_code must be 7 digits.")
            if (row.get("classification") or "").strip() not in ALLOWED_CLASSIFICATIONS:
                errors.append(f"Line {line}: invalid classification.")
            try:
                count = int((row.get("team_count") or "").strip())
                if count < 0:
                    raise ValueError
            except ValueError:
                errors.append(f"Line {line}: team_count must be a non-negative integer.")
            for col in ("municipality_name", "uf", "region", "quadrimester", "team_type"):
                if not (row.get(col) or "").strip():
                    errors.append(f"Line {line}: {col} cannot be empty.")
            key = tuple((row.get(col) or "").strip() for col in KEY_COLUMNS)
            if key in seen:
                errors.append(f"Line {line}: duplicate aggregate key {key}.")
            seen.add(key)

    # Every municipality × quadrimester × team type must contain all four
    # official categories. Zeros are explicit; missing rows are not imputed.
    if not errors:
        category_groups: dict[tuple[str, str, str], set[str]] = {}
        with path.open("r", encoding="utf-8-sig", newline="") as stream:
            reader = csv.DictReader(stream)
            for row in reader:
                group_key = (
                    (row.get("municipality_ibge_code") or "").strip(),
                    (row.get("quadrimester") or "").strip(),
                    (row.get("team_type") or "").strip(),
                )
                category_groups.setdefault(group_key, set()).add(
                    (row.get("classification") or "").strip()
                )
        expected_categories = {"Regular", "Suficiente", "Bom", "Ótimo"}
        incomplete = [
            key for key, categories in category_groups.items()
            if categories != expected_categories
        ]
        if incomplete:
            errors.append(
                f"Aggregate groups do not contain all four C5 classifications: {incomplete[:10]}"
            )

    if not errors:
        print(f"DATA CHECK: passed ({len(seen)} aggregate rows).")
    return errors


def main() -> int:
    errors = validate_layout() + validate_data(DATA_FILE)
    python_files = list((ROOT / "scripts").glob("*.py")) + list((ROOT / "analysis").glob("*.py"))
    for script in python_files:
        try:
            compile(script.read_text(encoding="utf-8"), str(script), "exec")
        except SyntaxError as exc:
            errors.append(f"Python syntax error in {script.relative_to(ROOT)}: {exc}")
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print("PROJECT CHECK: passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
