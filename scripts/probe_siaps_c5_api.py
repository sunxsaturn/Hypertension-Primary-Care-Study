#!/usr/bin/env python3
"""Probe only the public aggregate SIAPS C5 API; never fetch nominal/restricted data."""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests

BASE = "https://apisiaps.saude.gov.br/api/public"
QUADRIMESTER = "2026Q2"
C5_INDICATOR = "104"
REFERER = "https://siaps.saude.gov.br/publico/painel-avaliacao-quadrimestre"
TIMEOUT = (15, 60)
OUTPUT = Path("artifacts/siaps-c5-api-probe.json")
FORBIDDEN_KEY = re.compile(
    r"cpf|cns|patient|pessoa|paciente|nomePaciente|nascimento|prontuario|"
    r"coCnes|cnes|coEquipe|noEquipe|(^|[._])ine($|[._])|ineEquipe|identificadorPessoa",
    re.IGNORECASE,
)
SAFE_KEY = re.compile(
    r"municip|ibge|uf|quadrimestre|competencia|indicador|classific|conceito|"
    r"quantidade|total|score|percent|tipoEquipe|resultado|valor|codigo|"
    r"denominador|numerador|equipe|faixa",
    re.IGNORECASE,
)


def get_json(session: requests.Session, url: str, params: dict[str, Any] | None = None) -> tuple[int, str, Any]:
    response = session.get(url, params=params, timeout=TIMEOUT, allow_redirects=True)
    content_type = response.headers.get("content-type", "")
    try:
        payload = response.json()
    except ValueError:
        payload = None
    return response.status_code, content_type, payload


def walk_keys(value: Any, path: str = "") -> list[str]:
    """Return paths of forbidden identifiers only when they carry a value."""
    findings: list[str] = []
    if isinstance(value, list):
        for index, child in enumerate(value[:100]):
            findings.extend(walk_keys(child, f"{path}[{index}]"))
    elif isinstance(value, dict):
        for key, child in value.items():
            current = f"{path}.{key}" if path else key
            if FORBIDDEN_KEY.search(str(key)) and child not in (None, "", [], {}):
                findings.append(current)
            findings.extend(walk_keys(child, current))
    return findings


def safe_preview(value: Any, depth: int = 0) -> Any:
    if depth > 5:
        return "[nested]"
    if isinstance(value, list):
        return [safe_preview(item, depth + 1) for item in value[:3]]
    if isinstance(value, dict):
        result = {}
        for key, child in list(value.items())[:50]:
            if FORBIDDEN_KEY.search(str(key)):
                result[key] = "[REDACTED_FOR_SAFETY]"
            elif SAFE_KEY.search(str(key)) or isinstance(child, (dict, list)):
                result[key] = safe_preview(child, depth + 1)
        return result
    if isinstance(value, (str, int, float, bool)) or value is None:
        return value
    return str(type(value).__name__)


def describe(label: str, status: int, content_type: str, payload: Any) -> dict[str, Any]:
    forbidden = walk_keys(payload)
    top_keys = sorted(payload.keys()) if isinstance(payload, dict) else []
    if isinstance(payload, list):
        row_count = len(payload)
        sample_keys = sorted(payload[0].keys()) if payload and isinstance(payload[0], dict) else []
    elif isinstance(payload, dict):
        arrays = [(key, value) for key, value in payload.items() if isinstance(value, list)]
        row_count = sum(len(value) for _, value in arrays)
        sample_keys = sorted(arrays[0][1][0].keys()) if arrays and arrays[0][1] and isinstance(arrays[0][1][0], dict) else []
    else:
        row_count, sample_keys = 0, []
    return {
        "label": label,
        "http_status": status,
        "content_type": content_type,
        "payload_kind": type(payload).__name__,
        "top_level_keys": top_keys,
        "array_row_count": row_count,
        "sample_keys": sample_keys,
        "forbidden_field_paths": forbidden[:100],
        "safe_for_aggregate_use": status == 200 and payload is not None and bool(row_count) and not forbidden,
        "safe_preview": safe_preview(payload),
    }


