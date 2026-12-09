#!/usr/bin/env python3
"""Collect public, aggregate SIAPS C5 municipal classifications by quadrimester.

Uses the public consolidated quarterly assessment endpoint only. No authentication,
cookies, nominal lists, CNES/INE values, or person-level records are requested.
SIAPS six-digit municipal codes are mapped to official seven-digit IBGE codes
using the project's public IBGE 2022 municipal covariate table.
"""

from __future__ import annotations

import csv
import gzip
import hashlib
import json
import re
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


API_BASE = "https://apisiaps.saude.gov.br/api/public"
FILTER_ENDPOINT = f"{API_BASE}/componente/indicador-quadrimestre/filtro"
COMPETENCIES_ENDPOINT = f"{API_BASE}/filtros/competencias"
PUBLIC_SCREEN = "https://siaps.saude.gov.br/publico/painel-avaliacao-quadrimestre"
C5_CODE = 104
C5_LABEL = "Cuidado da Pessoa com Hipertensão"
TARGET_QUADRIMESTERS = ("2025Q1", "2025Q2", "2025Q3", "2026Q1", "2026Q2")
TIMEOUT = (15, 75)
MAX_WORKERS = 6
MAX_RESPONSE_BYTES = 100 * 1024 * 1024
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
METADATA_DIR = Path("data/metadata")
IBGE_COVARIATES = PROCESSED_DIR / "ibge_municipal_covariates_2022.csv"
OUTPUT_FILE = PROCESSED_DIR / "c5_municipio_quadrimestre.csv"
MANIFEST_FILE = METADATA_DIR / "siaps_c5_manifest.json"

CLASSIFICATION_FIELDS = (
    ("Ótimo", "qtdClassificacaoOtimo"),
    ("Bom", "qtdClassificacaoBom"),
    ("Suficiente", "qtdClassificacaoSuficiente"),
    ("Regular", "qtdClassificacaoRegular"),
)
FORBIDDEN_KEY = re.compile(
    r"cpf|cns|patient|pessoa|paciente|nomePaciente|nascimento|prontuario|"
    r"coCnes|cnes|coEquipe|ineEquipe|(^|[._])ine($|[._])|"
    r"personId|patientId|userId|usuarioId|nomeUsuario",
    re.IGNORECASE,
)
USER_AGENT = "Hypertension-Primary-Care-Study/0.5 (public aggregate research)"

# Boa Esperança do Norte was created in 2025 and is in the current IBGE
# municipal register, but was not a separate municipality in the 2022 Census.
# Retain it in C5 descriptive data without assigning another municipality's
# 2022 income or population to it.
POST_CENSUS_MUNICIPALITIES = {
    "510183": {
        "municipality_ibge_code": "5101837",
        "municipality_name": "Boa Esperança do Norte - MT",
        "uf": "MT",
        "region": "Centro-Oeste",
        "post_2022_municipality": "true",
    },
}


class SourceValidationError(RuntimeError):
    """Raised when SIAPS data cannot safely be used as public aggregate data."""


def normalize_text(value: str) -> str:
    text = unicodedata.normalize("NFKD", value or "")
    text = "".join(char for char in text if not unicodedata.combining(char))
    return re.sub(r"\s+", " ", text).strip().casefold()


def request_json(
    session: Any,
    url: str,
    *,
    body: dict[str, Any] | None = None,
) -> tuple[Any, Any]:
    import requests

    if body is None:
        response = session.get(url, timeout=TIMEOUT, allow_redirects=True)
    else:
        response = session.post(url, json=body, timeout=TIMEOUT, allow_redirects=True)
    response.raise_for_status()
    if len(response.content) > MAX_RESPONSE_BYTES:
        raise SourceValidationError(
            f"SIAPS response exceeded the {MAX_RESPONSE_BYTES}-byte safety limit."
        )
    try:
        return response, response.json()
    except ValueError as exc:
        raise SourceValidationError(
            f"SIAPS returned a non-JSON payload for {url}: {response.text[:500]!r}"
        ) from exc


def find_forbidden_fields(value: Any, path: str = "") -> list[str]:
    findings: list[str] = []
    if isinstance(value, dict):
        for key, child in value.items():
            current = f"{path}.{key}" if path else str(key)
            if FORBIDDEN_KEY.search(str(key)) and child not in (None, "", [], {}):
                findings.append(current)
            findings.extend(find_forbidden_fields(child, current))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            findings.extend(find_forbidden_fields(child, f"{path}[{index}]"))
    return findings


