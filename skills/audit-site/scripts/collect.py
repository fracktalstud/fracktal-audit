#!/usr/bin/env python3
"""Collecte deterministe pour audit-site (fracktal-audit).

Usage:
    python3 collect.py https://exemple.fr [--psi-key CLE] [--no-psi]

Sort un JSON unique sur stdout. Python 3 stdlib uniquement.
Toutes les erreurs sont non fatales : les champs manquants valent null
et sont listes dans "errors".
"""

import json
import re
import ssl
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser

TIMEOUT = 20
UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36 "
      "fracktal-audit/0.1")

ERRORS = []
_SSL = {"ctx": ssl.create_default_context(), "fallback_done": False}


def _open(req, timeout, redirect=True):
    """urlopen avec repli SSL non vérifié (Python macOS sans certificats CA)."""
    handlers = [urllib.request.HTTPSHandler(context=_SSL["ctx"])]
    if not redirect:
        handlers.append(NoRedirect())
    opener = urllib.request.build_opener(*handlers)
    try:
        return opener.open(req, timeout=timeout)
    except urllib.error.URLError as e:
        if isinstance(getattr(e, "reason", None), ssl.SSLCertVerificationError) \
                and not _SSL["fallback_done"]:
            _SSL["fallback_done"] = True
            _SSL["ctx"] = ssl._create_unverified_context()
            ERRORS.append("ssl: certificats CA locaux absents, verification TLS "
                          "desactivee pour cet audit (donnees publiques uniquement)")
            return _open(req, timeout, redirect=redirect)
        raise


def fetch(url, method="GET", max_bytes=2_000_000):
    """Retourne (status, final_url, headers, body_bytes, redirect_chain)."""
    chain = []
    current = url
    for _ in range(6):
        req = urllib.request.Request(current, method=method, headers={"User-Agent": UA})
        try:
            resp = _open(req, TIMEOUT, redirect=False)
            body = resp.read(max_bytes) if method == "GET" else b""
            return resp.status, current, dict(resp.headers), body, chain
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308):
                loc = e.headers.get("Location", "")
                nxt = urllib.parse.urljoin(current, loc)
                chain.append({"from": current, "to": nxt, "status": e.code})
                current = nxt
                continue
            return e.code, current, dict(e.headers or {}), b"", chain
    return None, current, {}, b"", chain


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self._in_title = False
        self._in_body = False
        self._skip = 0  # dans <script>/<style>
        self.metas = {}
        self.canonical = None
        self.headings = []          # [(niveau, texte)]
        self._h_level = None
        self._h_buf = []
        self.images = []            # [{src, alt}]
        self.jsonld_types = []
        self._in_jsonld = False
        self._jsonld_buf = []
        self.lang = None
        self.text_chars = 0
        self.links_click_here = 0
        self._in_a = False
        self._a_buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title":
            self._in_title = True
        elif tag == "meta":
            name = (a.get("name") or a.get("property") or "").lower()
            if name:
                self.metas[name] = a.get("content", "")
        elif tag == "link" and (a.get("rel") or "").lower() == "canonical":
            self.canonical = a.get("href")
        elif tag == "body":
            self._in_body = True
        elif tag in ("script", "style", "noscript"):
            self._skip += 1
            if tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
                self._in_jsonld = True
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._h_level = int(tag[1])
            self._h_buf = []
        elif tag == "img":
            self.images.append({"src": a.get("src") or a.get("data-src") or "",
                                "alt": a.get("alt")})
        elif tag == "a":
            self._in_a = True
            self._a_buf = []

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag in ("script", "style", "noscript"):
            if tag == "script" and self._in_jsonld:
                self._in_jsonld = False
                raw = "".join(self._jsonld_buf).strip()
                self._jsonld_buf = []
                try:
                    data = json.loads(raw)
                    items = data if isinstance(data, list) else [data]
                    for it in items:
                        if isinstance(it, dict):
                            t = it.get("@type")
                            graph = it.get("@graph", [])
                            if t:
                                self.jsonld_types.extend(t if isinstance(t, list) else [t])
                            for g in graph:
                                gt = g.get("@type") if isinstance(g, dict) else None
                                if gt:
                                    self.jsonld_types.extend(gt if isinstance(gt, list) else [gt])
                except Exception:
                    self.jsonld_types.append("(JSON-LD invalide)")
            self._skip = max(0, self._skip - 1)
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6") and self._h_level:
            self.headings.append((self._h_level, " ".join("".join(self._h_buf).split())[:120]))
            self._h_level = None
        elif tag == "a" and self._in_a:
            self._in_a = False
            txt = " ".join("".join(self._a_buf).split()).lower()
            if txt in ("cliquez ici", "click here", "ici", "en savoir plus"):
                self.links_click_here += 1

    def handle_data(self, data):
        if self._in_jsonld:
            self._jsonld_buf.append(data)
            return
        if self._in_title:
            self.title += data
        if self._h_level:
            self._h_buf.append(data)
        if self._in_a:
            self._a_buf.append(data)
        if self._in_body and self._skip == 0:
            self.text_chars += len(data.strip())


def check_variants(base):
    """Teste les 4 variantes http(s)/www et retourne leurs statuts."""
    p = urllib.parse.urlparse(base)
    host = p.netloc.replace("www.", "")
    out = {}
    for scheme in ("http", "https"):
        for h in (host, "www." + host):
            u = f"{scheme}://{h}/"
            try:
                status, final, _, _, chain = fetch(u, method="HEAD")
                out[u] = {"status": status, "final": final, "redirects": len(chain)}
            except Exception as e:
                out[u] = {"status": None, "error": str(e)[:120]}
    return out