def main() -> int:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Hypertension-Primary-Care-Study/0.4 (public aggregate research)",
        "Accept": "application/json, text/plain, */*",
        "Referer": REFERER,
        "Origin": "https://siaps.saude.gov.br",
    })

    probes = []
    endpoints = [
        ("public_quadrimesters", f"{BASE}/filtros/competencias", None),
        ("public_indicators", f"{BASE}/filtros/componentes", None),
    ]

    for label, url, params in endpoints:
        try:
            status, content_type, payload = get_json(session, url, params)
            probes.append(describe(label, status, content_type, payload))
        except requests.RequestException as exc:
            probes.append({"label": label, "error": f"{type(exc).__name__}: {str(exc)[:500]}"})

    # The public dashboard sends an aggregate filter payload to this POST route.
    # Values below come from the public catalogues: SP and the SIAPS municipality
    # code (six digits) for São Paulo. No team, CNES, INE, user, or person ID is sent.
    filter_url = f"{BASE}/componente/indicador-quadrimestre/filtro"
    test_filters = [
        (
            "c5_public_filter_municipality",
            {
                "uf": ["SP"],
                "nuQuadrimestre": [QUADRIMESTER],
                "coMunicipioIbge": ["355030"],
            },
        ),
        (
            "c5_public_filter_state",
            {
                "uf": ["SP"],
                "nuQuadrimestre": [QUADRIMESTER],
                "coMunicipioIbge": [],
            },
        ),
    ]

    for label, body in test_filters:
        try:
            response = session.post(
                filter_url,
                json=body,
                timeout=TIMEOUT,
                allow_redirects=True,
            )
            content_type = response.headers.get("content-type", "")
            try:
                payload = response.json()
            except ValueError:
                payload = None
            description = describe(label, response.status_code, content_type, payload)
            description["request_body"] = body
            description["response_body_preview"] = safe_preview(payload)
            probes.append(description)
        except requests.RequestException as exc:
            probes.append({"label": label, "error": f"{type(exc).__name__}: {str(exc)[:500]}"})

    for label, body in [
        (
            "c5_public_filter_national_no_uf",
            {"nuQuadrimestre": [QUADRIMESTER], "coMunicipioIbge": [], "uf": []},
        ),
        (
            "c5_public_filter_national_all_ufs",
            {
                "nuQuadrimestre": [QUADRIMESTER],
                "coMunicipioIbge": [],
                "uf": [
                    "AC", "AL", "AM", "AP", "BA", "CE", "DF", "ES", "GO",
                    "MA", "MG", "MS", "MT", "PA", "PB", "PE", "PI", "PR",
                    "RJ", "RN", "RO", "RR", "RS", "SC", "SE", "SP", "TO",
                ],
            },
        ),
        (
            "c5_public_filter_national_c5_only",
            {"nuQuadrimestre": [QUADRIMESTER], "coMunicipioIbge": [], "uf": [], "indicadores": [104]},
        ),
    ]:
        try:
            response = session.post(
                filter_url,
                json=body,
                timeout=TIMEOUT,
                allow_redirects=True,
            )
            content_type = response.headers.get("content-type", "")
            try:
                payload = response.json()
            except ValueError:
                payload = None
            description = describe(label, response.status_code, content_type, payload)
            description["request_body"] = {
                key: value for key, value in body.items()
                if key != "uf" or len(value) < 5
            }
            description["request_body"]["uf_count"] = len(body.get("uf", []))
            description["response_body_preview"] = safe_preview(payload)
            probes.append(description)
        except requests.RequestException as exc:
            probes.append({"label": label, "error": f"{type(exc).__name__}: {str(exc)[:500]}"})

    result = {
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "base": BASE,
        "screen": REFERER,
        "quadrimester": QUADRIMESTER,
        "indicator": {"code": "C5", "coTipoIndicador": 104},
        "policy": "public aggregate API probes only; no authentication, cookies, nominal lists, CNES, or INE",
        "probes": probes,
        "working_aggregate_endpoint_found": any(
            item.get("safe_for_aggregate_use") and item.get("label", "").startswith("c5_public_filter_")
            for item in probes
        ),
    }
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "working_aggregate_endpoint_found": result["working_aggregate_endpoint_found"],
        "probes": [
            {
                "label": item.get("label"),
                "http_status": item.get("http_status"),
                "row_count": item.get("array_row_count"),
                "safe": item.get("safe_for_aggregate_use"),
                "forbidden_fields": len(item.get("forbidden_field_paths", [])),
                "error": item.get("error"),
            }
            for item in probes
        ],
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(2)
