#!/usr/bin/env python3
"""Join public IBGE municipal income and population aggregates by IBGE code."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import unicodedata
from datetime import datetime, timezone
from pathlib import Path

DATA_DIR = Path("data/processed")
META_DIR = Path("data/metadata")
INCOME_FILE = DATA_DIR / "ibge_municipal_household_income_2022.csv"
POPULATION_FILE = DATA_DIR / "ibge_municipal_population_2022.csv"
OUTPUT_FILE = DATA_DIR / "ibge_municipal_covariates_2022.csv"

UF_CODES = {
    "11": "RO", "12": "AC", "13": "AM", "14": "RR", "15": "PA", "16": "AP", "17": "TO",
    "21": "MA", "22": "PI", "23": "CE", "24": "RN", "25": "PB", "26": "PE", "27": "AL", "28": "SE", "29": "BA",
    "31": "MG", "32": "ES", "33": "RJ", "35": "SP",
    "41": "PR", "42": "SC", "43": "RS",
    "50": "MS", "51": "MT", "52": "GO", "53": "DF",
}
REGION_BY_UF = {
    **{uf: "Norte" for uf in ("RO", "AC", "AM", "RR", "PA", "AP", "TO")},
    **{uf: "Nordeste" for uf in ("MA", "PI", "CE", "RN", "PB", "PE", "AL", "SE", "BA")},
    **{uf: "Sudeste" for uf in ("MG", "ES", "RJ", "SP")},
    **{uf: "Sul" for uf in ("PR", "SC", "RS")},
    **{uf: "Centro-Oeste" for uf in ("MS", "MT", "GO", "DF")},
}


def _read_unique(path: Path, required: set[str]) -> dict[str, dict[str, str]]:
    if not path.is_file():
        raise FileNotFoundError(path)
    records: dict[str, dict[str, str]] = {}
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{path} is missing columns: {sorted(missing)}")
        for row in reader:
            code = row["municipality_ibge_code"].strip()
            if not re.fullmatch(r"\d{7}", code):
                raise ValueError(f"Invalid IBGE code in {path}: {code!r}")
            if code in records:
                raise ValueError(f"Duplicate IBGE code in {path}: {code}")
            records[code] = row
    return records


def _normalize_name(value: str) -> str:
    normalized = unicodedata.normalize("NFKD", value)
    normalized = "".join(c for c in normalized if not unicodedata.combining(c))
    normalized = re.sub(r"\s+", " ", normalized).strip().casefold()
    normalized = re.sub(r"\s-\s[A-Z]{2}$", "", normalized)
    return normalized


def merge_covariates(income_rows: dict[str, dict[str, str]], population_rows: dict[str, dict[str, str]]) -> list[dict[str, str]]:
    income_codes = set(income_rows)
    population_codes = set(population_rows)
    if income_codes != population_codes:
        raise ValueError(
            f"IBGE source coverage differs: income_only={len(income_codes-population_codes)}, "
            f"population_only={len(population_codes-income_codes)}"
        )

    merged: list[dict[str, str]] = []
    for code in sorted(income_codes):
        income = income_rows[code]
        population = population_rows[code]
        name_income = income["municipality_name"].strip()
        name_population = population["municipality_name"].strip()
        if _normalize_name(name_income) != _normalize_name(name_population):
            raise ValueError(f"Municipality name mismatch for IBGE code {code}: {name_income!r} vs {name_population!r}")

        uf = UF_CODES.get(code[:2])
        if uf is None:
            raise ValueError(f"IBGE code has an unknown UF prefix: {code}")
        region = REGION_BY_UF[uf]
        median = income["median_household_income_pc_2022_brl_nominal"].strip()
        mean = income["mean_household_income_pc_2022_brl_nominal"].strip()
        population = population["population_resident_2022"].strip()
        if median and float(median) < 0:
            raise ValueError(f"Negative median income for municipality {code}")
        if mean and float(mean) < 0:
            raise ValueError(f"Negative mean income for municipality {code}")
        if not population.isdigit() or int(population) <= 0:
            raise ValueError(f"Invalid population for municipality {code}")

        merged.append({
            "municipality_ibge_code": code,
            "municipality_name": name_income,
            "uf": uf,
            "region": region,
            "population_resident_2022": population,
            "median_household_income_pc_2022_brl_nominal": median,
            "mean_household_income_pc_2022_brl_nominal": mean,
        })
    return merged


def main() -> int:
    income_rows = _read_unique(INCOME_FILE, {
        "municipality_ibge_code", "municipality_name",
        "median_household_income_pc_2022_brl_nominal",
        "mean_household_income_pc_2022_brl_nominal",
    })
    population_rows = _read_unique(POPULATION_FILE, {
        "municipality_ibge_code", "municipality_name", "population_resident_2022",
    })
    rows = merge_covariates(income_rows, population_rows)
    if len(rows) < 5000:
        raise ValueError(f"Only {len(rows)} merged municipalities: expected nationwide coverage.")

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with OUTPUT_FILE.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    digest = hashlib.sha256(OUTPUT_FILE.read_bytes()).hexdigest()
    manifest = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "output_file": OUTPUT_FILE.name,
        "output_sha256": digest,
        "municipal_rows": len(rows),
        "source_files": [INCOME_FILE.name, POPULATION_FILE.name],
        "merge_key": "municipality_ibge_code",
        "uf_region_source": "first two digits of IBGE seven-digit municipality code",
        "note": "Median and mean per-capita income are nominal July 2022 and not inequality measures.",
    }
    META_DIR.mkdir(parents=True, exist_ok=True)
    (META_DIR / "ibge_municipal_covariates_2022.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps({"status": "merged", "municipal_rows": len(rows), "sha256": digest}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
