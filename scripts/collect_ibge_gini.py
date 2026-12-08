#!/usr/bin/env python3
"""Collect the 2022 municipal household-income Gini from the official IBGE API."""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

TABLE_ID = "10301"
PERIOD = "2022"
BASE_URL = "https://servicodados.ibge.gov.br/api/v3/agregados"
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
METADATA_DIR = Path("data/metadata")
TIMEOUT = (20, 180)


def request_json(url: str) -> Any:
    response = requests.get(
        url,
        headers={"User-Agent": "Hypertension-Primary-Care-Study/0.2 (public aggregate data)"},
        timeout=TIMEOUT,
    )
    response.raise_for_status()
    return response.json()


def discover_gini_variable() -> dict[str, Any]:
    url = f"{BASE_URL}/{TABLE_ID}/periodos/{PERIOD}/variaveis?localidades=N6[all]"
    payload = request_json(url)
    if not isinstance(payload, list):
        raise ValueError(f"Unexpected IBGE metadata structure: {type(payload).__name__}")

    candidates = []
    for item in payload:
        label = str(item.get("variavel") or item.get("nome") or "")
        if "gini" in label.casefold():
            candidates.append(item)

    if len(candidates) != 1:
        labels = [
            {"id": x.get("id"), "variavel": x.get("variavel"), "nome": x.get("nome")}
            for x in candidates
        ]
        raise ValueError(
            f"Expected exactly one municipal Gini variable in table {TABLE_ID}; "
            f"found {len(candidates)}: {labels}"
        )

    candidate = candidates[0]
    variable_id = candidate.get("id") or candidate.get("idVariavel")
    if not variable_id:
        raise ValueError(f"IBGE metadata does not expose variable ID: {candidate}")
    return {
        "id": str(variable_id),
        "label": str(candidate.get("variavel") or candidate.get("nome") or "Gini"),
        "unit": candidate.get("unidade"),
        "metadata": candidate,
        "metadata_url": url,
    }


def extract_series(payload: Any, variable_id: str) -> list[dict[str, str]]:
    if not isinstance(payload, list) or not payload:
        raise ValueError("IBGE data endpoint returned an empty or unexpected payload.")

    variable_block = next(
        (x for x in payload if str(x.get("id")) == variable_id),
        payload[0] if len(payload) == 1 else None,
    )
    if not variable_block:
        raise ValueError(f"Could not identify variable {variable_id} in IBGE response.")

    rows: list[dict[str, str]] = []
    for result in variable_block.get("resultados", []):
        if result.get("classificacoes"):
            raise ValueError(
                "Unexpected classifications in municipal Gini table; "
                "inspect source metadata before changing this adapter."
            )
        for series in result.get("series", []):
            locality = series.get("localidade") or {}
            level = locality.get("nivel") or {}
            if str(level.get("id")) != "N6":
                continue
            code = str(locality.get("id") or "").strip()
            name = str(locality.get("nome") or "").strip()
            if not re.fullmatch(r"\d{7}", code):
                raise ValueError(f"Invalid IBGE municipality code: {code!r}")
            if not name:
                raise ValueError(f"Missing municipality name for {code}")

            value_map = series.get("serie") or {}
            raw = str(value_map.get(PERIOD, "")).strip()
            if raw in {"", "-", "...", "X"}:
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
        raise ValueError("No municipal N6 rows found in the IBGE response.")
    codes = [x["municipality_ibge_code"] for x in rows]
    if len(codes) != len(set(codes)):
        raise ValueError("Duplicate municipality codes in the IBGE response.")
    return sorted(rows, key=lambda x: x["municipality_ibge_code"])


def main() -> int:
    retrieved = datetime.now(timezone.utc)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    METADATA_DIR.mkdir(parents=True, exist_ok=True)

    variable = discover_gini_variable()
    data_url = (
        f"{BASE_URL}/{TABLE_ID}/periodos/{PERIOD}/variaveis/{variable['id']}"
        "?localidades=N6[all]"
    )
    payload = request_json(data_url)
    raw_bytes = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(raw_bytes).hexdigest()
    raw_path = RAW_DIR / f"ibge_sidra_{TABLE_ID}_gini_{PERIOD}_{digest[:12]}.json"
    raw_path.write_bytes(raw_bytes)

    rows = extract_series(payload, variable["id"])
    processed_path = PROCESSED_DIR / f"ibge_municipal_gini_{PERIOD}.csv"
    with processed_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

    csv_hash = hashlib.sha256(processed_path.read_bytes()).hexdigest()
    manifest = {
        "source": "IBGE SIDRA — Censo Demográfico 2022, table 10301",
        "source_url": data_url,
        "metadata_url": variable["metadata_url"],
        "table_id": TABLE_ID,
        "period": PERIOD,
        "variable_id": variable["id"],
        "variable_label": variable["label"],
        "unit": variable["unit"],
        "retrieved_at_utc": retrieved.isoformat(),
        "municipal_rows": len(rows),
        "non_missing_values": sum(bool(x["gini_household_income_pc_2022"]) for x in rows),
        "raw_json_file": raw_path.name,
        "raw_json_sha256": digest,
        "processed_csv_file": processed_path.name,
        "processed_csv_sha256": csv_hash,
        "geographic_level": "N6 / Município",
        "data_scope": "public aggregate municipal statistics",
        "preliminary_sample_results": True,
    }
    (METADATA_DIR / f"ibge_municipal_gini_{PERIOD}.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(json.dumps({
        "status": "downloaded",
        "table_id": TABLE_ID,
        "variable_id": variable["id"],
        "municipal_rows": len(rows),
        "non_missing_values": manifest["non_missing_values"],
        "raw_sha256": digest,
        "processed_sha256": csv_hash,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
