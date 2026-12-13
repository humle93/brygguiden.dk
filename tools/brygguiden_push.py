#!/usr/bin/env python3
"""Brygguiden – udrulning af kladder til WordPress (roadmap 4.1, 6.2, 6.3).

Læser HTML-kladderne i drafts/genudskrivning/ og drafts/nye-sider/, finder
målsiden via slug og opretter eller opdaterer den via WordPress REST.

VIKTIGT: scriptet skriver ALTID kladder. Også når målsiden findes i forvejen.
Det følger repoets regel 1 ("altid kladde først"): en publiceret side må ikke
ændres af en automatisk kørsel. Publicering sker gennem broen med en signeret
godkendelse — se docs/BRIDGE-CONTRACT.md og tools/job_runner.py --publish.

Standard er TØR KØRSEL: intet skrives. Med --apply kræves WP_USER og
WP_APP_PASSWORD (applikationsadgangskode fra Brugere → Profil).

Brug:
    python3 tools/brygguiden_push.py              # rapport + tør kørsel
    python3 tools/brygguiden_push.py --min-words 0 --report-only
    WP_USER=... WP_APP_PASSWORD=... python3 tools/brygguiden_push.py --apply

Kolonner: fil, slug, handling, ord før → efter.
"--min-words 800" (standard) gør kørslen rød, hvis en kladde er under målet.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIRS = (ROOT / "drafts" / "genudskrivning", ROOT / "drafts" / "nye-sider")

sys.path.insert(0, str(ROOT / "tools"))
from sitegen.pages import unpublished_slugs  # noqa: E402

BASE = os.environ.get("WP_URL", "https://brygguiden.dk").rstrip("/")
API = f"{BASE}/wp-json/wp/v2"
USER = os.environ.get("WP_USER", "")
APP_PASSWORD = os.environ.get("WP_APP_PASSWORD", "")


# Al skrivning går gennem denne status. Den er ikke en parameter med vilje.
DRAFT_STATUS = "draft"


def request(path: str, *, method: str = "GET", payload: dict | None = None, auth: bool = True):
    url = path if path.startswith("http") else f"{API}{path}"
    headers = {"Accept": "application/json", "User-Agent": "brygguiden-push/1.0"}
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    if auth and USER and APP_PASSWORD:
        token = base64.b64encode(f"{USER}:{APP_PASSWORD}".encode()).decode("ascii")
        headers["Authorization"] = f"Basic {token}"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8") or "null")
    except urllib.error.HTTPError as err:
        return err.code, {"error": err.read().decode("utf-8", "replace")[:300]}
    except Exception as err:  # netværk
        return 0, {"error": str(err)}


HEADER_RE = re.compile(r"<!--(.*?)-->", re.S)
FIELD_RE = re.compile(r"^\s*([A-Za-z æøåÆØÅ-]+):\s*(.+)$", re.M)
AD_SLOT_RE = re.compile(r'\s*<div class="bg-ad-slot[^"]*"[^>]*>[\s\S]*?</div>')
AD_PUSH_RE = re.compile(r"\s*<script>\(adsbygoogle[\s\S]*?</script>")
AD_INS_RE = re.compile(r'\s*<ins class="adsbygoogle"[\s\S]*?</ins>')
IMG_SRC_RE = re.compile(r'src="/assets/img/([^"]+)"')


def draft_paths() -> list[Path]:
    paths: list[Path] = []
    for directory in DIRS:
        if directory.is_dir():
            paths.extend(sorted(directory.glob("*.html")))
    paths.extend(sorted((ROOT / "drafts").glob("0*.html")))
    return paths


def clean_for_wp(html: str) -> str:
    """Fjerner dummy AdSense-tags og omskriver lokale figurstier til WordPress uploads."""
    cleaned = AD_SLOT_RE.sub("", html)
    cleaned = AD_PUSH_RE.sub("", cleaned)
    cleaned = AD_INS_RE.sub("", cleaned)
    cleaned = IMG_SRC_RE.sub(r'src="/wp-content/uploads/brygguiden/img/\1"', cleaned)
    return re.sub(r"\n{3,}", "\n\n", cleaned).strip()


def parse_draft(path: Path) -> dict:
    raw = path.read_text(encoding="utf-8")
    m = HEADER_RE.match(raw.lstrip())
    meta: dict[str, str] = {}
    body = raw
    if m:
        for key, value in FIELD_RE.findall(m.group(1)):
            meta[key.strip().lower()] = value.strip()
        body = raw.lstrip()[m.end():]
    return {
        "path": path,
        "meta": meta,
        "slug": meta.get("slug", path.stem),
        "title": meta.get("titel", path.stem),
        "roadmap": meta.get("roadmap", ""),
        "body": clean_for_wp(body),
    }


def word_count(html: str) -> int:
    text = re.sub(r"<(script|style)\b.*?</\1>", " ", html, flags=re.S | re.I)
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"&[a-zA-Z#0-9]+;", " ", text)
    return len([w for w in re.split(r"\s+", text) if re.search(r"\w", w)])


def find_target(slug: str) -> tuple[str, int, int] | None:
    """Returnerer (content_type, id, ord) for den side, der har slugen."""
    for collection in ("pages", "posts"):
        status, data = request(f"/{collection}?slug={slug}&status=any&per_page=1", auth=True)
        if status == 200 and isinstance(data, list) and data:
            item = data[0]
            content = item.get("content", {})
            html = content.get("raw") or content.get("rendered") or ""
            return collection, int(item["id"]), word_count(html)
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Udrul Brygguiden-kladder til WordPress som kladder (tør kørsel som standard).")
    parser.add_argument("--apply", action="store_true", help="skriv til WordPress (altid som kladde)")
    parser.add_argument("--min-words", type=int, default=800, help="mindste ordantal pr. kladde (standard 800)")
    parser.add_argument("--report-only", action="store_true", help="kun lokal rapport, ingen REST-kald")
    parser.add_argument("--index", action="store_true", help="skriv drafts/INDEX.md med kortlægning fil → punkt → slug")
    args = parser.parse_args()

    if args.apply and not (USER and APP_PASSWORD):
        print("FEJL: --apply kræver WP_USER og WP_APP_PASSWORD i miljøet.", file=sys.stderr)
        return 2

    drafts = [parse_draft(p) for p in draft_paths()]

    if not drafts:
        print("Ingen kladder fundet i drafts/genudskrivning/, drafts/nye-sider/ eller drafts/0*.html.")
        return 1

    print(f"Kladder: {len(drafts)} · mål: mindst {args.min_words} ord\n")
    print(f"{'fil':<52} {'slug':<44} {'handling':<9} {'ord'}")
    print("-" * 118)

    problems = 0
    planned = 0
    for draft in drafts:
        words = word_count(draft["body"])
        target = None if args.report_only else find_target(draft["slug"])
        if target:
            action = "kladde"
            info = f"{target[2]:>4} → {words}"
        elif args.report_only:
            action = "?"
            info = f"{'':>4}   {words}"
        else:
            action = "opret"
            info = f"{'—':>4} → {words}"
        flag = ""
        if words < args.min_words:
            flag = "  ← UNDER MÅL"
            problems += 1
        if re.search(r"\[(?!\s*\.\.\.)[A-Za-zæøåÆØÅ ]{3,}\]|\{\{|ca-pub-X", draft["body"]):
            flag += "  ← PLADSHOLDER"
            problems += 1
        print(f"{draft['path'].relative_to(ROOT).as_posix():<52} {draft['slug']:<44} {action:<9} {info}{flag}")
        planned += 1
        draft["_words"] = words
        draft["_target"] = target

    print("-" * 118)
    print(f"{planned} kladder · {problems} problem(er)")

    if args.index:
        lines = [
            "# Kladdeindeks — brygguiden.dk",
            "",
            "Genereret af `tools/brygguiden_push.py --index`. Kør scriptet igen, når du tilføjer en kladde.",
            "",
            "| Fil | Roadmap-punkt | Mål-slug | Ord | Under mål? |",
            "| --- | --- | --- | --- | --- |",
        ]
        index_drafts = sorted(drafts, key=lambda draft: draft["path"].as_posix())
        for draft in index_drafts:
            if draft["slug"] in unpublished_slugs():
                continue
            words = word_count(draft["body"])
            flag = "ja" if words < args.min_words else "nej"
            lines.append(
                f"| `{draft['path'].relative_to(ROOT).as_posix()}` | {draft['roadmap'] or '—'} | `/{draft['slug']}/` | {words} | {flag} |"
            )
        lines.append("")
        lines.append(
            "Kladder der bevidst ikke publiceres, står i "
            "[`UNPUBLISHED.md`](UNPUBLISHED.md) med byggets ordtal."
        )
        lines.append("")
        (ROOT / "drafts" / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
        print("Skrev drafts/INDEX.md")

    if args.report_only:
        return 1 if problems else 0

    if not args.apply:
        print(f"\nTØR KØRSEL – intet er ændret. {planned} kladder ville blive oprettet/opdateret som kladder med --apply.")
        return 1 if problems else 0

    failures = 0
    for draft in drafts:
        wp_meta = {
            "rank_math_title": draft["meta"].get("rank math title", ""),
            "rank_math_description": draft["meta"].get("rank math description", ""),
            "rank_math_focus_keyword": draft["meta"].get("rank math focus keyword", ""),
        }
        wp_meta = {k: v for k, v in wp_meta.items() if v}
        payload = {
            "title": draft["title"],
            "slug": draft["slug"],
            "content": draft["body"],
            "status": DRAFT_STATUS,
        }
        if wp_meta:
            payload["meta"] = wp_meta
        if draft["_target"]:
            collection, item_id, _ = draft["_target"]
            status, body = request(f"/{collection}/{item_id}", method="POST", payload=payload)
        else:
            status, body = request("/pages", method="POST", payload=payload)
        if status in (200, 201):
            print(f"  OK   {draft['slug']} ({draft['_words']} ord) — gemt som kladde")
        else:
            failures += 1
            print(f"  FEJL {draft['slug']}: HTTP {status} {body}")

    print(f"\nFærdig: {len(drafts) - failures} skrevet som kladde, {failures} fejlede.")
    print("Publicering kræver en signeret godkendelse gennem broen.")
    return 1 if failures or problems else 0


if __name__ == "__main__":
    sys.exit(main())
