"""Indsætter figur-markup i kladdefilerne, så kilden selv indeholder billedet.

Markup'en lægges lige efter headerkommentaren i hver kladde, hvilket svarer til
den placering bygget bruger, når en kladde ikke selv har en figur. Scriptet er
idempotent: kladder der allerede har en `.bg-figure`, røres ikke.

    python3 tools/add_figures.py            # alle kladder
    python3 tools/add_figures.py slug ...   # kun de nævnte
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from sitegen import figures  # noqa: E402
from sitegen.pages import HEADER_RE, sources  # noqa: E402


def block(slug: str) -> str:
    figure = figures.for_slug(slug)
    if not figure:
        raise SystemExit(f"{slug}: ingen figur i drafts/figures.json")
    alt = figure["alt"].replace('"', "&quot;")
    return (
        "\n" + '<figure class="bg-figure">\n'
        f'  <img src="/{figure["file"]}" alt="{alt}"'
        ' width="960" height="540" loading="lazy" decoding="async">\n'
        f'  <figcaption>{figure["caption"]}</figcaption>\n'
        "</figure>\n"
    )


def main(argv: list[str]) -> int:
    wanted = set(argv)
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
        if '<figure class="bg-figure">' in raw:
            continue
        path.write_text(raw[: match.end()] + block(slug) + raw[match.end() :], encoding="utf-8")
        changed += 1
    print(f"{changed} kladde(r) fik figur-markup")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
