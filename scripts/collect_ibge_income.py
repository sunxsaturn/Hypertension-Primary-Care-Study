#!/usr/bin/env python3
"""Collect municipal median and mean per-capita household income from IBGE SIDRA.

Source: Censo 2022, SIDRA table 10295. The selected observations are the
municipal total across sex, race/colour and age classifications. Only public,
aggregate statistics are collected.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

TABLE_ID = "10295"
PERIOD = "2022"
VARIABLE_IDS = {"13431": "mean", "13534": "median"}
CLASSIFICATIONS = {
    "sex": "6794",
    "race_colour": "95251",
    "age_group": "95253",
}
BASE_URL = "https://apisidra.ibge.gov.br/values"
SOURCE_URL = (
    f"{BASE_URL}/t/{TABLE_ID}/n6/all/v/13431,13534/p/{PERIOD}"
    f"/c2/{CLASSIFICATIONS['sex']}"
    f"/c86/{CLASSIFICATIONS['race_colour']}"
    f"/c58/{CLASSIFICATIONS['age_group']}"
)
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
METADATA_DIR = Path("data/metadata")
TIMEOUT = (20, 180)
MAX_BYTES = 50 * 1024 * 1024


def request_sidra() -> tuple[list[dict[str, str]], bytes, str]:
    import requests

    response = requests.get(
        SOURCE_URL,
        headers={"User-Agent": "Hypertension-Primary-Care-Study/0.3 (public aggregate data)"},
        timeout=TIMEOUT,
    )
    if not response.ok:
        raise RuntimeError(
            f"SIDRA HTTP {response.status_code} for {response.url}: "
            f"{response.text[:1500]}"
        )
    if len(response.content) > MAX_BYTES:
        raise RuntimeError(f"SIDRA response exceeded {MAX_BYTES} bytes.")
    payload = response.json()
    if not isinstance(payload, list) or len(payload) < 2 or not isinstance(payload[0], dict):
        raise ValueError("Unexpected SIDRA JSON response; expected header and data rows.")
    return payload, response.content, hashlib.sha256(response.content).hexdigest()


def _header_key(header: dict[str, str], pattern: str) -> str:
    matches = [
        key for key, label in header.items()
        if re.search(pattern, str(label), flags=re.IGNORECASE)
    ]
    if len(matches) != 1:
        raise ValueError(
            f"Expected one SIDRA header field matching {pattern!r}; "
            f"found {matches}; header={header}"
        )
    return matches[0]


def parse_income_rows(payload: Any) -> tuple[dict[str, str], list[dict[str, str]]]:
    """Parse SIDRA /values output and retain only the total classifications."""
    if not isinstance(payload, list) or len(payload) < 2 or not isinstance(payload[0], dict):
        raise ValueError("SIDRA response must be a list containing a header and data rows.")

    header = payload[0]
    territorial_level_key = _header_key(header, r"Nível Territorial\s*\(Código\)")
    municipality_code_key = _header_key(header, r"Município\s*\(Código\)")
    municipality_name_key = _header_key(header, r"^Município$")
    variable_code_key = _header_key(header, r"Variável\s*\(Código\)")
    variable_name_key = _header_key(header, r"^Variável$")
    period_key = _header_key(header, r"^Ano\s*\(Código\)$")
    value_key = _header_key(header, r"^Valor$")
    sex_key = _header_key(header, r"^Sexo\s*\(Código\)$")
    race_key = _header_key(header, r"Cor ou raça\s*\(Código\)")
    age_key = _header_key(header, r"Grupo de idade\s*\(Código\)")

    observations: dict[str, dict[str, str]] = {}
    variable_labels: dict[str, str] = {}

    for line_number, row in enumerate(payload[1:], start=2):
        variable_id = str(row.get(variable_code_key, "")).strip()
        if variable_id not in VARIABLE_IDS:
            continue

        variable_label = str(row.get(variable_name_key, "")).strip()
        if "rendimento" not in variable_label.casefold():
            raise ValueError(f"Unexpected SIDRA variable label on line {line_number}: {variable_label!r}")
        variable_labels[variable_id] = variable_label

        if str(row.get(period_key, "")).strip() != PERIOD:
            raise ValueError(f"Unexpected SIDRA period on line {line_number}: {row.get(period_key)!r}")
        if str(row.get(territorial_level_key, "")).strip().upper() not in {"N6", "6"}:
            raise ValueError(f"Non-municipal territorial level on line {line_number}.")
        if str(row.get(sex_key, "")).strip() != CLASSIFICATIONS["sex"]:
            raise ValueError(f"Non-total sex classification on line {line_number}.")
        if str(row.get(race_key, "")).strip() != CLASSIFICATIONS["race_colour"]:
            raise ValueError(f"Non-total race/colour classification on line {line_number}.")
        if str(row.get(age_key, "")).strip() != CLASSIFICATIONS["age_group"]:
            raise ValueError(f"Non-total age-group classification on line {line_number}.")

        code = str(row.get(municipality_code_key, "")).strip()
        name = str(row.get(municipality_name_key, "")).strip()
        if not re.fullmatch(r"\d{7}", code):
            raise ValueError(f"Invalid IBGE municipality code on line {line_number}: {code!r}")
        if not name:
            raise ValueError(f"Missing municipality name for IBGE code {code}.")

        entry = observations.setdefault(code, {
            "municipality_ibge_code": code,
            "municipality_name": name,
            "median_household_income_pc_2022_brl_nominal": "",
            "mean_household_income_pc_2022_brl_nominal": "",
        })
        if entry["municipality_name"] != name:
            raise ValueError(f"Conflicting municipality names for code {code}.")

        field = (
            "median_household_income_pc_2022_brl_nominal"
            if variable_id == "13534"
            else "mean_household_income_pc_2022_brl_nominal"
        )
        if entry[field]:
            raise ValueError(f"Duplicate {VARIABLE_IDS[variable_id]} income value for municipality {code}.")

        raw_value = str(row.get(value_key, "")).strip()
        if raw_value in {"", "-", "...", "X", ".."}:
            entry[field] = ""
        else:
            try:
                numeric = float(raw_value.replace(",", "."))
            except ValueError as exc:
                raise ValueError(
                    f"Non-numeric {VARIABLE_IDS[variable_id]} income for municipality {code}: {raw_value!r}"
                ) from exc
            if not math.isfinite(numeric) or numeric < 0:
                raise ValueError(
                    f"Invalid {VARIABLE_IDS[variable_id]} income for municipality {code}: {numeric}"
                )
            entry[field] = f"{numeric:.2f}"

    if set(variable_labels) != set(VARIABLE_IDS):
        raise ValueError(
            f"SIDRA did not return both requested income variables; found {sorted(variable_labels)}."
        )
    if len(observations) < 5000:
        raise ValueError(
            f"Only {len(observations)} municipal records returned; expected nationwide N6 coverage."
        )

    rows = sorted(observations.values(), key=lambda x: x["municipality_ibge_code"])
    return variable_labels, rows


def main() -> int:
    retrieved_at = datetime.now(timezone.utc)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    METADATA_DIR.mkdir(parents=True, exist_ok=True)

    payload, raw_bytes, raw_hash = request_sidra()
    variable_labels, rows = parse_income_rows(payload)

    raw_path = RAW_DIR / f"ibge_sidra_{TABLE_ID}_income_{PERIOD}_{raw_hash[:12]}.json"
    raw_path.write_bytes(raw_bytes)

    processed_path = PROCESSED_DIR / f"ibge_municipal_household_income_{PERIOD}.csv"
    with processed_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    processed_hash = hashlib.sha256(processed_path.read_bytes()).hexdigest()

    median_non_missing = sum(bool(row["median_household_income_pc_2022_brl_nominal"]) for row in rows)
    mean_non_missing = sum(bool(row["mean_household_income_pc_2022_brl_nominal"]) for row in rows)
    manifest = {
        "source": "IBGE SIDRA — Censo Demográfico 2022, table 10295",
        "source_url": SOURCE_URL,
        "retrieved_at_utc": retrieved_at.isoformat(),
        "table_id": TABLE_ID,
        "period": PERIOD,
        "variables": VARIABLE_IDS,
        "variable_labels": variable_labels,
        "classification_totals": CLASSIFICATIONS,
        "geographic_level": "N6 / Município",
        "municipal_rows": len(rows),
        "median_non_missing": median_non_missing,
        "median_missing": len(rows) - median_non_missing,
        "mean_non_missing": mean_non_missing,
        "mean_missing": len(rows) - mean_non_missing,
        "raw_json_file": raw_path.name,
        "raw_json_sha256": raw_hash,
        "processed_csv_file": processed_path.name,
        "processed_csv_sha256": processed_hash,
        "data_scope": "public aggregate municipal statistics",
        "currency_reference": "nominal BRL, July 2022",
        "sampling_note": "Censo 2022 sample questionnaire; municipal estimates may have sampling error.",
    }
    manifest_path = METADATA_DIR / f"ibge_municipal_household_income_{PERIOD}.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(json.dumps({
        "status": "downloaded",
        "table_id": TABLE_ID,
        "period": PERIOD,
        "municipal_rows": len(rows),
        "median_non_missing": median_non_missing,
        "median_missing": len(rows) - median_non_missing,
        "mean_non_missing": mean_non_missing,
        "raw_sha256": raw_hash,
        "processed_sha256": processed_hash,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