def head_size(url):
    try:
        status, _, headers, _, _ = fetch(url, method="HEAD")
        cl = headers.get("Content-Length")
        return int(cl) if cl and status == 200 else None
    except Exception:
        return None


def psi(url, key):
    api = ("https://www.googleapis.com/pagespeedonline/v5/runPagespeed?"
           + urllib.parse.urlencode({"url": url, "strategy": "mobile"})
           + "&category=performance&category=accessibility&category=seo")
    if key:
        api += "&key=" + key
    req = urllib.request.Request(api, headers={"User-Agent": UA})
    with _open(req, 90) as r:
        data = json.loads(r.read())
    out = {"field": None, "lab": {}, "scores": {}, "audits": {}}
    le = data.get("loadingExperience", {})
    if le.get("metrics"):
        m = le["metrics"]
        out["field"] = {
            "lcp_ms": m.get("LARGEST_CONTENTFUL_PAINT_MS", {}).get("percentile"),
            "cls_x100": m.get("CUMULATIVE_LAYOUT_SHIFT_SCORE", {}).get("percentile"),
            "inp_ms": m.get("INTERACTION_TO_NEXT_PAINT", {}).get("percentile"),
        }
    lr = data.get("lighthouseResult", {})
    for cat, obj in (lr.get("categories") or {}).items():
        out["scores"][cat] = round((obj.get("score") or 0) * 100)
    audits = lr.get("audits", {})
    for aid in ("largest-contentful-paint", "cumulative-layout-shift",
                "total-blocking-time", "total-byte-weight", "modern-image-formats",
                "color-contrast"):
        a = audits.get(aid)
        if a:
            out["audits"][aid] = {
                "score": a.get("score"),
                "numericValue": a.get("numericValue"),
                "displayValue": a.get("displayValue"),
            }
    return out


def main():
    args = sys.argv[1:]
    if not args:
        print(json.dumps({"error": "usage: collect.py URL [--psi-key CLE] [--no-psi]"}))
        sys.exit(1)
    url = args[0]
    if not url.startswith("http"):
        url = "https://" + url
    psi_key = None
    do_psi = "--no-psi" not in args
    if "--psi-key" in args:
        psi_key = args[args.index("--psi-key") + 1]

    result = {"url": url, "tool": "fracktal-audit/collect.py 0.1.0", "errors": ERRORS}

    # Page d'accueil
    try:
        status, final, headers, body, chain = fetch(url)
        html = body.decode("utf-8", errors="replace")
        p = PageParser()
        p.feed(html)
        imgs_with_alt = sum(1 for i in p.images if (i["alt"] or "").strip())
        result["home"] = {
            "status": status, "final_url": final, "redirect_chain": chain,
            "html_bytes": len(body),
            "title": p.title.strip()[:200],
            "meta_description": p.metas.get("description", "")[:300],
            "meta_robots": p.metas.get("robots"),
            "viewport": p.metas.get("viewport"),
            "canonical": p.canonical,
            "lang": p.lang,
            "h1": [t for lv, t in p.headings if lv == 1],
            "headings": [{"level": lv, "text": t} for lv, t in p.headings[:40]],
            "images_total": len(p.images),
            "images_with_alt": imgs_with_alt,
            "jsonld_types": sorted(set(p.jsonld_types)),
            "text_chars_no_js": p.text_chars,
            "vague_links": p.links_click_here,
        }
        # Poids des 5 premieres images
        sizes = []
        for img in p.images[:8]:
            src = urllib.parse.urljoin(final, img["src"]) if img["src"] else None
            if src and src.startswith("http"):
                s = head_size(src)
                if s:
                    sizes.append({"src": src[-80:], "bytes": s})
        result["home"]["image_sizes"] = sorted(sizes, key=lambda x: -x["bytes"])[:5]
    except Exception as e:
        ERRORS.append(f"home: {e}")

    # Variantes http/https/www
    try:
        result["variants"] = check_variants(url)
    except Exception as e:
        ERRORS.append(f"variants: {e}")

    # robots.txt et sitemap
    try:
        origin = urllib.parse.urlparse(result.get("home", {}).get("final_url", url))
        base = f"{origin.scheme}://{origin.netloc}"
        status, _, _, body, _ = fetch(base + "/robots.txt")
        robots = body.decode("utf-8", errors="replace") if status == 200 else ""
        sitemaps = re.findall(r"(?im)^sitemap:\s*(\S+)", robots)
        disallow_all = bool(re.search(r"(?im)^user-agent:\s*\*\s*(?:\r?\n(?!user-agent).*)*?^disallow:\s*/\s*$", robots))
        result["robots"] = {"present": status == 200, "disallow_all_star": disallow_all,
                            "sitemaps_declared": sitemaps, "raw_first_lines": robots[:600]}
        sm_url = sitemaps[0] if sitemaps else base + "/sitemap.xml"
        s_status, _, _, s_body, _ = fetch(sm_url)
        urls_count = len(re.findall(r"<loc>", s_body.decode("utf-8", errors="replace"))) if s_status == 200 else 0
        result["sitemap"] = {"url": sm_url, "present": s_status == 200, "loc_count": urls_count}
    except Exception as e:
        ERRORS.append(f"robots/sitemap: {e}")

    # PageSpeed Insights
    if do_psi:
        try:
            result["psi"] = psi(result.get("home", {}).get("final_url", url), psi_key)
        except Exception as e:
            hint = ""
            if "429" in str(e) and not psi_key:
                hint = (" (quota public sature : reessayer dans quelques minutes, ou "
                        "passer une cle API gratuite via --psi-key, voir "
                        "https://developers.google.com/speed/docs/insights/v5/get-started)")
            ERRORS.append(f"psi: {e}{hint}")
            result["psi"] = None

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
