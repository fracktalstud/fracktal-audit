#!/usr/bin/env python3
"""Collecte deterministe pour audit-migration (fracktal-audit).

Usage:
    python3 collect_migration.py https://exemple.fr

Sort un JSON unique sur stdout. Python 3 stdlib uniquement.
Erreurs non fatales : champs null + liste "errors".
"""

import json
import re
import ssl
import sys
import urllib.parse
import urllib.request

TIMEOUT = 20
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36 "
      "fracktal-audit/0.1")

ERRORS = []
_SSL = {"ctx": ssl.create_default_context(), "fallback_done": False}

SIGNATURES = [
    ("WordPress", [r"wp-content/", r"wp-includes/", r"wp-json"]),
    ("Wix", [r"wixstatic\.com", r"wix\.com", r"X-Wix"]),
    ("Squarespace", [r"squarespace\.com", r"static1\.squarespace"]),
    ("Shopify", [r"cdn\.shopify\.com", r"myshopify\.com"]),
    ("Webflow", [r"website-files\.com", r"webflow\.io", r'data-wf-page']),
    ("Framer", [r"framerusercontent\.com", r'data-framer']),
    ("Jimdo", [r"jimdo"]),
    ("Drupal", [r"/sites/default/files", r"Drupal"]),
    ("Joomla", [r"/media/jui/", r"Joomla"]),
    ("PrestaShop", [r"var prestashop", r"/modules/ps_", r"prestashop\.\w+/(?:js|css)"]),
    ("Hubspot", [r"hs-scripts\.com", r"hs-analytics", r"_hsq\b"]),
]


def get(url, max_bytes=2_000_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=_SSL["ctx"]))
    try:
        with opener.open(req, timeout=TIMEOUT) as r:
            return r.status, r.geturl(), dict(r.headers), r.read(max_bytes)
    except urllib.error.URLError as e:
        if isinstance(getattr(e, "reason", None), ssl.SSLCertVerificationError) \
                and not _SSL["fallback_done"]:
            _SSL["fallback_done"] = True
            _SSL["ctx"] = ssl._create_unverified_context()
            ERRORS.append("ssl: certificats CA locaux absents, verification TLS "
                          "desactivee pour cet audit (donnees publiques uniquement)")
            return get(url, max_bytes)
        raise


def get_ok(url, max_bytes=2_000_000):
    try:
        return get(url, max_bytes)
    except urllib.error.HTTPError as e:
        return e.code, url, dict(e.headers or {}), b""


def detect_platform(html, headers):
    blob = html + " ".join(f"{k}: {v}" for k, v in headers.items())
    hits = []
    for name, patterns in SIGNATURES:
        if any(re.search(p, blob, re.I) for p in patterns):
            hits.append(name)
    generator = None
    m = re.search(r'<meta[^>]+name=["\']generator["\'][^>]+content=["\']([^"\']+)', html, re.I)
    if m:
        generator = m.group(1)
        for name, _ in SIGNATURES:
            if name.lower() in generator.lower() and name not in hits:
                hits.append(name)
    return {"detected": hits or ["inconnue"], "generator_meta": generator}


def wp_details(base, html):
    """Signes d'age specifiques WordPress (version, theme, extensions visibles)."""
    out = {}
    m = re.search(r'content=["\']WordPress ([\d.]+)', html, re.I)
    if m:
        out["version_visible"] = m.group(1)
    themes = sorted(set(re.findall(r"wp-content/themes/([a-z0-9_-]+)/", html, re.I)))
    plugins = sorted(set(re.findall(r"wp-content/plugins/([a-z0-9_-]+)/", html, re.I)))
    out["theme"] = themes[:3]
    out["plugins_visibles"] = plugins[:15]
    out["plugins_count_visible"] = len(plugins)
    status, _, _, _ = get_ok(base + "/wp-json/")
    out["api_ouverte"] = status == 200
    return out


def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "usage: collect_migration.py URL"}))
        sys.exit(1)
    url = sys.argv[1]
    if not url.startswith("http"):
        url = "https://" + url

    result = {"url": url, "tool": "fracktal-audit/collect_migration.py 0.1.0",
              "errors": ERRORS}

    base = url.rstrip("/")
    html = ""
    try:
        status, final, headers, body = get(url)
        html = body.decode("utf-8", errors="replace")
        origin = urllib.parse.urlparse(final)
        base = f"{origin.scheme}://{origin.netloc}"
        result["home"] = {
            "status": status, "final_url": final,
            "https": final.startswith("https://"),
            "html_bytes": len(body),
            "scripts_count": len(re.findall(r"<script", html, re.I)),
            "css_links_count": len(re.findall(r'rel=["\']stylesheet', html, re.I)),
            "images_count": len(re.findall(r"<img", html, re.I)),
        }
        result["platform"] = detect_platform(html, headers)
        if "WordPress" in result["platform"]["detected"]:
            result["wordpress"] = wp_details(base, html)
    except Exception as e:
        ERRORS.append(f"home: {e}")

    # Volume via sitemap (avec descente d'un niveau si index)
    try:
        status, _, _, body = get_ok(base + "/robots.txt")
        robots = body.decode("utf-8", errors="replace") if status == 200 else ""
        sitemaps = re.findall(r"(?im)^sitemap:\s*(\S+)", robots)
        sm = sitemaps[0] if sitemaps else base + "/sitemap.xml"
        s, _, _, b = get_ok(sm)
        xml = b.decode("utf-8", errors="replace") if s == 200 else ""
        locs = [x.strip() for x in re.findall(r"<loc>([^<]+)</loc>", xml)]
        total = len(locs)
        if locs and all(".xml" in u for u in locs[:5]):
            total = 0
            for child in locs[:10]:
                cs, _, _, cb = get_ok(child)
                if cs == 200:
                    total += len(re.findall(r"<loc>", cb.decode("utf-8", errors="replace")))
        lastmods = re.findall(r"<lastmod>([^<]+)</lastmod>", xml)
        result["inventory"] = {
            "sitemap_url": sm, "sitemap_present": s == 200,
            "pages_estimees": total,
            "lastmod_latest": max((x[:10] for x in lastmods), default=None),
        }
    except Exception as e:
        ERRORS.append(f"sitemap: {e}")

    # Signes de vie du blog (chemins usuels)
    try:
        alive = {}
        for path in ("/blog", "/actualites", "/news", "/articles"):
            s, _, _, _ = get_ok(base + path, max_bytes=1)
            if s == 200:
                alive[path] = True
        result["blog_paths"] = alive
    except Exception as e:
        ERRORS.append(f"blog: {e}")

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
