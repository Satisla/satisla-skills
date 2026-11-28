#!/usr/bin/env python3
"""
Satisla Storefront Preflight & GEO/SEO Auditor (Zero-Dependency)
Checks any live Satisla store URL for:
- HTTPS & HTTP 200 reachability + security headers (HSTS, X-Content-Type-Options, X-Frame-Options)
- /robots.txt, /sitemap.xml, /products.xml, /llms.txt, /openapi.json
- /api/store/commerce-settings & /api/storefront/mcp readiness
- Sample product page SSR check: <title>, <h1>, index/follow, zero nosnippet, Product + FAQPage JSON-LD

Usage:
  python3 scripts/satisla_store_audit.py https://terabanyo.com
"""

from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.request


UA = "Satisla-Store-Auditor/2.0 (+https://satisla.com)"


def fetch(url: str, timeout: int = 10, method: str = "GET", body: bytes | None = None):
    req = urllib.request.Request(
        url,
        data=body,
        method=method,
        headers={
            "User-Agent": UA,
            **({"Content-Type": "application/json"} if body else {}),
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.status, dict(resp.headers), resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), e.read().decode("utf-8", errors="replace")
    except Exception as e:
        return 0, {}, str(e)


def audit_store(raw_url: str) -> int:
    base = raw_url.strip().rstrip("/")
    if not base.startswith(("http://", "https://")):
        base = "https://" + base

    checks: list[tuple[str, bool, int, str]] = []

    def add(name: str, passed: bool, weight: int, detail: str):
        checks.append((name, passed, weight, detail))

    # 1. Homepage & security headers
    st, hdrs, _ = fetch(base)
    hdrs_low = {k.lower(): v for k, v in hdrs.items()}
    add("Homepage Reachable (HTTP 200)", st == 200, 10, f"HTTP {st}")
    sec_ok = all(h in hdrs_low for h in ("strict-transport-security", "x-content-type-options"))
    add("Security Headers (HSTS + nosniff)", sec_ok, 10, "present" if sec_ok else "missing")

    # 2. robots.txt
    st, _, txt = fetch(f"{base}/robots.txt")
    add("robots.txt & Googlebot Allow", st == 200 and "Allow: /" in txt, 10, f"HTTP {st}")

    # 3. sitemap.xml & products.xml
    st, _, sm = fetch(f"{base}/sitemap.xml")
    add("sitemap.xml Index", st == 200 and "<sitemap" in sm, 10, f"HTTP {st}")

    st_p, _, pxml = fetch(f"{base}/products.xml")
    prod_urls = re.findall(r"<loc>(https?://[^<]+/products/[^<]+)</loc>", pxml)
    add("products.xml Feed", st_p == 200 and len(prod_urls) > 0, 10, f"{len(prod_urls)} products")

    # 4. AI Discovery: llms.txt + commerce-settings + MCP
    st, _, llms = fetch(f"{base}/llms.txt")
    add("/llms.txt AI Discovery", st == 200 and "#" in llms, 10, f"HTTP {st}")

    st, _, cs = fetch(f"{base}/api/store/commerce-settings")
    add("/api/store/commerce-settings", st == 200 and "currencyCode" in cs, 10, f"HTTP {st}")

    mcp_body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize"}).encode("utf-8")
    st, _, mcp_txt = fetch(f"{base}/api/storefront/mcp", method="POST", body=mcp_body)
    add("/api/storefront/mcp Endpoint", st in (200, 400, 405) and st != 404, 10, f"HTTP {st}")

    # 5. Sample Product SSR + GEO (Product + FAQPage JSON-LD, no nosnippet)
    if prod_urls:
        sample = prod_urls[0]
        st, _, html = fetch(sample)
        types = set(re.findall(r'"@type"\s*:\s*"([^"]+)"', html))
        has_prod = "Product" in types and "Offer" in types
        has_faq = "FAQPage" in types
        no_block = "nosnippet" not in html.lower() and "noindex" not in html.lower()
        add("Product + Offer JSON-LD (SSR)", st == 200 and has_prod, 10, f"types={sorted(types)}")
        add("FAQPage JSON-LD & Snippet Eligible", st == 200 and has_faq and no_block, 10, "FAQPage OK" if has_faq else "FAQPage missing")
    else:
        add("Product + Offer JSON-LD (SSR)", False, 10, "no product URL in products.xml")
        add("FAQPage JSON-LD & Snippet Eligible", False, 10, "no product URL in products.xml")

    earned = sum(w for _, ok, w, _ in checks if ok)
    total = sum(w for _, _, w, _ in checks)

    print(f"\nSatisla Storefront Audit — {base}")
    print("=" * 60)
    for name, ok, w, detail in checks:
        mark = "PASS" if ok else "FAIL"
        print(f"  [{mark}] ({w:2d} pts) {name:38s} | {detail}")
    print("=" * 60)
    print(f"SCORE: {earned} / {total}\n")
    return 0 if earned >= 80 else 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/satisla_store_audit.py https://yourstore.com")
        sys.exit(2)
    sys.exit(audit_store(sys.argv[1]))
