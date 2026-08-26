#!/usr/bin/env python3
"""Collecte deterministe pour audit-geo (fracktal-audit).

Usage:
    python3 collect_geo.py https://exemple.fr

Sort un JSON unique sur stdout. Python 3 stdlib uniquement.
Erreurs non fatales : champs null + liste "errors".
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

AI_BOTS = ["GPTBot", "ChatGPT-User", "ClaudeBot", "Claude-Web", "anthropic-ai",
           "PerplexityBot", "Perplexity-User", "Google-Extended", "CCBot",
           "Bytespider", "Amazonbot", "Applebot-Extended", "meta-externalagent"]

ERRORS = []
_SSL = {"ctx": ssl.create_default_context(), "fallback_done": False}


def get(url, max_bytes=2_000_000):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    opener = urllib.request.build_opener(
        urllib.request.HTTPSHandler(context=_SSL["ctx"]))
    try:
        with opener.open(req, timeout=TIMEOUT) as r:
            return r.status, r.geturl(), r.read(max_bytes)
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
    """Comme get(), mais un statut HTTP d'erreur (404...) n'est pas une exception."""
    try:
        return get(url, max_bytes)
    except urllib.error.HTTPError as e:
        return e.code, url, b""


class TextParser(HTMLParser):
    """Extrait texte visible, JSON-LD et titres du HTML brut."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self._skip = 0
        self._in_jsonld = False
        self._jsonld_buf = []
        self.jsonld = []
        self.text_chars = 0
        self.headings = []
        self._h_level = None
        self._h_buf = []
        self.title = ""
        self._in_title = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style", "noscript"):
            self._skip += 1
            if tag == "script" and (a.get("type") or "").lower() == "application/ld+json":
                self._in_jsonld = True
        elif tag in ("h1", "h2", "h3"):
            self._h_level = int(tag[1])
            self._h_buf = []
        elif tag == "title":
            self._in_title = True

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript"):
            if tag == "script" and self._in_jsonld:
                self._in_jsonld = False
                raw = "".join(self._jsonld_buf).strip()
                self._jsonld_buf = []
                try:
                    self.jsonld.append(json.loads(raw))
                except Exception:
                    self.jsonld.append({"_error": "JSON-LD invalide", "_raw_head": raw[:200]})
            self._skip = max(0, self._skip - 1)
        elif tag in ("h1", "h2", "h3") and self._h_level:
            self.headings.append({"level": self._h_level,
                                  "text": " ".join("".join(self._h_buf).split())[:140]})
            self._h_level = None
        elif tag == "title":
            self._in_title = False

    def handle_data(self, data):
        if self._in_jsonld:
            self._jsonld_buf.append(data)
            return
        if self._in_title:
            self.title += data
        if self._h_level:
            self._h_buf.append(data)
        if self._skip == 0:
            self.text_chars += len(data.strip())


def parse_robots(robots):
    """Retourne, par crawler IA, la politique effective (allow/block/unspecified)."""
    blocks = {}
    current_agents = []
    seen_rule_for_current = False
    rules = {}  # agent -> list of (directive, path)
    for line in robots.splitlines():
        line = line.split("#")[0].strip()
        if not line or ":" not in line:
            continue
        key, _, val = line.partition(":")
        key, val = key.strip().lower(), val.strip()
        if key == "user-agent":
            if seen_rule_for_current:
                current_agents = []
                seen_rule_for_current = False
            current_agents.append(val)
            for a in current_agents:
                rules.setdefault(a, [])
        elif key in ("allow", "disallow"):
            seen_rule_for_current = True
            for a in current_agents:
                rules.setdefault(a, []).append((key, val))
    for bot in AI_BOTS:
        agent_key = None
        for a in rules:
            if a.lower() == bot.lower():
                agent_key = a
                break
        if agent_key is None:
            agent_key = "*" if "*" in rules else None
            source = "wildcard" if agent_key else "none"
        else:
            source = "explicit"
        if agent_key is None:
            blocks[bot] = {"policy": "allow", "source": "no robots rules"}
            continue
        disallow_all = any(d == "disallow" and p == "/" for d, p in rules[agent_key])
        allow_all = any(d == "allow" and p == "/" for d, p in rules[agent_key])
        policy = "block" if (disallow_all and not allow_all) else "allow"
        blocks[bot] = {"policy": policy, "source": source}
    return blocks


