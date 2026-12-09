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
          target: el.tagName === 'A' ? el.getAttribute('target') : null,
          title: el.getAttribute('title'),
          aria_label: el.getAttribute('aria-label'),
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

            # Click the exact public Cofinancing link exposed by the e-Gestor
            # SIAPS menu. The sibling link is the separate practices-assistance
            # module and must never be used as a C5 source.
            cofinancing_link = page.locator('a[href="https://siaps.saude.gov.br/publico"]')
            result["cofinancing_link_count"] = await cofinancing_link.count()
            result["cofinancing_link_details"] = await cofinancing_link.evaluate_all(
                """els => els.map(a => ({
                    href: a.href,
                    target: a.target || null,
                    title: a.title || null,
                    ariaLabel: a.getAttribute('aria-label'),
                    parentText: (a.parentElement?.innerText || '').replace(/\\s+/g, ' ').trim().slice(0, 500),
                    outerHTML: a.outerHTML.slice(0, 1200)
                }))"""
            )
            if await cofinancing_link.count():
                target_value = await cofinancing_link.first.get_attribute("target")
                try:
                    if target_value == "_blank":
                        async with page.expect_popup(timeout=12000) as popup_info:
                            await cofinancing_link.first.click()
                        cofinancing_page = await popup_info.value
                    else:
                        await cofinancing_link.first.click()
                        cofinancing_page = page

                    await cofinancing_page.wait_for_load_state("domcontentloaded", timeout=timeout_ms)
                    await cofinancing_page.wait_for_timeout(6500)
                    cofinancing_snapshot = await inspect_page(cofinancing_page)
                    result["cofinancing_public_dashboard_url"] = safe_url(cofinancing_page.url)
                    snapshots.append({
                        "step": "click_public_cofinancing_link",
                        "page": cofinancing_snapshot,
                    })

                    # Inspect the official public application bundle on the page
                    # actually opened by the Cofinancing link, not the e-Gestor parent.
                    result["public_bundle_method_excerpts"] = await cofinancing_page.evaluate("""async () => {
                      const assets = performance.getEntriesByType('resource')
                        .map(x => x.name)
                        .filter(url => url.startsWith('https://siaps.saude.gov.br/') &&
                          url.includes('/main.') && url.endsWith('.js'))
                        .slice(0, 5);
                      const excerpts = [];
                      const patterns = [
                        'getAvaliacaoQuadrimestre',
                        'indicador-quadrimestre/filtro',
                        'apiConsolidadoUrl',
                        'apiDownloadRestritoUrl',
                        'baixarAvaliacaoQuadrimestre',
                        'getAllIndicadoresQualidade',
                        'fetchDadosConsolidado',
                        'filtroPublicoConsolidado',
                        'classificacaoFinalComponente',
                        'getFiltroComponentes',
                        'componente/indicador-quadrimestre/geral',
                        'indicadoresQualidade',
                        'filtros/competencias/ativas',
                        'painel-avaliacao-quadrimestre'
                      ];
                      for (const url of assets) {
                        try {
                          const response = await fetch(url);
                          if (!response.ok) continue;
                          const source = await response.text();
                          for (const pattern of patterns) {
                            let index = source.indexOf(pattern);
                            let count = 0;
                            while (index >= 0 && count < 5 && excerpts.length < 50) {
                              excerpts.push({
                                pattern,
                                asset: url.split('/').pop(),
                                offset: index,
                                excerpt: source.slice(Math.max(0, index - 1800), Math.min(source.length, index + 3200))
                                  .replace(/\\s+/g, ' ')
                                  .slice(0, 4800)
                              });
                              index = source.indexOf(pattern, index + pattern.length);
                              count++;
                            }
                          }
                        } catch (_) { /* keep other assets */ }
                      }
                      return {asset_count: assets.length, excerpts};
                    }""")

                    # The public consolidated panel uses homologated quadrimesters,
                    # not the monthly "ativas" competence list.
                    result["public_homologated_quadrimesters"] = await cofinancing_page.evaluate("""async () => {
                      const url = 'https://apisiaps.saude.gov.br/api/public/filtros/competencias';
                      const controller = new AbortController();
                      const timer = setTimeout(() => controller.abort(), 12000);
                      try {
                        const response = await fetch(url, {signal: controller.signal});
                        const contentType = response.headers.get('content-type') || '';
                        const payload = await response.json();
                        const rows = Array.isArray(payload) ? payload : (payload?.data || []);
                        return {
                          status: response.status,
                          contentType,
                          count: rows.length,
                          keys: rows[0] ? Object.keys(rows[0]).sort() : [],
                          options: rows.map(x => ({
                            nuQuadrimestre: x.nuQuadrimestre ?? x.nuCompetencia ?? null,
                            competencia: x.competencia ?? null,
                            label: x.noCompetencia ?? x.label ?? null
                          })).filter(x => x.nuQuadrimestre)
                        };
                      } catch (error) {
                        return {error: String(error).slice(0, 500)};
                      } finally { clearTimeout(timer); }
                    }""")

                    result["public_c5_indicator_catalogue"] = await cofinancing_page.evaluate("""async () => {
                      const url = 'https://apisiaps.saude.gov.br/api/public/filtros/componentes';
                      const controller = new AbortController();
                      const timer = setTimeout(() => controller.abort(), 12000);
                      try {
                        const response = await fetch(url, {signal: controller.signal});
                        const payload = await response.json();
                        const blocks = Array.isArray(payload) ? payload : (payload?.data || []);
                        return {
                          status: response.status,
                          blocks: blocks.map(b => ({
                            identificador: b.identificador,
                            componente: b.noComponente,
                            indicators: (b.equipesAvaliadas || []).flatMap(eq =>
                              (eq.indicadores || []).map(ind => ({
                                coTipoIndicador: ind.coTipoIndicador,
                                codigo: ind.codigo,
                                noIndicador: ind.noIndicador,
                                noDimensao: ind.noDimensao
                              }))
                            )
                          }))
                        };
                      } catch (error) {
                        return {error: String(error).slice(0, 500)};
                      } finally { clearTimeout(timer); }
                    }""")

                    # Obtain the public territorial catalogues used by the SIAPS UI.
                    result["public_uf_catalogue"] = await cofinancing_page.evaluate("""async () => {
                      const controller = new AbortController();
                      const timer = setTimeout(() => controller.abort(), 12000);
                      try {
                        const response = await fetch('https://apisiaps.saude.gov.br/uf/', {signal: controller.signal});
                        const payload = await response.json();
                        const rows = Array.isArray(payload) ? payload : (payload?.data || []);
                        return {
                          status: response.status,
                          count: rows.length,
                          sample: rows.slice(0, 4),
                          selectedSP: rows.filter(x =>
                            (x.sgUf || x.sgUF || x.sigla || '').toUpperCase() === 'SP')
                        };
                      } catch (error) {
                        return {error: String(error).slice(0, 500)};
                      } finally { clearTimeout(timer); }
                    }""")

                    result["public_sp_municipality_catalogue"] = await cofinancing_page.evaluate("""async () => {
                      const controller = new AbortController();
                      const timer = setTimeout(() => controller.abort(), 12000);
                      try {
                        const ufResponse = await fetch('https://apisiaps.saude.gov.br/uf/', {signal: controller.signal});
                        const ufPayload = await ufResponse.json();
                        const ufs = Array.isArray(ufPayload) ? ufPayload : (ufPayload?.data || []);
                        const sp = ufs.find(x =>
                          (x.sgUf || x.sgUF || x.sigla || '').toUpperCase() === 'SP');
                        if (!sp) return {error: 'SP not found in public UF catalogue', ufSample: ufs.slice(0,3)};
                        const ufCode = sp.coUf ?? sp.coUF ?? sp.codigo ?? sp.id;
                        const url = 'https://apisiaps.saude.gov.br/uf/' + encodeURIComponent(sp.sgUf || sp.sgUF || sp.sigla || 'SP') + '/municipios';
                        const response = await fetch(url, {signal: controller.signal});
                        const payload = await response.json();
                        const rows = Array.isArray(payload) ? payload : (payload?.data || []);
                        const saoPaulo = rows.find(x =>
                          String(x.coMunicipioIbge ?? x.coMunicipio ?? x.codigo ?? '') === '355030' ||
                          (x.noMunicipio || x.nome || '').normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase() === 'sao paulo');
                        return {
                          status: response.status,
                          url,
                          stateRow: sp,
                          count: rows.length,
                          keys: rows[0] ? Object.keys(rows[0]).sort() : [],
                          saoPaulo,
                          firstRows: rows.slice(0,3)
                        };
                      } catch (error) {
                        return {error: String(error).slice(0, 500)};
                      } finally { clearTimeout(timer); }
                    }""")

                    result["public_c5_endpoint_test"] = await cofinancing_page.evaluate("""async () => {
                      const base = 'https://apisiaps.saude.gov.br/api/public/componente/indicador-quadrimestre/geral';
                      const controller = new AbortController();
                      const timer = setTimeout(() => controller.abort(), 25000);
                      try {
                        const params = new URLSearchParams();
                        params.append('nuQuadrimestre', '2026Q2');
                        params.append('indicadores', '104');
                        const nationalUrl = base + '?' + params.toString();

                        const cityParams = new URLSearchParams(params);
                        cityParams.append('uf', 'SP');
                        cityParams.append('coMunicipioIbge', '3550308');
                        const cityUrl = base + '?' + cityParams.toString();

                        const [nationalResponse, cityResponse] = await Promise.all([
                          fetch(nationalUrl, {signal: controller.signal}),
                          fetch(cityUrl, {signal: controller.signal})
                        ]);

                        const summarize = async response => {
                          const contentType = response.headers.get('content-type') || '';
                          const text = await response.text();
                          let payload = null;
                          try { payload = JSON.parse(text); } catch (_) {}

                          const forbidden = [];
                          const arrays = [];
                          const scan = (value, path='') => {
                            if (Array.isArray(value)) {
                              arrays.push({path, count: value.length, sampleKeys: value[0] && typeof value[0] === 'object' ? Object.keys(value[0]).sort() : []});
                              value.slice(0, 2).forEach((item, index) => scan(item, path + '[' + index + ']'));
                              return;
                            }
                            if (value && typeof value === 'object') {
                              for (const [key, child] of Object.entries(value)) {
                                if (/cpf|cns|patient|nomePaciente|nascimento|prontuario|coCnes|coEquipe|(^|[._])ine($|[._])|cnes|noEquipe|nomeEquipe/i.test(key)) {
                                  forbidden.push(path + '.' + key);
                                }
                                scan(child, path + '.' + key);
                              }
                            }
                          };
                          scan(payload);

                          const safeField = key =>
                            /municip|ibge|quadrimestre|competencia|indicador|classific|conceito|quantidade|total|score|percent|tipoEquipe|origem|valor|codigo/i.test(key) &&
                            !/cpf|cns|patient|prontuario|cnes|ine|coEquipe|noEquipe/i.test(key);
                          const safeSample = value => {
                            if (Array.isArray(value)) return value.slice(0, 2).map(safeSample);
                            if (value && typeof value === 'object') {
                              return Object.fromEntries(Object.entries(value).filter(([key]) => safeField(key)).slice(0, 25).map(([key, child]) => [key, safeSample(child)]));
                            }
                            return typeof value === 'string' || typeof value === 'number' || typeof value === 'boolean' || value === null ? value : undefined;
                          };

                          return {
                            status: response.status,
                            contentType,
                            responseBytes: text.length,
                            payloadKind: Array.isArray(payload) ? 'array' : typeof payload,
                            payloadKeys: payload && !Array.isArray(payload) && typeof payload === 'object' ? Object.keys(payload).sort() : [],
                            arrays: arrays.slice(0, 30),
                            forbiddenFieldPaths: [...new Set(forbidden)].slice(0, 50),
                            safeForAggregateAnalysis: response.ok && text.length > 0 && forbidden.length === 0 && arrays.length > 0,
                            safePreview: safeSample(payload),
                            errorBody: response.ok ? undefined : text.slice(0, 1200)
                          };
                        };

                        return {
                          period: '2026Q2',
                          indicator: {coTipoIndicador: 104, code: 'C5', label: 'Cuidado da pessoa com Hipertensão'},
                          national: {url: base + '?nuQuadrimestre=2026Q2&indicadores=104', ...(await summarize(nationalResponse))},
                          municipalityTest: {url: base + '?nuQuadrimestre=2026Q2&indicadores=104&uf=SP&coMunicipioIbge=3550308', ...(await summarize(cityResponse))}
                        };
                      } catch (error) {
                        return {error: String(error).slice(0, 1200)};
                      } finally { clearTimeout(timer); }
                    }""")

                    result["public_c5_filter_catalogue"] = await cofinancing_page.evaluate("""async () => {
                      const url = 'https://apisiaps.saude.gov.br/api/public/componente/indicador-quadrimestre/filtro';
                      try {
                        const response = await fetch(url, {method: 'GET'});
                        const contentType = response.headers.get('content-type') || '';
                        const text = await response.text();
                        let payload = null;
                        try { payload = JSON.parse(text); } catch (_) {}
                        const describe = (value) => {
                          if (Array.isArray(value)) return {
                            kind: 'array',
                            length: value.length,
                            first: value.slice(0, 3)
                          };
                          if (value && typeof value === 'object') return {
                            kind: 'object',
                            keys: Object.keys(value),
                            preview: Object.fromEntries(Object.entries(value).slice(0, 20))
                          };
                          return {kind: typeof value, value};
                        };
                        return {
                          url,
                          status: response.status,
                          contentType,
                          responseBytes: text.length,
                          body: payload === null ? text.slice(0, 1200) : describe(payload)
                        };
                      } catch (error) {
                        return {url, error: String(error).slice(0, 500)};
                      }
                    }""")

                    if cofinancing_page is not page:
                        await cofinancing_page.close()
                except Exception as exc:
                    result["cofinancing_click_error"] = f"{type(exc).__name__}: {str(exc)[:500]}"

            # Open the explicit public quarterly assessment route. The generic
            # /publico path currently redirects to the separate practices module.
            assessment_page = await context.new_page()
            assessment_page.set_default_timeout(timeout_ms)
            assessment_page.on("request", on_request)
            assessment_page.on("response", on_response)
            await assessment_page.goto(
                "https://siaps.saude.gov.br/publico/painel-avaliacao-quadrimestre",
                wait_until="domcontentloaded",
                timeout=timeout_ms,
            )
            await assessment_page.wait_for_timeout(6500)
            result["public_quadrimester_assessment_url"] = safe_url(assessment_page.url)
            snapshots.append({
                "step": "direct_open_public_quadrimester_assessment",
                "page": await inspect_page(assessment_page),
            })
            result["assessment_public_requests"] = [
                item for item in requests
                if any(token in item.get("url", "").lower() for token in (
                    "indicador-quadrimestre", "filtros/competencias",
                    "filtros/componentes", "/uf/", "componente/qualidade"
                ))
            ][-100:]
            result["assessment_public_responses"] = [
                item for item in responses
                if any(token in item.get("url", "").lower() for token in (
                    "indicador-quadrimestre", "filtros/competencias",
                    "filtros/componentes", "/uf/", "componente/qualidade"
                ))
            ][-100:]
            await assessment_page.close()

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

            # Take a passive snapshot of the SIAPS public home page only.
            home_page = await context.new_page()
            home_page.set_default_timeout(timeout_ms)
            home_page.on("request", on_request)
            home_page.on("response", on_response)
            await home_page.goto("https://siaps.saude.gov.br/", wait_until="domcontentloaded", timeout=timeout_ms)
            await home_page.wait_for_timeout(2500)
            snapshots.append({
                "step": "siaps_home_page_passive",
                "page": await inspect_page(home_page),
            })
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
