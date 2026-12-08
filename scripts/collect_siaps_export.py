#!/usr/bin/env python3
"""Download a directly addressable, public SIAPS aggregate CSV/XLSX export.

The export URL is supplied as the non-secret repository variable SIAPS_C5_EXPORT_URL
only after the public portal's download route has been verified. No cookies,
credentials, bearer tokens, or browser sessions are accepted.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

import requests

ALLOWED_HOSTS = {"relatorioaps.saude.gov.br", "relatorioaps-prd.saude.gov.br", "sisaps.saude.gov.br"}
MAX_BYTES = 100 * 1024 * 1024
RAW_DIR = Path("data/raw")
META_DIR = Path("data/metadata")


def safe_source_url(url: str) -> str:
    parts = urlsplit(url)
    return urlunsplit((parts.scheme, parts.netloc, parts.path, "[query-redacted]" if parts.query else "", ""))


def main() -> int:
    url = os.environ.get("SIAPS_C5_EXPORT_URL", "").strip()
    if not url:
        print("COLLECTION_SKIPPED: SIAPS_C5_EXPORT_URL is not configured; no data downloaded.")
        return 0

    parts = urlsplit(url)
    if parts.scheme != "https" or (parts.hostname or "").lower() not in ALLOWED_HOSTS:
        print("ERROR: export URL must use HTTPS and an explicitly allowed official SIAPS host.", file=sys.stderr)
        return 2
    if parts.username or parts.password:
        print("ERROR: credentials embedded in URLs are forbidden.", file=sys.stderr)
        return 2

    response = requests.get(
        url,
        headers={"User-Agent": "Hypertension-Primary-Care-Study/0.1 (public aggregate research)"},
        timeout=(20, 180),
        stream=True,
        allow_redirects=True,
    )
    response.raise_for_status()

    final_host = (urlsplit(response.url).hostname or "").lower()
    if final_host not in ALLOWED_HOSTS:
        raise RuntimeError(f"Download redirected to an unapproved host: {final_host}")

    content_type = (response.headers.get("content-type") or "").lower()
    chunks: list[bytes] = []
    total = 0
    for chunk in response.iter_content(chunk_size=1024 * 1024):
        if not chunk:
            continue
        total += len(chunk)
        if total > MAX_BYTES:
            raise RuntimeError("Export exceeded the 100 MiB safety limit.")
        chunks.append(chunk)
    data = b"".join(chunks)

    # Identify files by signature/content, not by server-provided filename.
    if data.startswith(b"PK\\x03\\x04"):
        extension = ".xlsx"
    else:
        sample = data[:4096].decode("utf-8-sig", errors="replace")
        if "\x00" in sample or not any(sep in sample for sep in (",", ";", "\t")):
            raise RuntimeError(f"Response is not a recognized CSV/XLSX export (content-type={content_type!r}).")
        extension = ".csv"

    digest = hashlib.sha256(data).hexdigest()
    retrieved = datetime.now(timezone.utc)
    filename = f"siaps_c5_{retrieved:%Y%m%dT%H%M%SZ}_{digest[:12]}{extension}"
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    META_DIR.mkdir(parents=True, exist_ok=True)
    target = RAW_DIR / filename
    target.write_bytes(data)

    manifest = {
        "source": "SIAPS public C5 aggregate export",
        "source_url": safe_source_url(url),
        "final_url": safe_source_url(response.url),
        "retrieved_at_utc": retrieved.isoformat(),
        "http_status": response.status_code,
        "content_type": content_type,
        "bytes": len(data),
        "sha256": digest,
        "filename": filename,
        "scope": "public aggregate municipal/team-classification data only",
        "person_level_data": False,
    }
    manifest_path = META_DIR / f"{filename}.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "downloaded", "file": str(target), "bytes": len(data), "sha256": digest}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
