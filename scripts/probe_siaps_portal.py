#!/usr/bin/env python3
"""Inspect the public SIAPS portal to discover a stable, public export workflow.

This script does not log in, submit credentials, access nominal lists, or download
patient-level data. Network query values and request bodies are deliberately
redacted. The output records only public page controls and endpoint metadata.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import re
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from playwright.async_api import async_playwright

START_URL = "https://relatorioaps.saude.gov.br/"
ALLOWED_HOST_SUFFIXES = (
    "relatorioaps.saude.gov.br",
    "sisaps.saude.gov.br",
    "saude.gov.br",
    "gov.br",
)
MAX_EVENTS = 500


def safe_url(url: str) -> str:
    """Keep host/path and query parameter names, never query values."""
    parts = urlsplit(url)
    query_keys = sorted({key for key, _ in parse_qsl(parts.query, keep_blank_values=True)})
    safe_query = urlencode([(key, "REDACTED") for key in query_keys])
    return urlunsplit((parts.scheme, parts.netloc, parts.path, safe_query, ""))


def allowed_host(url: str) -> bool:
    host = (urlsplit(url).hostname or "").lower()
    return any(host == suffix or host.endswith("." + suffix) for suffix in ALLOWED_HOST_SUFFIXES)


async def inspect_page(page) -> dict:
    return await page.evaluate("""() => {
      const clean = (s) => (s || '').replace(/\\s+/g, ' ').trim();
      const controls = [];
      document.querySelectorAll('button, input, select, textarea, [role="button"], [role="combobox"], a').forEach((el) => {
        if (controls.length >= 250) return;
        const rect = el.getBoundingClientRect();
        if (rect.width === 0 || rect.height === 0) return;
        const options = el.tagName === 'SELECT'
          ? Array.from(el.options).map(o => clean(o.textContent)).filter(Boolean).slice(0, 100)
          : [];
        controls.push({
          tag: el.tagName.toLowerCase(),
          role: el.getAttribute('role'),
          text: clean(el.innerText || el.getAttribute('aria-label') || el.getAttribute('placeholder') || el.value).slice(0, 300),
          name: el.getAttribute('name'),
          id: el.id || null,
          href: el.tagName === 'A' ? el.getAttribute('href') : null,
          options
        });
      });
      return {
        title: document.title,
        lang: document.documentElement.lang || null,
        body_text: clean(document.body ? document.body.innerText : '').slice(0, 12000),
        controls
      };
    }""")


async def run(output: Path, timeout_ms: int) -> int:
    output.parent.mkdir(parents=True, exist_ok=True)
    requests: list[dict] = []
    responses: list[dict] = []
    snapshots: list[dict] = []
    result: dict = {
        "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
        "start_url": START_URL,
        "policy": "public portal inspection only; no authentication; no individual-level data",
        "status": "started",
        "requests": requests,
        "responses": responses,
        "navigation_snapshots": snapshots,
    }

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(accept_downloads=False, service_workers="block")
        page = await context.new_page()
        page.set_default_timeout(timeout_ms)

        def on_request(request):
            if len(requests) < MAX_EVENTS and allowed_host(request.url):
                requests.append({
                    "method": request.method,
                    "url": safe_url(request.url),
                    "resource_type": request.resource_type,
                    "post_data_present": bool(request.post_data),
                    "post_data_redacted": bool(request.post_data),
                })

        def on_response(response):
            if len(responses) < MAX_EVENTS and allowed_host(response.url):
                headers = response.headers
                responses.append({
                    "url": safe_url(response.url),
                    "status": response.status,
                    "content_type": headers.get("content-type"),
                    "content_length": headers.get("content-length"),
                })

        page.on("request", on_request)
        page.on("response", on_response)

        try:
            response = await page.goto(START_URL, wait_until="domcontentloaded", timeout=timeout_ms)
            await page.wait_for_timeout(2500)
            result["http_status"] = response.status if response else None
            landing = await inspect_page(page)
            result["page"] = landing
            snapshots.append({"step": "landing", "page": landing})

            # Expand the publicly visible SIAPS section to discover the route.
            siaps_button = page.get_by_role("button", name=re.compile(r"^Siaps$", re.I))
            if await siaps_button.count():
                await siaps_button.first.click()
                await page.wait_for_timeout(1800)
                expanded = await inspect_page(page)
                snapshots.append({"step": "open_siaps_section", "page": expanded})

                # Follow a visible public co-financing link if exposed.
                target = page.get_by_text(re.compile(r"Cofinanciamento da APS", re.I))
                for index in range(min(await target.count(), 10)):
                    item = target.nth(index)
                    try:
                        if await item.is_visible():
                            await item.click(timeout=5000)
                            await page.wait_for_timeout(2500)
                            snapshots.append({
                                "step": "open_public_cofinancing",
                                "page": await inspect_page(page),
                            })
                            break
                    except Exception:
                        continue

            # The public menu exposes this exact SIAPS dashboard route.
            public_link = page.locator('a[href="https://siaps.saude.gov.br/publico"]')
            if await public_link.count():
                await page.goto("https://siaps.saude.gov.br/publico", wait_until="domcontentloaded", timeout=timeout_ms)
                await page.wait_for_timeout(7000)
                snapshots.append({
                    "step": "open_siaps_public_dashboard",
                    "page": await inspect_page(page),
                })

            # Re-query the portal's public navigation catalogue; retain labels/routes only.
            try:
                result["public_menu_catalogue"] = await page.evaluate("""async () => {
                  const response = await fetch('https://relatorioaps-prd.saude.gov.br/home/menu');
                  if (!response.ok) return {http_status: response.status};
                  const payload = await response.json();
                  const pick = (value, depth = 0) => {
                    if (depth > 6 || value == null) return null;
                    if (Array.isArray(value)) return value.slice(0, 100).map(v => pick(v, depth + 1));
                    if (typeof value === 'object') {
                      const out = {};
                      for (const [key, val] of Object.entries(value)) {
                        if (/label|title|name|route|path|url|description|menu|id/i.test(key)) {
                          out[key] = pick(val, depth + 1);
                        }
                      }
                      return out;
                    }
                    return typeof value === 'string' ? value.slice(0, 500) : value;
                  };
                  return pick(payload);
                }""")
            except Exception as exc:
                result["public_menu_catalogue_error"] = f"{type(exc).__name__}: {str(exc)[:300]}"

            result["final_url"] = safe_url(page.url)
            result["status"] = "page_loaded" if response and response.ok else "page_loaded_with_http_warning"
        except Exception as exc:
            result["status"] = "navigation_error"
            result["error"] = f"{type(exc).__name__}: {str(exc)[:1000]}"
            try:
                result["final_url"] = safe_url(page.url)
                result["page"] = await inspect_page(page)
            except Exception:
                pass
        finally:
            result["request_count"] = len(requests)
            result["response_count"] = len(responses)
            await context.close()
            await browser.close()

    output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({
        "status": result["status"],
        "final_url": result.get("final_url"),
        "request_count": result.get("request_count"),
        "response_count": result.get("response_count"),
        "navigation_snapshots": len(snapshots),
        "output": str(output),
    }, ensure_ascii=False))
    return 0 if result["status"].startswith("page_loaded") else 2


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("artifacts/siaps-portal-probe.json"))
    parser.add_argument("--timeout-ms", type=int, default=90000)
    args = parser.parse_args()
    return asyncio.run(run(args.output, args.timeout_ms))


if __name__ == "__main__":
    raise SystemExit(main())