def discover_homologated_quadrimesters(
    session: requests.Session,
) -> tuple[list[str], dict[str, Any]]:
    response, payload = request_json(session, COMPETENCIES_ENDPOINT)
    if not isinstance(payload, list):
        raise SourceValidationError("SIAPS quadrimester catalogue must be a JSON list.")

    available: set[str] = set()
    catalogue_preview: list[dict[str, Any]] = []
    for item in payload:
        if not isinstance(item, dict):
            continue
        code = str(item.get("nuCompetencia") or "").strip()
        is_quadrimester = item.get("quadrimestre")
        if isinstance(is_quadrimester, str):
            is_quadrimester = is_quadrimester.strip().casefold() in {"true", "1", "sim"}
        if is_quadrimester is True and re.fullmatch(r"20\d{2}Q[1-3]", code):
            available.add(code)
        if code in TARGET_QUADRIMESTERS:
            catalogue_preview.append({
                "nuCompetencia": code,
                "competencia": item.get("competencia"),
                "quadrimestre": is_quadrimester,
            })

    missing = [period for period in TARGET_QUADRIMESTERS if period not in available]
    if missing:
        raise SourceValidationError(
            "Pre-specified SIAPS quadrimesters are not all homologated/available: "
            + ", ".join(missing)
        )
    return list(TARGET_QUADRIMESTERS), {
        "catalogue_url": COMPETENCIES_ENDPOINT,
        "http_status": response.status_code,
        "catalogue_rows": len(payload),
        "target_periods": catalogue_preview,
        "available_target_periods": sorted(available.intersection(TARGET_QUADRIMESTERS)),
    }


def build_six_digit_ibge_map(
    covariates_path: Path = IBGE_COVARIATES,
) -> dict[str, dict[str, str]]:
    if not covariates_path.is_file():
        raise FileNotFoundError(f"IBGE covariate table not found: {covariates_path}")

    mapping: dict[str, dict[str, str]] = {}
    with covariates_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        required = {
            "municipality_ibge_code", "municipality_name", "uf", "region",
            "median_household_income_pc_2022_brl_nominal",
            "mean_household_income_pc_2022_brl_nominal",
        }
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"IBGE covariate table is missing columns: {sorted(missing)}")
        for row in reader:
            full_code = str(row["municipality_ibge_code"]).strip()
            if not re.fullmatch(r"\d{7}", full_code):
                raise ValueError(f"Invalid seven-digit IBGE code: {full_code!r}")
            six_digit_code = full_code[:6]
            if six_digit_code in mapping:
                raise ValueError(
                    "The six-digit SIAPS municipal code is not unique in the IBGE table: "
                    f"{six_digit_code}"
                )
            mapping[six_digit_code] = row

    for six_digit_code, municipality in POST_CENSUS_MUNICIPALITIES.items():
        if six_digit_code in mapping:
            raise ValueError(
                f"Post-2022 municipality code {six_digit_code} unexpectedly exists in "
                "the 2022 Censo covariate table."
            )
        mapping[six_digit_code] = municipality

    if len(mapping) < 5000:
        raise ValueError(
            f"Only {len(mapping)} municipalities loaded for IBGE matching; "
            "expected nationwide coverage."
        )
    return mapping


def integer_count(value: Any, field_name: str) -> int:
    if isinstance(value, bool):
        raise ValueError(f"{field_name} must be an integer count, not a boolean.")
    if isinstance(value, int):
        count = value
    elif isinstance(value, str) and re.fullmatch(r"\d+", value.strip()):
        count = int(value.strip())
    else:
        raise ValueError(f"{field_name} is not a non-negative integer: {value!r}")
    if count < 0:
        raise ValueError(f"{field_name} is negative: {count}")
    return count


