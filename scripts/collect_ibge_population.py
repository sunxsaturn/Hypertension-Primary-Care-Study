#!/usr/bin/env python3
"""Collect 2022 Census resident population by municipality from IBGE SIDRA."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

TABLE_ID = "4709"
PERIOD = "2022"
VARIABLE_ID = "93"
BASE_URL = "https://apisidra.ibge.gov.br/values"
SOURCE_URL = f"{BASE_URL}/t/{TABLE_ID}/n6/all/v/{VARIABLE_ID}/p/{PERIOD}"
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
METADATA_DIR = Path("data/metadata")
TIMEOUT = (20, 180)
MAX_BYTES = 50 * 1024 * 1024


def request_sidra() -> tuple[Any, bytes, str]:
    import requests

    response = requests.get(
        SOURCE_URL,
        headers={"User-Agent": "Hypertension-Primary-Care-Study/0.4 (public aggregate data)"},
        timeout=TIMEOUT,
    )
    response.raise_for_status()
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


def parse_population_payload(payload: Any, min_municipal_rows: int = 0) -> list[dict[str, str]]:
    """Parse SIDRA N6 rows for the Censo 2022 resident population variable."""
    if not isinstance(payload, list) or len(payload) < 2 or not isinstance(payload[0], dict):
        raise ValueError("SIDRA response must contain a header and data rows.")

    header = payload[0]
    territorial_level_key = _header_key(header, r"Nível Territorial\s*\(Código\)")
    municipality_code_key = _header_key(header, r"Município\s*\(Código\)")
    municipality_name_key = _header_key(header, r"^Município$")
    variable_code_key = _header_key(header, r"Variável\s*\(Código\)")
    variable_name_key = _header_key(header, r"^Variável$")
    period_key = _header_key(header, r"^Ano\s*\(Código\)$")
    value_key = _header_key(header, r"^Valor$")

    observations: dict[str, dict[str, str]] = {}
    for line_number, row in enumerate(payload[1:], start=2):
        if str(row.get(variable_code_key, "")).strip() != VARIABLE_ID:
            continue
        variable_label = str(row.get(variable_name_key, "")).strip()
        if "população residente" not in variable_label.casefold():
            raise ValueError(f"Unexpected population variable label on line {line_number}: {variable_label!r}")
        if str(row.get(period_key, "")).strip() != PERIOD:
            raise ValueError(f"Unexpected SIDRA period on line {line_number}: {row.get(period_key)!r}")
        if str(row.get(territorial_level_key, "")).strip().upper() not in {"N6", "6"}:
            raise ValueError(f"Non-municipal territorial level on line {line_number}.")

        code = str(row.get(municipality_code_key, "")).strip()
        name = str(row.get(municipality_name_key, "")).strip()
        if not re.fullmatch(r"\d{7}", code):
            raise ValueError(f"Invalid IBGE code for municipality on line {line_number}: {code!r}")
        if not name:
            raise ValueError(f"Missing municipality name for IBGE code {code}.")
        if code in observations:
            raise ValueError(f"Duplicate population observation for municipality {code}.")

        raw_value = str(row.get(value_key, "")).strip()
        if raw_value in {"", "-", "...", "X", ".."}:
            raise ValueError(f"Missing 2022 population for municipality {code}.")
        normalized = raw_value.replace(".", "").replace(",", "").replace(" ", "")
        if not normalized.isdigit():
            raise ValueError(f"Non-integer population value for municipality {code}: {raw_value!r}")
        population = int(normalized)
        if population <= 0:
            raise ValueError(f"Non-positive population for municipality {code}: {population}")

        observations[code] = {
            "municipality_ibge_code": code,
            "municipality_name": name,
            "population_resident_2022": str(population),
        }

    rows = sorted(observations.values(), key=lambda x: x["municipality_ibge_code"])
    if min_municipal_rows and len(rows) < min_municipal_rows:
        raise ValueError(
            f"Only {len(rows)} municipal population rows returned; "
            f"expected at least {min_municipal_rows} for nationwide N6 coverage."
        )
    return rows


def main() -> int:
    retrieved_at = datetime.now(timezone.utc)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    METADATA_DIR.mkdir(parents=True, exist_ok=True)

    payload, raw_bytes, raw_hash = request_sidra()
    rows = parse_population_payload(payload, min_municipal_rows=5000)

    raw_path = RAW_DIR / f"ibge_sidra_{TABLE_ID}_population_{PERIOD}_{raw_hash[:12]}.json"
    raw_path.write_bytes(raw_bytes)
    processed_path = PROCESSED_DIR / f"ibge_municipal_population_{PERIOD}.csv"
    with processed_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    processed_hash = hashlib.sha256(processed_path.read_bytes()).hexdigest()

    population_values = [int(row["population_resident_2022"]) for row in rows]
    variable_code_key = _header_key(payload[0], r"Variável\\s*\\(Código\\)")
    variable_name_key = _header_key(payload[0], r"^Variável$")
    variable_label = next(
        (
            str(row.get(variable_name_key, "")).strip()
            for row in payload[1:]
            if str(row.get(variable_code_key, "")).strip() == VARIABLE_ID
        ),
        "",
    )
    if "população residente" not in variable_label.casefold():
        raise ValueError(f"Unexpected SIDRA population variable label: {variable_label!r}")
    manifest = {
        "source": "IBGE SIDRA — Censo Demográfico 2022, table 4709",
        "source_url": SOURCE_URL,
        "retrieved_at_utc": retrieved_at.isoformat(),
        "table_id": TABLE_ID,
        "period": PERIOD,
        "variable_id": VARIABLE_ID,
        "variable_label": str(payload[0].get("D2N", "População residente")),
        "geographic_level": "N6 / Município",
        "municipal_rows": len(rows),
        "population_sum": sum(population_values),
        "population_min": min(population_values),
        "population_max": max(population_values),
        "raw_json_file": raw_path.name,
        "raw_json_sha256": raw_hash,
        "processed_csv_file": processed_path.name,
        "processed_csv_sha256": processed_hash,
        "data_scope": "public aggregate municipal statistics",
        "census_reference": "Censo Demográfico 2022",
    }
    manifest_path = METADATA_DIR / f"ibge_municipal_population_{PERIOD}.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({
        "status": "downloaded",
        "table_id": TABLE_ID,
        "period": PERIOD,
        "municipal_rows": len(rows),
        "population_sum": sum(population_values),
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
