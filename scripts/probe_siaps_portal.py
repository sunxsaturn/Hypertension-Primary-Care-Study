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

            # Confirm that the public SIAPS catalogue exposes its dashboard route.
            # Navigate directly: do not click text matches that may resolve to the
            # separate individual-practices module.
            siaps_button = page.get_by_role("button", name=re.compile(r"^Siaps$", re.I))
            if await siaps_button.count():
                await siaps_button.first.click()
                await page.wait_for_timeout(1200)
                snapshots.append({
                    "step": "open_siaps_section",
                    "page": await inspect_page(page),
                })

            await page.goto(
                "https://siaps.saude.gov.br/publico",
                wait_until="domcontentloaded",
                timeout=timeout_ms,
            )
            await page.wait_for_timeout(6500)
            dashboard_page = await inspect_page(page)
            result["siaps_public_dashboard_url"] = safe_url(page.url)
            snapshots.append({
                "step": "direct_open_public_dashboard",
                "page": dashboard_page,
            })

            # Expand the application navigation to reveal any public co-financing route.
            menu_button = page.get_by_role("button", name=re.compile(r"^Menu$", re.I))
            if await menu_button.count():
                await menu_button.first.click()
                await page.wait_for_timeout(900)
                snapshots.append({
                    "step": "open_siaps_app_menu",
                    "page": await inspect_page(page),
                })

            result["dashboard_public_links"] = await page.locator("a").evaluate_all(
                """els => els.slice(0, 200).map(a => ({
                    text: (a.innerText || a.getAttribute('aria-label') || '').replace(/\\s+/g, ' ').trim().slice(0, 250),
                    href: a.href
                }))"""
            )

            # Inspect same-origin public JavaScript bundles for route and API
            # names; extract only small text snippets, never runtime data.
            result["public_bundle_route_hints"] = await page.evaluate("""async () => {
              const assets = performance.getEntriesByType('resource')
                .map(x => x.name)
                .filter(url => url.startsWith(location.origin + '/') && /\\.js(?:\\?|$)/i.test(url))
                .slice(0, 30);
              const hints = [];
              for (const url of assets) {
                try {
                  const response = await fetch(url);
                  if (!response.ok) continue;
                  const source = await response.text();
                  const regex = /[^\\\"'\\x60]{0,100}(?:cofinanciamento|publico\\/[^\\\"'\\x60 ]{1,100}|avaliacao)[^\\\"'\\x60]{0,100}/ig;
                  let match;
                  while ((match = regex.exec(source)) !== null && hints.length < 150) {
                    const snippet = match[0].replace(/\\s+/g, ' ').trim().slice(0, 240);
                    if (snippet && !hints.includes(snippet)) hints.push(snippet);
                  }
                } catch (_) { /* unavailable asset: retain the rest of the probe */ }
              }
              return {asset_count: assets.length, hints};
            }""")

            # Open the public co-financing dashboard route discovered in the
            # portal's own public JavaScript bundle. Do not enter restricted access.
            await page.goto(
                "https://siaps.saude.gov.br/publico/painel-avaliacao-quadrimestre",
                wait_until="domcontentloaded",
                timeout=timeout_ms,
            )
            await page.wait_for_timeout(7000)
            c5_page = await inspect_page(page)
            result["cofinancing_public_dashboard_url"] = safe_url(page.url)
            snapshots.append({
                "step": "open_public_cofinancing_dashboard",
                "page": c5_page,
            })

            # Explore the public SIAPS home page through its visible public tiles.
            # This is the supported browser path; it avoids guessed Angular routes.
            home_page = await context.new_page()
            home_page.set_default_timeout(timeout_ms)
            home_page.on("request", on_request)
            home_page.on("response", on_response)
            await home_page.goto("https://siaps.saude.gov.br/", wait_until="domcontentloaded", timeout=timeout_ms)
            await home_page.wait_for_timeout(3500)
            root_snapshot = await inspect_page(home_page)
            snapshots.append({"step": "siaps_home_page", "page": root_snapshot})

            public_reports = home_page.get_by_text(
                re.compile(r"Relatórios Públicos da Atenção Primária à Saúde", re.I)
            )
            for index in range(min(await public_reports.count(), 8)):
                item = public_reports.nth(index)
                try:
                    if await item.is_visible():
                        await item.click(timeout=5000)
                        await home_page.wait_for_timeout(2500)
                        snapshots.append({
                            "step": "click_public_reports_tile",
                            "page": await inspect_page(home_page),
                        })
                        break
                except Exception:
                    continue

            cofinancing_tile = home_page.get_by_text(
                re.compile(r"Cofinanciamento da APS\\s*[-–]\\s*Avaliação", re.I)
            )
            for index in range(min(await cofinancing_tile.count(), 8)):
                item = cofinancing_tile.nth(index)
                try:
                    if await item.is_visible():
                        await item.click(timeout=5000)
                        await home_page.wait_for_timeout(3500)
                        snapshots.append({
                            "step": "click_cofinancing_tile",
                            "page": await inspect_page(home_page),
                        })
                        break
                except Exception:
                    continue

            result["home_navigation_final_url"] = safe_url(home_page.url)
            result["home_navigation_controls"] = await home_page.locator(
                "a,button,[role='button']"
            ).evaluate_all(
                """els => els.slice(0, 150).map(el => ({
                    tag: el.tagName.toLowerCase(),
                    text: (el.innerText || el.getAttribute('aria-label') || '').replace(/\\\\s+/g, ' ').trim().slice(0, 250),
                    href: el.href || null,
                    role: el.getAttribute('role')
                }))"""
            )
            await home_page.close()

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
