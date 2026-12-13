"""Indsætter figur-markup i kladdefilerne, så kilden selv indeholder billedet.

Markup'en lægges lige efter headerkommentaren i hver kladde, hvilket svarer til
den placering bygget bruger, når en kladde ikke selv har en figur. Scriptet er
idempotent: kladder der allerede har en `.bg-figure`, røres ikke.

    python3 tools/add_figures.py            # alle kladder
    python3 tools/add_figures.py slug ...   # kun de nævnte
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from sitegen import figures  # noqa: E402
from sitegen.pages import HEADER_RE, sources  # noqa: E402

FIGURE_RE = re.compile(r'<figure class="bg-figure">.*?</figure>', re.S)


def block(slug: str) -> str:
    figure = figures.for_slug(slug)
    if not figure:
        raise SystemExit(f"{slug}: ingen figur i drafts/figures.json")
    alt = figure["alt"].replace('"', "&quot;")
    return (
        "\n" + '<figure class="bg-figure">\n'
        f'  <img src="/{figure["file"]}" alt="{alt}"'
        ' width="960" height="540" fetchpriority="high" decoding="async">\n'
        f'  <figcaption>{figure["caption"]}</figcaption>\n'
        "</figure>\n"
    )


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Indsæt eller opdatér figur-markup i kladderne.")
    parser.add_argument("--update", action="store_true", help="opdatér eksisterende .bg-figure-blokke")
    parser.add_argument("slugs", nargs="*")
    args = parser.parse_args(argv)

    wanted = set(args.slugs)
    changed = 0
    for path in sources():
        raw = path.read_text(encoding="utf-8")
        match = HEADER_RE.match(raw)
        if not match:
            continue
        slug = ""
        for line in match.group(1).splitlines():
            if line.strip().lower().startswith("slug:"):
                slug = line.split(":", 1)[1].strip()
        if not slug or (wanted and slug not in wanted):
            continue
        new_block = block(slug).strip()
        if '<figure class="bg-figure">' in raw:
            if not args.update:
                continue
            updated = FIGURE_RE.sub(new_block, raw, count=1)
            if updated != raw:
                path.write_text(updated, encoding="utf-8")
                changed += 1
            continue
        path.write_text(raw[: match.end()] + "\n" + new_block + "\n" + raw[match.end() :], encoding="utf-8")
        changed += 1
    print(f"{changed} kladde(r) fik opdateret figur-markup")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
