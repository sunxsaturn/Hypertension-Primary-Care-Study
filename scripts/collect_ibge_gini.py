#!/usr/bin/env python3
"""Collect the municipal household-income Gini from the public IBGE SIDRA API.

The response is aggregate municipality-level Censo 2022 data. The script
identifies the Gini variable from SIDRA's own header, validates geography and
values, preserves the raw JSON, and writes a provenance manifest with hashes.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


TABLE_ID = "10301"
PERIOD = "2022"
VARIABLE = "13418"
BASE_URL = "https://apisidra.ibge.gov.br/values"
SOURCE_URL = f"{BASE_URL}/t/{TABLE_ID}/n6/all/v/{VARIABLE}/p/{PERIOD}"
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
METADATA_DIR = Path("data/metadata")
TIMEOUT = (20, 180)
MAX_BYTES = 50 * 1024 * 1024


def request_sidra() -> tuple[list[dict[str, str]], str]:
    import requests

    response = requests.get(
        SOURCE_URL,
        headers={"User-Agent": "Hypertension-Primary-Care-Study/0.2 (public aggregate research)"},
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    data = response.content
    if len(data) > MAX_BYTES:
        raise ValueError(f"SIDRA response exceeded {MAX_BYTES} bytes.")
    payload = response.json()
    if not isinstance(payload, list) or len(payload) < 2:
        raise ValueError("SIDRA returned an empty response or header-only table.")
    if not isinstance(payload[0], dict):
        raise ValueError("SIDRA response header is not an object.")
    return payload, hashlib.sha256(data).hexdigest()


def _header_key(header: dict[str, str], label_pattern: str) -> str:
    matches = [
        key for key, label in header.items()
        if re.search(label_pattern, str(label), flags=re.IGNORECASE)
    ]
    if len(matches) != 1:
        raise ValueError(
            f"Expected one SIDRA header column matching {label_pattern!r}; "
            f"found {matches}. Header={header}"
        )
    return matches[0]


def parse_gini_rows(payload: list[dict[str, str]]) -> tuple[dict[str, str], list[dict[str, str]]]:
    """Parse a real SIDRA /values response using its descriptive header row."""
    if len(payload) < 2:
        raise ValueError("SIDRA response has no data rows.")
    header = payload[0]
    code_key = _header_key(header, r"Município\s*\(Código\)")
    name_key = _header_key(header, r"Município$|Município\s*$")
    variable_code_key = _header_key(header, r"Variável\s*\(Código\)")
    variable_name_key = _header_key(header, r"Variável$")
    value_key = _header_key(header, r"^Valor$")
    level_key = _header_key(header, r"Nível Territorial\s*\(Código\)")

    gini_codes: set[str] = set()
    for row in payload[1:]:
        variable_name = str(row.get(variable_name_key, "")).strip()
        if "gini" in variable_name.casefold():
            gini_codes.add(str(row.get(variable_code_key, "")).strip())

    if len(gini_codes) != 1 or not next(iter(gini_codes), ""):
        raise ValueError(
            "Expected exactly one Gini variable in SIDRA table "
            f"{TABLE_ID}; found variable IDs: {sorted(gini_codes)}"
        )
    gini_id = next(iter(gini_codes))
    if gini_id != VARIABLE:
        raise ValueError(f"SIDRA returned Gini variable {gini_id}, expected {VARIABLE}.")
    gini_label = next(
        str(row.get(variable_name_key, "")).strip()
        for row in payload[1:]
        if str(row.get(variable_code_key, "")).strip() == gini_id
    )

    rows: list[dict[str, str]] = []
    for line_number, row in enumerate(payload[1:], start=2):
        if str(row.get(variable_code_key, "")).strip() != gini_id:
            continue
        if str(row.get(level_key, "")).strip() != "6":
            raise ValueError(
                f"SIDRA returned non-municipal territorial level on line {line_number}: "
                f"{row.get(level_key)!r}"
            )

        municipality_code = str(row.get(code_key, "")).strip()
        municipality_name = str(row.get(name_key, "")).strip()
        if not re.fullmatch(r"\d{7}", municipality_code):
            raise ValueError(f"Invalid IBGE municipality code on line {line_number}: {municipality_code!r}")
        if not municipality_name:
            raise ValueError(f"Missing municipality name for {municipality_code}")

        raw_value = str(row.get(value_key, "")).strip()
        if raw_value in {"", "-", "...", "X", ".."}:
            gini = ""
        else:
            try:
                numeric = float(raw_value.replace(",", "."))
            except ValueError as exc:
                raise ValueError(
                    f"Non-numeric Gini for municipality {municipality_code}: {raw_value!r}"
                ) from exc
            if not 0 <= numeric <= 1:
                raise ValueError(
                    f"Gini outside [0,1] for municipality {municipality_code}: {numeric}"
                )
            gini = f"{numeric:.8f}"

        rows.append({
            "municipality_ibge_code": municipality_code,
            "municipality_name": municipality_name,
            "gini_household_income_pc_2022": gini,
        })

    if not rows:
        raise ValueError("No municipal Gini rows were parsed from the SIDRA response.")
    codes = [row["municipality_ibge_code"] for row in rows]
    if len(codes) != len(set(codes)):
        raise ValueError("Duplicate municipality codes in the SIDRA Gini response.")

    metadata = {
        "table_id": TABLE_ID,
        "period": PERIOD,
        "variable_id": gini_id,
        "variable_label": gini_label,
        "geographic_level": "N6 / Município",
    }
    return metadata, sorted(rows, key=lambda x: x["municipality_ibge_code"])


def main() -> int:
    retrieved = datetime.now(timezone.utc)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    METADATA_DIR.mkdir(parents=True, exist_ok=True)

    payload, raw_hash = request_sidra()
    metadata, rows = parse_gini_rows(payload)
    raw_bytes = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    raw_path = RAW_DIR / f"ibge_sidra_{TABLE_ID}_gini_{PERIOD}_{raw_hash[:12]}.json"
    raw_path.write_bytes(raw_bytes)

    processed_path = PROCESSED_DIR / f"ibge_municipal_gini_{PERIOD}.csv"
    with processed_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    csv_hash = hashlib.sha256(processed_path.read_bytes()).hexdigest()

    manifest = {
        "source": "IBGE SIDRA Direct API — Census 2022, table 10301",
        "source_url": SOURCE_URL,
        "retrieved_at_utc": retrieved.isoformat(),
        **metadata,
        "municipal_rows": len(rows),
        "non_missing_values": sum(bool(row["gini_household_income_pc_2022"]) for row in rows),
        "missing_values": sum(not bool(row["gini_household_income_pc_2022"]) for row in rows),
        "raw_json_file": raw_path.name,
        "raw_json_sha256": raw_hash,
        "processed_csv_file": processed_path.name,
        "processed_csv_sha256": csv_hash,
        "data_scope": "public aggregate municipal statistics",
        "preliminary_sample_results": True,
    }
    manifest_path = METADATA_DIR / f"ibge_municipal_gini_{PERIOD}.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(json.dumps({
        "status": "downloaded",
        "table_id": TABLE_ID,
        "period": PERIOD,
        "variable_id": metadata["variable_id"],
        "variable_label": metadata["variable_label"],
        "municipal_rows": len(rows),
        "non_missing_values": manifest["non_missing_values"],
        "missing_values": manifest["missing_values"],
        "raw_sha256": raw_hash,
        "processed_sha256": csv_hash,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