def extract_c5_rows_by_period(
    payload: Any,
    quadrimesters: set[str],
) -> dict[str, list[dict[str, Any]]]:
    if not isinstance(payload, dict):
        raise SourceValidationError("SIAPS filter response must be a JSON object.")

    rows = payload.get("conceitoPorIndicadorQualidade")
    if not isinstance(rows, list):
        raise SourceValidationError(
            "SIAPS response lacks the expected conceitoPorIndicadorQualidade array."
        )

    selected: dict[str, list[dict[str, Any]]] = {period: [] for period in quadrimesters}
    for item in rows:
        if not isinstance(item, dict):
            raise SourceValidationError(
                "SIAPS C5 aggregate array contains a non-object row."
            )
        try:
            code = int(item.get("coTipoIndicador"))
        except (TypeError, ValueError):
            continue
        if code != C5_CODE:
            continue

        forbidden = find_forbidden_fields(item)
        if forbidden:
            raise SourceValidationError(
                "SIAPS C5 row contains fields outside the public aggregate scope: "
                + ", ".join(forbidden[:20])
            )

        label = str(item.get("noIndicador", "")).strip()
        if normalize_text(label) != normalize_text(C5_LABEL):
            raise SourceValidationError(
                f"C5 code {C5_CODE} returned an unexpected indicator label: {label!r}"
            )
        period = str(item.get("nuQuadrimestre", "")).strip()
        if period not in quadrimesters:
            raise SourceValidationError(
                f"SIAPS C5 row period {period!r} does not match requested periods {sorted(quadrimesters)!r}."
            )

        municipality_code = str(item.get("coMunicipioIbge", "")).strip()
        if not re.fullmatch(r"\d{6}", municipality_code):
            raise SourceValidationError(
                f"Invalid six-digit SIAPS municipality code: {municipality_code!r}"
            )
        uf = str(item.get("sgUf", "")).strip().upper()
        team_type = str(item.get("sgEquipe", "")).strip()
        if not re.fullmatch(r"[A-Z]{2}", uf):
            raise SourceValidationError(f"Invalid UF in SIAPS row: {uf!r}")
        if team_type not in {"eSF", "eAP"}:
            raise SourceValidationError(f"Unexpected C5 team type: {team_type!r}")

        selected[period].append(item)

    return selected


def filter_c5_rows(payload: Any, quadrimester: str) -> list[dict[str, Any]]:
    """Filter one period from a public SIAPS aggregate payload."""
    selected = extract_c5_rows_by_period(payload, {quadrimester})
    rows = selected[quadrimester]
    if not rows:
        raise SourceValidationError(
            f"No C5 records returned for homologated quadrimester {quadrimester}."
        )
    return rows


def normalize_c5_rows(
    rows: list[dict[str, Any]],
    quadrimester: str,
    municipality_map: dict[str, dict[str, str]],
) -> list[dict[str, str]]:
    result: list[dict[str, str]] = []
    seen: set[tuple[str, str, str]] = set()

    for item in rows:
        code6 = str(item["coMunicipioIbge"]).strip()
        municipality = municipality_map.get(code6)
        if municipality is None:
            raise SourceValidationError(
                f"SIAPS municipality code {code6} has no unique match in the IBGE 2022 table."
            )
        if municipality["uf"].upper() != str(item["sgUf"]).strip().upper():
            raise SourceValidationError(
                f"UF mismatch for SIAPS municipality code {code6}: "
                f"SIAPS={item['sgUf']!r}; IBGE={municipality['uf']!r}"
            )

        full_code = municipality["municipality_ibge_code"]
        team_type = str(item["sgEquipe"]).strip()
        base_key = (full_code, quadrimester, team_type)
        if base_key in seen:
            raise SourceValidationError(f"Duplicate SIAPS C5 municipality/team key: {base_key}")
        seen.add(base_key)

        counts = {
            classification: integer_count(item.get(source_field), source_field)
            for classification, source_field in CLASSIFICATION_FIELDS
        }
        if sum(counts.values()) <= 0:
            raise SourceValidationError(
                f"C5 classification counts sum to zero for {full_code}, "
                f"{quadrimester}, {team_type}."
            )

        for classification, _ in CLASSIFICATION_FIELDS:
            result.append({
                "municipality_ibge_code": full_code,
                "municipality_name": municipality["municipality_name"],
                "uf": municipality["uf"],
                "region": municipality["region"],
                "quadrimester": quadrimester,
                "team_type": team_type,
                "classification": classification,
                "team_count": str(counts[classification]),
            })

    return result


