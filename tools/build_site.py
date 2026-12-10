"""Bygger det statiske site i `site/` ud fra kladderne i `drafts/`.

Alle kladder er HTML-fragmenter med en headerkommentar (Titel, Slug, Rank Math
Title/Description). Scriptet pakker dem i en fælles skabelon med header, footer,
canonical og stylesheet, retter interne links til relative stier og skriver
forside, 404, sitemap og robots.

Brug:
    python3 tools/build_site.py             # byg site/
    python3 tools/build_site.py --check     # byg og kontrollér links, JSON-LD og ordtal
    python3 tools/build_site.py --out /tmp/site

Outputtet er rene statiske filer uden build-afhængigheder: læg mappen på et
statisk webhotel (GitHub Pages, Cloudflare Pages, Simply) med rod i `site/`.
Siderne bruger relative links, så de også virker under en undermappe.
"""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import make_og_images  # noqa: E402
import sitegen.render as render  # noqa: E402
from sitegen.pages import HREF_RE, MIN_WORDS, ROOT, Page, load_pages  # noqa: E402

STYLE_SOURCE = ROOT / "tools" / "site" / "style.css"
FIGURES_STYLE_SOURCE = ROOT / "tools" / "site" / "figures.css"
ASSETS = ROOT / "assets"
REQUIRED = (
    "index.html",
    "404.html",
    "sitemap.xml",
    "robots.txt",
    "ads.txt",
    "assets/style.css",
    "assets/figures.css",
    "assets/brygguiden-og.webp",
)


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.h1 = 0
        self.hrefs: list[str] = []
        self.ld_json: list[str] = []
        self._in_ld = False
        self._buffer: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "h1":
            self.h1 += 1
        elif tag == "a" and attributes.get("href"):
            self.hrefs.append(attributes["href"] or "")
        elif tag == "script" and (attributes.get("type") or "").lower() == "application/ld+json":
            self._in_ld = True
            self._buffer = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "script" and self._in_ld:
            self.ld_json.append("".join(self._buffer))
            self._in_ld = False

    def handle_data(self, data: str) -> None:
        if self._in_ld:
            self._buffer.append(data)


