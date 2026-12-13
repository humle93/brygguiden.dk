#!/usr/bin/env python3
"""Brygguiden – genererer FAQPage-JSON-LD ud fra hver kladdes FAQ-sektion.

Kladderne i drafts/genudskrivning/ og drafts/nye-sider/ har en sektion
»Ofte stillede spørgsmål« med <h3>-spørgsmål og <p>-svar. Scriptet læser
dem og skriver et gyldigt FAQPage-schema ind som sidste blok, så tekst og
strukturerede data altid matcher. Kør det efter du har redigeret en kladde:

    python3 tools/brygguiden_faq_schema.py            # opdater alle kladder
    python3 tools/brygguiden_faq_schema.py --check    # kun kontrollér

Exit-kode 1 hvis et schema mangler eller ikke er gyldig JSON.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIRS = (ROOT / "drafts" / "genudskrivning", ROOT / "drafts" / "nye-sider")

FAQ_HEADING = re.compile(r"<h2[^>]*>\s*Ofte stillede spørgsmål(?:\s*\(FAQ\))?\s*</h2>", re.I)
PAIR = re.compile(r"<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>", re.S | re.I)
SCHEMA_BLOCK = re.compile(r'\n?<script type="application/ld\+json">.*?</script>\s*$', re.S | re.I)
AD_SLOT_RE = re.compile(r'\s*<div class="bg-ad-slot[^"]*"[^>]*>[\s\S]*?</div>')
AD_PUSH_RE = re.compile(r"\s*<script>\(adsbygoogle[\s\S]*?</script>")
AD_INS_RE = re.compile(r'\s*<ins class="adsbygoogle"[\s\S]*?</ins>')
TAG = re.compile(r"<[^>]+>")


def draft_files() -> list[Path]:
    files: list[Path] = []
    for directory in DIRS:
        if directory.is_dir():
            files.extend(sorted(directory.glob("*.html")))
    files.extend(sorted((ROOT / "drafts").glob("0*.html")))
    return files


def strip_adsense(fragment: str) -> str:
    fragment = AD_SLOT_RE.sub("", fragment)
    fragment = AD_PUSH_RE.sub("", fragment)
    fragment = AD_INS_RE.sub("", fragment)
    return re.sub(r"\n{3,}", "\n\n", fragment)


def plain(fragment: str) -> str:
    text = TAG.sub(" ", fragment)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def extract_faq(page: str) -> list[tuple[str, str]]:
    match = FAQ_HEADING.search(page)
    if not match:
        return []
    rest = strip_adsense(page[match.end():])
    # stop ved næste h2 eller ved schema-scriptet
    stop = re.search(r"<h2[^>]*>|<script", rest, re.I)
    section = rest[: stop.start()] if stop else rest
    return [(plain(q), plain(a)) for q, a in PAIR.findall(section)]


def build_schema(pairs: list[tuple[str, str]]) -> str:
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in pairs
        ],
    }
    return '<script type="application/ld+json">\n' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n</script>\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Generér FAQPage-schema for Brygguiden-kladder.")
    parser.add_argument("--check", action="store_true", help="kontrollér uden at skrive")
    args = parser.parse_args()

    problems = 0
    updates = 0
    for path in draft_files():
        page = path.read_text(encoding="utf-8")
        pairs = extract_faq(page)
        rel = path.relative_to(ROOT).as_posix()
        if len(pairs) < 2:
            print(f"  ADVARSEL {rel}: fandt {len(pairs)} FAQ-par")
            problems += 1
            continue

        existing = re.search(r'<script type="application/ld\+json">(.*?)</script>', page, re.S)
        if existing:
            try:
                json.loads(existing.group(1))
                valid = True
            except json.JSONDecodeError as err:
                valid = False
                print(f"  UGYLDIG JSON {rel}: {err}")
        else:
            valid = False

        without = SCHEMA_BLOCK.sub("", page.rstrip()) if existing else page.rstrip()
        rebuilt = without + "\n\n" + build_schema(pairs)

        if args.check:
            if not valid:
                problems += 1
                print(f"  MANGLER/UGYLDIG {rel}")
            continue

        if rebuilt != page:
            path.write_text(rebuilt, encoding="utf-8")
            updates += 1
        print(f"  OK {rel}: {len(pairs)} spørgsmål")

    if args.check:
        print(f"\n{problems} problem(er)" if problems else "\nAlle FAQ-schemaer er gyldige.")
        return 1 if problems else 0

    print(f"\n{updates} kladde(r) opdateret.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