def create_session() -> Any:
    import requests
    from requests.adapters import HTTPAdapter
    from urllib3.util.retry import Retry

    session = requests.Session()
    retries = Retry(
        total=3,
        connect=3,
        read=2,
        status=3,
        backoff_factor=0.8,
        status_forcelist=(429, 500, 502, 503, 504),
        allowed_methods=frozenset({"GET", "POST"}),
        respect_retry_after_header=True,
    )
    adapter = HTTPAdapter(max_retries=retries, pool_connections=4, pool_maxsize=4)
    session.mount("https://", adapter)
    session.headers.update({
        "User-Agent": USER_AGENT,
        "Accept": "application/json, text/plain, */*",
        "Referer": PUBLIC_SCREEN,
        "Origin": "https://siaps.saude.gov.br",
    })
    return session


def build_c5_raw_document(
    quadrimester: str,
    request_body: dict[str, Any],
    c5_rows: list[dict[str, Any]],
    retrieved_at_utc: str | None = None,
) -> dict[str, Any]:
    """Retain only source C5 aggregate rows for one public state request."""
    return {
        "source_url": FILTER_ENDPOINT,
        "screen": PUBLIC_SCREEN,
        "retrieved_at_utc": retrieved_at_utc or datetime.now(timezone.utc).isoformat(),
        "request_body": request_body,
        "array": "conceitoPorIndicadorQualidade",
        "indicator_code": C5_CODE,
        "indicator_label": C5_LABEL,
        "quadrimester": quadrimester,
        "records": c5_rows,
    }


def prepare_state_export(
    payload: Any,
    quadrimester: str,
    uf: str,
    municipality_map: dict[str, dict[str, str]],
    request_body: dict[str, Any] | None = None,
    response_status: int = 200,
    response_bytes: int | None = None,
) -> tuple[list[dict[str, str]], str, bytes, dict[str, Any]]:
    """Validate one state's public response and return normalized rows + gzip source."""
    if not isinstance(payload, dict):
        raise SourceValidationError(f"SIAPS response for {uf} {quadrimester} is not an object.")
    if not isinstance(payload.get("conceitoPorIndicadorQualidade"), list):
        raise SourceValidationError(
            f"SIAPS response for {uf} {quadrimester} lacks the C5 classification array."
        )

    selected = extract_c5_rows_by_period(payload, {quadrimester})[quadrimester]
    wrong_uf = [
        item for item in selected
        if str(item.get("sgUf", "")).strip().upper() != uf
    ]
    if wrong_uf:
        raise SourceValidationError(
            f"SIAPS state-filtered response for {uf} contains rows from another UF."
        )

    normalized = normalize_c5_rows(selected, quadrimester, municipality_map) if selected else []
    request_body = request_body or {
        "nuQuadrimestre": [quadrimester],
        "coMunicipioIbge": [],
        "uf": [uf],
    }
    raw_document = build_c5_raw_document(
        quadrimester,
        request_body,
        selected,
    )
    raw_bytes = (
        json.dumps(raw_document, ensure_ascii=False, separators=(",", ":")) + "\n"
    ).encode("utf-8")
    content_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    compressed = gzip.compress(raw_bytes, compresslevel=9, mtime=0)
    compressed_sha256 = hashlib.sha256(compressed).hexdigest()
    raw_filename = f"siaps_c5_public_{quadrimester}_{uf}_{compressed_sha256[:12]}.json.gz"

    summary = {
        "quadrimester": quadrimester,
        "uf": uf,
        "http_status": response_status,
        "response_bytes": response_bytes,
        "c5_rows": len(selected),
        "municipalities_with_c5": len({
            row["municipality_ibge_code"] for row in normalized
        }),
        "team_types": sorted({row["team_type"] for row in normalized}),
        "c5_team_totals": {
            classification: sum(
                int(row["team_count"])
                for row in normalized
                if row["classification"] == classification
            )
            for classification, _ in CLASSIFICATION_FIELDS
        },
        "raw_file": raw_filename,
        "raw_content_sha256": content_sha256,
        "raw_gzip_sha256": compressed_sha256,
        "raw_uncompressed_bytes": len(raw_bytes),
        "raw_compressed_bytes": len(compressed),
    }
    return normalized, raw_filename, compressed, summary


