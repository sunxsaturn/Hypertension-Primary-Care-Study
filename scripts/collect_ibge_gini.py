#!/usr/bin/env python3
"""Collect municipal household-income Gini from the official IBGE Agregados API."""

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
VARIABLE_ID = "13418"
BASE_URL = "https://servicodados.ibge.gov.br/api/v3/agregados"
DATA_URL = f"{BASE_URL}/{TABLE_ID}/periodos/{PERIOD}/variaveis/{VARIABLE_ID}"
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
METADATA_DIR = Path("data/metadata")
TIMEOUT = (20, 180)
MAX_BYTES = 50 * 1024 * 1024


def request_json(url: str, params: dict[str, str] | None = None) -> tuple[Any, str]:
    import requests

    response = requests.get(
        url,
        params=params,
        headers={"User-Agent": "Hypertension-Primary-Care-Study/0.2 (public aggregate research)"},
        timeout=TIMEOUT,
    )
    if not response.ok:
        raise RuntimeError(
            f"IBGE API HTTP {response.status_code} for {response.url}: "
            f"{response.text[:1500]}"
        )
    if len(response.content) > MAX_BYTES:
        raise RuntimeError(f"IBGE response exceeded {MAX_BYTES} bytes.")
    payload = response.json()
    return payload, hashlib.sha256(response.content).hexdigest()


def parse_gini_rows(payload: Any) -> tuple[dict[str, str], list[dict[str, str]]]:
    """Parse the nested Agregados v3 response and validate municipal records."""
    if not isinstance(payload, list) or not payload:
        raise ValueError(f"Unexpected IBGE response type/size: {type(payload).__name__}")

    blocks = [x for x in payload if str(x.get("id", "")) == VARIABLE_ID]
    if len(blocks) != 1:
        raise ValueError(
            f"Expected one variable block with ID {VARIABLE_ID}; found {len(blocks)}."
        )
    block = blocks[0]
    label = str(block.get("variavel") or block.get("nome") or "").strip()
    if "gini" not in label.casefold():
        raise ValueError(f"Variable {VARIABLE_ID} is not labelled as Gini: {label!r}")

    rows: list[dict[str, str]] = []
    for result in block.get("resultados", []):
        classifications = result.get("classificacoes") or []
        if classifications:
            raise ValueError(
                "Unexpected classifications in municipal Gini response; "
                "the SIDRA table structure must be reviewed before collection."
            )
        for series in result.get("series", []):
            locality = series.get("localidade") or {}
            level = locality.get("nivel") or {}
            level_id = str(level.get("id", "")).upper()
            if level_id not in {"N6", "6"}:
                continue

            code = str(locality.get("id") or "").strip()
            name = str(locality.get("nome") or "").strip()
            if not re.fullmatch(r"\d{7}", code):
                raise ValueError(f"Invalid IBGE municipal code: {code!r}")
            if not name:
                raise ValueError(f"Missing municipality name for {code}")

            value_map = series.get("serie") or {}
            raw = str(value_map.get(PERIOD, "")).strip()
            if raw in {"", "-", "...", "X", ".."}:
                value = ""
            else:
                try:
                    numeric = float(raw.replace(",", "."))
                except ValueError as exc:
                    raise ValueError(f"Non-numeric Gini for {code}: {raw!r}") from exc
                if not 0 <= numeric <= 1:
                    raise ValueError(f"Gini outside [0,1] for {code}: {numeric}")
                value = f"{numeric:.8f}"

            rows.append({
                "municipality_ibge_code": code,
                "municipality_name": name,
                "gini_household_income_pc_2022": value,
            })

    if not rows:
        raise ValueError("No municipal N6 records found in IBGE Gini response.")
    codes = [row["municipality_ibge_code"] for row in rows]
    if len(codes) != len(set(codes)):
        raise ValueError("Duplicate municipality codes in IBGE Gini response.")

    metadata = {
        "table_id": TABLE_ID,
        "period": PERIOD,
        "variable_id": VARIABLE_ID,
        "variable_label": label,
        "unit": str(block.get("unidade") or ""),
        "geographic_level": "N6 / Município",
    }
    return metadata, sorted(rows, key=lambda x: x["municipality_ibge_code"])


def main() -> int:
    retrieved = datetime.now(timezone.utc)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    METADATA_DIR.mkdir(parents=True, exist_ok=True)

    payload, raw_hash = request_json(DATA_URL, params={"localidades": "N6[all]"})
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
        "source": "IBGE Agregados v3 — Censo Demográfico 2022, table 10301",
        "source_url": DATA_URL + "?localidades=N6%5Ball%5D",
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
        **metadata,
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