def build(out: Path) -> list[Page]:
    pages = load_pages()
    slugs = {item.slug for item in pages}
    if out.exists():
        shutil.rmtree(out)
    (out / "assets").mkdir(parents=True)

    (out / "index.html").write_text(render.home(pages), encoding="utf-8")
    (out / "404.html").write_text(render.not_found(), encoding="utf-8")
    for item in pages:
        target = out / item.slug
        target.mkdir()
        (target / "index.html").write_text(render.page(item, slugs), encoding="utf-8")

    (out / "sitemap.xml").write_text(render.sitemap(pages), encoding="utf-8")
    (out / "robots.txt").write_text(render.robots(), encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")

    shutil.copy2(STYLE_SOURCE, out / "assets" / "style.css")
    shutil.copy2(FIGURES_STYLE_SOURCE, out / "assets" / "figures.css")
    shutil.copy2(ASSETS / "brygguiden-logo.svg", out / "assets" / "brygguiden-logo.svg")
    if (ASSETS / "ads.txt").exists():
        shutil.copy2(ASSETS / "ads.txt", out / "ads.txt")

    if not make_og_images.DEFAULT_OG.exists():
        make_og_images.ensure_default_og()
    shutil.copy2(make_og_images.DEFAULT_OG, out / "assets" / "brygguiden-og.webp")

    og_dir = out / "assets" / "og"
    og_dir.mkdir(parents=True, exist_ok=True)
    for item in pages:
        motif = (item.figure or {}).get("motif", "oversigt")
        make_og_images.render_og_image(
            title=item.title,
            subtitle=item.description,
            slug=item.slug,
            motif=motif,
            out_path=og_dir / f"{item.slug}.webp",
        )

    image_dir = out / "assets" / "img"
    image_dir.mkdir()
    for image in sorted((ASSETS / "img").glob("*.svg")):
        shutil.copy2(image, image_dir / image.name)

    for source_slug, target_slug in render.REDIRECTS.items():
        redirect_dir = out / source_slug
        redirect_dir.mkdir()
        (redirect_dir / "index.html").write_text(
            render.redirect(source_slug, target_slug), encoding="utf-8"
        )
    return pages


def _check_raw_internal_links(pages: list[Page], valid_targets: set[str], out: Path) -> list[str]:
    problems: list[str] = []
    for item in pages:
        for href in HREF_RE.findall(item.body):
            if href == "/" or href.startswith("/go/"):
                continue
            path_part = href.split("#")[0].split("?")[0]
            if href.startswith("/assets/"):
                if not (out / path_part.lstrip("/")).exists():
                    problems.append(f"{item.slug}: ukendt internt asset-link »{href}«")
                continue
            trimmed = path_part.strip("/")
            if not trimmed or "/" in trimmed or trimmed not in valid_targets:
                problems.append(f"{item.slug}: ukendt internt link »{href}«")
    return problems


def check(out: Path, pages: list[Page]) -> list[str]:
    problems: list[str] = []
    valid_targets = {item.slug for item in pages} | set(render.REDIRECTS)
    problems.extend(_check_raw_internal_links(pages, valid_targets, out))

    for path in sorted(out.rglob("*.html")):
        parser = PageParser()
        parser.feed(path.read_text(encoding="utf-8"))
        name = path.relative_to(out).as_posix()
        if parser.h1 != 1:
            problems.append(f"{name}: {parser.h1} h1-elementer")
        for href in parser.hrefs:
            if href.startswith(("http://", "https://", "mailto:", "#")):
                continue
            clean_href = href.split("#")[0].split("?")[0]
            if clean_href.startswith("/"):
                target_path = (out / clean_href.lstrip("/")).resolve()
            else:
                target_path = (path.parent / clean_href).resolve()
            if not target_path.exists():
                problems.append(f"{name}: link »{href}« peger på en fil, der ikke findes")
        for block in parser.ld_json:
            try:
                json.loads(block)
            except json.JSONDecodeError as err:
                problems.append(f"{name}: JSON-LD kan ikke parses ({err})")

    titles: dict[str, str] = {}
    seen_alts: dict[str, str] = {}
    seen_captions: dict[str, str] = {}
    for item in pages:
        if item.words < MIN_WORDS:
            problems.append(f"{item.slug}: {item.words} ord (minimum {MIN_WORDS})")
        if item.title in titles:
            problems.append(f"{item.slug}: samme titel som {titles[item.title]}")
        titles[item.title] = item.slug
        page_file = out / item.slug / "index.html"
        if not page_file.exists():
            problems.append(f"{item.slug}: siden blev ikke skrevet")
            continue
        markup = page_file.read_text(encoding="utf-8")
        if '<figure class="bg-figure">' not in markup:
            problems.append(f"{item.slug}: mangler illustrationsfigur")
        if not item.figure:
            problems.append(f"{item.slug}: ingen figur i drafts/figures.json")
            continue
        if not (out / item.figure["file"]).exists():
            problems.append(f"{item.slug}: figurfilen {item.figure['file']} blev ikke kopieret")
        if f'alt="{item.figure["alt"]}"' not in markup:
            problems.append(f"{item.slug}: figuren mangler sin alt-tekst")
        if not item.figure["alt"].strip() or not item.figure["caption"].strip():
            problems.append(f"{item.slug}: alt-tekst eller billedtekst er tom")
        if item.figure["alt"] in seen_alts:
            problems.append(f"{item.slug}: deler figur-alt med {seen_alts[item.figure['alt']]}")
        seen_alts[item.figure["alt"]] = item.slug
        if item.figure["caption"] in seen_captions:
            problems.append(f"{item.slug}: deler billedtekst med {seen_captions[item.figure['caption']]}")
        seen_captions[item.figure["caption"]] = item.slug
        if not (out / "assets" / "og" / f"{item.slug}.webp").exists():
            problems.append(f"{item.slug}: mangler OG-billede assets/og/{item.slug}.webp")

    for source_slug, target_slug in render.REDIRECTS.items():
        entry = out / source_slug / "index.html"
        if not entry.exists():
            problems.append(f"omdirigeringen {source_slug} blev ikke skrevet")
        elif f"url=https://brygguiden.dk/{target_slug}/" not in entry.read_text(encoding="utf-8"):
            problems.append(f"omdirigeringen {source_slug} peger ikke på {target_slug}")

    ads = out / "ads.txt"
    if ads.exists() and "pub-" not in ads.read_text(encoding="utf-8"):
        problems.append("ads.txt mangler en pub- linje")

    for required in REQUIRED:
        if not (out / required).exists():
            problems.append(f"mangler {required}")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Byg det statiske site af kladderne i drafts/.")
    parser.add_argument("--out", default=str(ROOT / "site"), help="outputmappe (standard: site/)")
    parser.add_argument("--check", action="store_true", help="kontrollér links, JSON-LD og ordtal")
    args = parser.parse_args(argv)

    out = Path(args.out)
    pages = build(out)
    print(f"{len(pages)} sider skrevet til {out}")
    if not args.check:
        return 0

    ads = out / "ads.txt"
    if ads.exists() and "pub-XXXXXXXXXXXXXXXX" in ads.read_text(encoding="utf-8"):
        print("  ADVARSEL: ads.txt indeholder stadig placeholder pub-XXXXXXXXXXXXXXXX")

    problems = check(out, pages)
    for problem in problems:
        print(f"  - {problem}")
    print(f"{len(problems)} problem(er)")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