def fetch_state_period(
    quadrimester: str,
    uf: str,
    municipality_map: dict[str, dict[str, str]],
) -> tuple[str, list[dict[str, str]], str, bytes, dict[str, Any]]:
    """Fetch one homologated period for one Brazilian state using the public API."""
    session = create_session()
    body = {
        "nuQuadrimestre": [quadrimester],
        "coMunicipioIbge": [],
        "uf": [uf],
    }
    response, payload = request_json(session, FILTER_ENDPOINT, body=body)
    normalized, raw_name, compressed, summary = prepare_state_export(
        payload,
        quadrimester,
        uf,
        municipality_map,
        request_body=body,
        response_status=response.status_code,
        response_bytes=len(response.content),
    )
    session.close()
    return uf, normalized, raw_name, compressed, summary


def collect_all() -> tuple[list[dict[str, str]], dict[str, Any], dict[str, bytes]]:
    periods, catalogue_manifest = discover_homologated_quadrimesters(create_session())
    municipality_map = build_six_digit_ibge_map()
    ufs = sorted({str(row["uf"]).strip().upper() for row in municipality_map.values()})
    if len(ufs) != 27:
        raise SourceValidationError(
            f"Expected 27 Brazilian UFs in the IBGE municipality table; found {len(ufs)}: {ufs}"
        )

    all_rows: list[dict[str, str]] = []
    raw_files: dict[str, bytes] = {}
    period_summaries: list[dict[str, Any]] = []
    state_summaries: list[dict[str, Any]] = []

    for period in periods:
        print(
            f"SIAPS C5: starting {period}; querying {len(ufs)} UFs with "
            f"{MAX_WORKERS} concurrent public requests",
            flush=True,
        )
        period_rows: list[dict[str, str]] = []
        period_raw_files: list[str] = []
        period_states: list[dict[str, Any]] = []
        errors: list[dict[str, str]] = []

        with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
            futures = {
                executor.submit(fetch_state_period, period, uf, municipality_map): uf
                for uf in ufs
            }
            for future in as_completed(futures):
                uf = futures[future]
                try:
                    returned_uf, normalized, raw_name, compressed, summary = future.result()
                    if returned_uf != uf:
                        raise SourceValidationError(
                            f"Worker returned UF {returned_uf} for requested UF {uf}."
                        )
                    period_rows.extend(normalized)
                    raw_files[raw_name] = compressed
                    period_raw_files.append(raw_name)
                    period_states.append(summary)
                    print(
                        f"SIAPS C5: {period} {uf} — HTTP {summary['http_status']}, "
                        f"{summary['c5_rows']} C5 rows, "
                        f"{summary['raw_compressed_bytes']} compressed bytes",
                        flush=True,
                    )
                except Exception as exc:
                    error = f"{type(exc).__name__}: {str(exc)[:500]}"
                    errors.append({"uf": uf, "error": error})
                    print(f"SIAPS C5 ERROR: {period} {uf} — {error}", flush=True)

        if errors:
            raise SourceValidationError(
                f"SIAPS collection incomplete for {period}; failed UFs: "
                + "; ".join(f"{item['uf']}: {item['error']}" for item in errors)
            )

        period_keys = [
            (
                row["municipality_ibge_code"],
                row["quadrimester"],
                row["team_type"],
                row["classification"],
            )
            for row in period_rows
        ]
        if len(period_keys) != len(set(period_keys)):
            raise SourceValidationError(
                f"Duplicate municipality × period × team type × category keys in {period}."
            )

        municipalities = {row["municipality_ibge_code"] for row in period_rows}
        states_with_c5 = sorted({
            row["uf"] for row in period_rows
        })
        team_types = sorted({row["team_type"] for row in period_rows})
        classification_totals = {
            classification: sum(
                int(row["team_count"])
                for row in period_rows
                if row["classification"] == classification
            )
            for classification, _ in CLASSIFICATION_FIELDS
        }
        state_summaries.extend(period_states)
        period_summaries.append({
            "quadrimester": period,
            "states_requested": len(ufs),
            "states_responded": len(period_states),
            "states_with_c5_records": states_with_c5,
            "states_without_c5_records": sorted(set(ufs) - set(states_with_c5)),
            "municipalities_with_c5": len(municipalities),
            "c5_aggregate_rows": sum(item["c5_rows"] for item in period_states),
            "normalized_rows": len(period_rows),
            "team_types": team_types,
            "classification_team_totals": classification_totals,
            "raw_file_count": len(period_raw_files),
            "raw_files": sorted(period_raw_files),
        })
        all_rows.extend(period_rows)

    keys = [
        (
            row["municipality_ibge_code"],
            row["quadrimester"],
            row["team_type"],
            row["classification"],
        )
        for row in all_rows
    ]
    if len(keys) != len(set(keys)):
        raise SourceValidationError("Duplicate normalized C5 aggregate keys across periods.")

    manifest = {
        "source": "SIAPS public consolidated quarterly assessment API",
        "source_screen": PUBLIC_SCREEN,
        "api_endpoint": FILTER_ENDPOINT,
        "indicator_code": C5_CODE,
        "indicator_label": C5_LABEL,
        "request_scope": "public aggregate municipality data partitioned by UF",
        "request_body_template": {
            "nuQuadrimestre": ["one homologated period per request"],
            "coMunicipioIbge": [],
            "uf": ["one UF per request"],
        },
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "ibge_mapping_file": IBGE_COVARIATES.name,
        "ibge_mapping_key": "SIAPS six-digit municipality code = prefix of official IBGE seven-digit code",
        "ibge_municipalities_available_for_mapping": len(municipality_map),
        "post_2022_municipalities_without_2022_census_covariates": [
            {
                "six_digit_siaps_code": code,
                "municipality_ibge_code": value["municipality_ibge_code"],
                "municipality_name": value["municipality_name"],
                "reason": "municipality created after the 2022 Census; no municipality-level 2022 covariates",
            }
            for code, value in POST_CENSUS_MUNICIPALITIES.items()
        ],
        "ufs_requested": ufs,
        "concurrent_state_requests": MAX_WORKERS,
        "classification_order": [name for name, _ in CLASSIFICATION_FIELDS],
        "period_catalogue": catalogue_manifest,
        "periods": period_summaries,
        "state_requests": sorted(
            state_summaries,
            key=lambda item: (item["quadrimester"], item["uf"]),
        ),
        "total_normalized_rows": len(all_rows),
        "data_scope": "public aggregate municipality × quadrimester × team type × C5 classification counts",
        "person_level_data": False,
        "team_identifiers_included": False,
        "raw_retention": "C5-only, state-partitioned, gzip-compressed public aggregate source rows.",
        "interpretation": "C5 team classification counts; not individual hypertension control or patient outcomes",
    }
    return all_rows, manifest, raw_files