def extract_types(jsonld):
    types, same_as = [], []
    def walk(node):
        if isinstance(node, dict):
            t = node.get("@type")
            if t:
                types.extend(t if isinstance(t, list) else [t])
            sa = node.get("sameAs")
            if sa:
                same_as.extend(sa if isinstance(sa, list) else [sa])
            for v in node.values():
                walk(v)
        elif isinstance(node, list):
            for v in node:
                walk(v)
    walk(jsonld)
    return sorted(set(types)), sorted(set(same_as))


def main():
    if len(sys.argv) < 2:
        print(json.dumps({"error": "usage: collect_geo.py URL"}))
        sys.exit(1)
    url = sys.argv[1]
    if not url.startswith("http"):
        url = "https://" + url

    result = {"url": url, "tool": "fracktal-audit/collect_geo.py 0.1.0", "errors": ERRORS}

    # Home
    base = None
    try:
        status, final, body = get(url)
        html = body.decode("utf-8", errors="replace")
        p = TextParser()
        p.feed(html)
        origin = urllib.parse.urlparse(final)
        base = f"{origin.scheme}://{origin.netloc}"
        types, same_as = extract_types(p.jsonld)
        result["home"] = {
            "status": status, "final_url": final,
            "title": p.title.strip()[:200],
            "html_bytes": len(body),
            "text_chars_no_js": p.text_chars,
            "text_ratio_pct": round(100 * p.text_chars / max(1, len(body)), 1),
            "headings_h1_h3": p.headings[:30],
            "jsonld_types": types,
            "same_as": same_as,
        }
    except Exception as e:
        ERRORS.append(f"home: {e}")

    if base is None:
        base = url.rstrip("/")

    # robots.txt
    try:
        status, _, body = get_ok(base + "/robots.txt")
        robots = body.decode("utf-8", errors="replace") if status == 200 else ""
        result["robots"] = {
            "present": status == 200,
            "empty": status == 200 and not robots.strip(),
            "ai_bots": parse_robots(robots) if status == 200 else None,
            "sitemaps_declared": re.findall(r"(?im)^sitemap:\s*(\S+)", robots),
        }
    except Exception as e:
        ERRORS.append(f"robots: {e}")

    # llms.txt
    try:
        status, _, body = get_ok(base + "/llms.txt")
        txt = body.decode("utf-8", errors="replace") if status == 200 else ""
        looks_html = txt.lstrip()[:1].lower() == "<"
        present = status == 200 and not looks_html and len(txt.strip()) > 0
        result["llms_txt"] = {
            "present": present,
            "chars": len(txt) if present else 0,
            "link_count": len(re.findall(r"\]\(", txt)) if present else 0,
            "head": txt[:400] if present else None,
        }
    except Exception as e:
        ERRORS.append(f"llms_txt: {e}")

    # sitemap + lastmod
    try:
        sm = (result.get("robots", {}).get("sitemaps_declared") or [base + "/sitemap.xml"])[0]
        status, _, body = get_ok(sm)
        xml = body.decode("utf-8", errors="replace") if status == 200 else ""
        lastmods = re.findall(r"<lastmod>([^<]+)</lastmod>", xml)
        locs = [x.strip() for x in re.findall(r"<loc>([^<]+)</loc>", xml)]
        # Sitemap index : descendre d'un niveau pour obtenir des pages reelles
        if locs and all(".xml" in u for u in locs[:5]):
            s2, _, b2 = get_ok(locs[0])
            if s2 == 200:
                xml2 = b2.decode("utf-8", errors="replace")
                locs = [x.strip() for x in re.findall(r"<loc>([^<]+)</loc>", xml2)] or locs
        result["sitemap"] = {
            "url": sm, "present": status == 200,
            "loc_count": len(re.findall(r"<loc>", xml)),
            "loc_sample": locs[:15],
            "lastmod_count": len(lastmods),
            "lastmod_distinct": len(set(x[:10] for x in lastmods)),
            "lastmod_latest": max((x[:10] for x in lastmods), default=None),
        }
    except Exception as e:
        ERRORS.append(f"sitemap: {e}")

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
