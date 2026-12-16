"""Læser kladderne i drafts/ som sider til det statiske site."""

from __future__ import annotations

import html
import re
from dataclasses import dataclass
from pathlib import Path

from . import figures
from .editorial import reason

ROOT = Path(__file__).resolve().parent.parent.parent
DRAFTS = ROOT / "drafts"
SITE_URL = "https://brygguiden.dk"
MIN_WORDS = 800
UNPUBLISHED = DRAFTS / "UNPUBLISHED.md"

HEADER_RE = re.compile(r"\A\s*<!--(.*?)-->", re.S)
FIELD_RE = re.compile(r"^([A-Za-zÆØÅæøå][A-Za-z ÆØÅæøå]*):[ \t]*(.*)$", re.M)
AD_SLOT_RE = re.compile(r'\s*<div class="bg-ad-slot[^"]*"[^>]*>[\s\S]*?</div>')
AD_PUSH_RE = re.compile(r"\s*<script>\(adsbygoogle[\s\S]*?</script>")
AD_INS_RE = re.compile(r'\s*<ins class="adsbygoogle"[\s\S]*?</ins>')
SCRIPT_STYLE_RE = re.compile(r"<(script|style)\b.*?</\1>", re.S | re.I)
COMMENT_RE = re.compile(r"<!--.*?-->", re.S)
HREF_RE = re.compile(r'href="(/[^"]*)"')
IMG_RE = re.compile(r'src="(/assets/img/[^"]*)"')
TAG_RE = re.compile(r"<[^>]+>")
FALLBACK = str.maketrans({"æ": "ae", "ø": "oe", "å": "aa", "Æ": "AE", "Ø": "OE", "Å": "AA"})


@dataclass
class Page:
    slug: str
    title: str
    description: str
    body: str
    source: str
    figure: dict[str, str] | None = None

    @property
    def canonical(self) -> str:
        return f"{SITE_URL}/{self.slug}/"

    @property
    def words(self) -> int:
        return word_count(self.body)


def sources() -> list[Path]:
    return (
        sorted((DRAFTS / "genudskrivning").glob("*.html"))
        + sorted((DRAFTS / "nye-sider").glob("*.html"))
        + sorted(DRAFTS.glob("0*.html"))
    )


def unpublished_slugs() -> set[str]:
    """Slugs der er dokumenteret som bevidst ikke-publiceret i drafts/UNPUBLISHED.md."""
    if not UNPUBLISHED.exists():
        return set()
    slugs: set[str] = set()
    for line in UNPUBLISHED.read_text(encoding="utf-8").splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        # Rækkerne er | fil | slug | ord | grund | — slug'en står i kolonne 2.
        if len(cells) >= 3 and cells[1].startswith("`") and cells[1].endswith("`"):
            slugs.add(cells[1].strip("`"))
    return slugs


def word_count(markup: str) -> int:
    cleaned = SCRIPT_STYLE_RE.sub(" ", markup)
    cleaned = COMMENT_RE.sub(" ", cleaned)
    return len(html.unescape(TAG_RE.sub(" ", cleaned)).split())


def clean_body(body: str) -> str:
    """Fjerner AdSense-pladsholdere; de hører til WordPress-udrulningen."""
    body = AD_SLOT_RE.sub("", body)
    body = AD_PUSH_RE.sub("", body)
    body = AD_INS_RE.sub("", body)
    return re.sub(r"\n{3,}", "\n\n", body).strip()


def sort_key(title: str) -> str:
    return title.translate(FALLBACK).casefold()


def load_pages(verbose: bool = True) -> list[Page]:
    pages: list[Page] = []
    seen: dict[str, str] = {}
    documented = unpublished_slugs()
    skipped: list[str] = []
    for path in sources():
        rel = path.relative_to(ROOT).as_posix()
        raw = path.read_text(encoding="utf-8")
        match = HEADER_RE.match(raw)
        if not match:
            raise SystemExit(f"{rel}: mangler headerkommentar")
        fields = {key.strip(): value.strip() for key, value in FIELD_RE.findall(match.group(1))}
        slug = fields.get("Slug", "")
        title = fields.get("Titel", "")
        description = fields.get("Rank Math Description", "")
        if not (slug and title and description):
            raise SystemExit(f"{rel}: header mangler Slug, Titel eller Rank Math Description")
        if slug in seen:
            raise SystemExit(f"{rel}: slug »{slug}« bruges også i {seen[slug]}")
        body = clean_body(raw[match.end():])
        issue = reason(slug, title, body, *fields.values())
        if issue:
            raise ValueError(f"Udgivelse stoppet: {issue}")
        words = word_count(body)
        if words < MIN_WORDS:
            # Gamle stubbe under repoets egen 800-ords-standard publiceres ikke, men de
            # skal være dokumenteret i drafts/UNPUBLISHED.md, så de ikke bare forsvinder.
            if slug not in documented:
                raise SystemExit(
                    f"{rel}: {words} ord (under {MIN_WORDS}) og ikke nævnt i "
                    "drafts/UNPUBLISHED.md — skriv kladden op over grænsen, slet den, "
                    "eller dokumentér hvorfor den ikke publiceres"
                )
            skipped.append(slug)
            if verbose:
                print(f"  springer over {rel}: {words} ord (under {MIN_WORDS}, dokumenteret)")
            continue
        seen[slug] = rel
        pages.append(
            Page(
                slug=slug,
                title=title,
                description=description,
                body=body,
                source=rel,
                figure=figures.for_slug(slug),
            )
        )
    stale = documented - set(skipped)
    if stale:
        raise SystemExit(
            "drafts/UNPUBLISHED.md nævner kladder der bliver publiceret eller ikke findes: "
            + ", ".join(sorted(stale))
        )
    if not pages:
        raise SystemExit("ingen kladder fundet i drafts/")
    return pages


def rewrite_links(body: str, slugs: set[str], prefix: str, redirects: set[str] | None = None) -> str:
    """Interne links bliver relative; figurstier gøres relative; resten peger på live-sitet."""
    known = slugs | (redirects or set())

    def replace(match: re.Match[str]) -> str:
        href = match.group(1)
        if href == "/":
            return f'href="{prefix or "./"}"'
        slug = href.strip("/").split("/")[0]
        if href == f"/{slug}/" and slug in known:
            return f'href="{prefix}{slug}/"'
        return f'href="{SITE_URL}{href}"'

    body = HREF_RE.sub(replace, body)
    return IMG_RE.sub(lambda m: f'src="{prefix}{m.group(1).lstrip("/")}"', body)