def write_outputs(
    rows: list[dict[str, str]],
    manifest: dict[str, Any],
    raw_files: dict[str, bytes],
) -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    METADATA_DIR.mkdir(parents=True, exist_ok=True)

    for name, content in raw_files.items():
        (RAW_DIR / name).write_bytes(content)

    fieldnames = [
        "municipality_ibge_code", "municipality_name", "uf", "region",
        "quadrimester", "team_type", "classification", "team_count",
    ]
    category_order = {
        label: index for index, (label, _) in enumerate(CLASSIFICATION_FIELDS)
    }
    sorted_rows = sorted(
        rows,
        key=lambda row: (
            row["municipality_ibge_code"],
            row["quadrimester"],
            row["team_type"],
            category_order[row["classification"]],
        ),
    )
    with OUTPUT_FILE.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(sorted_rows)

    processed_bytes = OUTPUT_FILE.read_bytes()
    manifest["processed_file"] = OUTPUT_FILE.name
    manifest["processed_sha256"] = hashlib.sha256(processed_bytes).hexdigest()
    manifest["processed_rows"] = len(sorted_rows)
    manifest["municipality_count_union"] = len({
        row["municipality_ibge_code"] for row in sorted_rows
    })
    manifest["raw_files"] = [
        {
            "filename": name,
            "sha256": hashlib.sha256(content).hexdigest(),
            "bytes": len(content),
        }
        for name, content in raw_files.items()
    ]
    MANIFEST_FILE.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> int:
    rows, manifest, raw_files = collect_all()
    write_outputs(rows, manifest, raw_files)
    print(json.dumps({
        "status": "collected",
        "periods": [item["quadrimester"] for item in manifest["periods"]],
        "c5_aggregate_rows": sum(item["c5_aggregate_rows"] for item in manifest["periods"]),
        "normalized_rows": manifest["processed_rows"],
        "municipality_count_union": manifest["municipality_count_union"],
        "sha256": manifest["processed_sha256"],
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
