#!/usr/bin/env python3
"""Brygguiden – AdSense-blueprint pr. søgeord.

Bygger den komplette pakke, som broen kan importere: titel, slug, meta,
fokusord, H1/H2-struktur, affiliate-markering, tabel, FAQ med FAQPage-schema
og annoncezoner — men **ikke** den færdige prosa.

Der, hvor teksten skal stå, indsættes en pladsholder ([[FILL: …]]). Det er med
vilje: validatoren nægter at sende noget af sted med pladsholdere, så maskinen
kan bygge skelettet, men ikke opfinde indhold (repoets regel 2).

    pkg = build("kaffekvaern til espresso")
    validate(pkg)          # ['pladsholdere tilbage: …', 'for få ord: …']

    pkg = build("kaffekvaern til espresso", sections=[{"h2": "Kort svar", "paragraphs": ["…"]}])
    validate(pkg)          # [] når teksten er reel og lang nok
"""

from __future__ import annotations

import re
import unicodedata

PLACEHOLDER_RE = re.compile(r"\[\[[^\]]+\]\]|\{\{[^}]+\}\}")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
MIN_WORDS = 800
MAX_META = 155

DANISH = (
    ("æ", "ae"), ("ø", "oe"), ("å", "aa"),
    ("ä", "ae"), ("ö", "oe"), ("ü", "ue"), ("ß", "ss"),
)

FAQ = [
    ("Hvad koster det at komme i gang?", "[[FILL: konkret prisinterval med kilde]]"),
    ("Hvor lang tid tager det?", "[[FILL: realistisk tidsangivelse]]"),
    ("Hvad skal man vælge først?", "[[FILL: anbefaling med begrundelse]]"),
]


def slugify(text: str) -> str:
    """Dansk translitteration først — ellers taber NFKD æ/ø/å til tomme tegn."""
    lowered = text.lower()
    for source, replacement in DANISH:
        lowered = lowered.replace(source, replacement)

    ascii_text = unicodedata.normalize("NFKD", lowered).encode("ascii", "ignore").decode("ascii")

    return re.sub(r"[^a-z0-9]+", "-", ascii_text).strip("-")


def sentence_title(keyword: str) -> str:
    return keyword.strip().capitalize()


def build(keyword: str, *, slug: str | None = None, title: str | None = None, sections=None, internal_links=None) -> dict:
    """Bygger blueprintet. `sections` kan indeholde færdig prosa; ellers pladsholdere."""
    keyword = keyword.strip()
    if not keyword:
        raise ValueError("Søgeord mangler.")

    if sections is None:
        sections = [
            {"h2": "Kort svar", "paragraphs": ["[[FILL: 60-90 ord, direkte svar på søgeordet]]"]},
            {"h2": "Sådan vælger du", "paragraphs": ["[[FILL: 3-5 kriterier med begrundelse]]"]},
            {"h2": "Pris og kvalitet", "paragraphs": ["[[FILL: prisniveauer, hvad der rykker sig og hvad ikke]]"]},
            {"h2": "Fejl og faldgruber", "paragraphs": ["[[FILL: 3 typiske fejl]]"]},
        ]

    h1 = title or sentence_title(keyword)
    parts = [
        "<p class=\"affiliate-banner\"><strong>Affiliate:</strong> vi tjener provision på links, "
        "ikke på at anbefale dyrere udstyr.</p>"
    ]

    for section in sections:
        parts.append(f"<h2>{section['h2']}</h2>")
        for paragraph in section.get("paragraphs", []):
            if paragraph.strip().startswith("<"):
                parts.append(paragraph)
            else:
                parts.append(f"<p>{paragraph}</p>")

    parts.append("<h2>Tabel: sammenligning</h2>")
    parts.append(
        '<table class="bg-compare"><thead><tr><th>Model</th><th>Type</th><th>Pris</th><th>Bedst til</th></tr></thead>'
        '<tbody><tr><td>[[FILL]]</td><td>[[FILL]]</td><td>[[FILL]]</td><td>[[FILL]]</td></tr></tbody></table>'
    )

    parts.append("<h2>Ofte stillede spørgsmål</h2>")
    faq = [{"q": q, "a": a} for q, a in FAQ]
    for item in faq:
        parts.append(f"<h3>{item['q']}</h3><p>{item['a']}</p>")

    if internal_links:
        items = "".join(f'<li><a href="{href}">{text}</a></li>' for href, text in internal_links)
        parts.append(f'<ul class="internal-links">{items}</ul>')

    parts.append('<div class="adsense-zone" data-bg-zone="after-content"></div>')

    content = f"<h1>{h1}</h1>" + "\n".join(parts)

    return {
        "title": h1,
        "slug": slug or slugify(keyword),
        "focus_keyword": keyword,
        "meta_description": f"{sentence_title(keyword)} — guide med kriterier, priser og faldgruber."[:MAX_META],
        "rank_math_title": h1,
        "content_html": content,
        "faq": faq,
        "adsense_zones": ["after-content"],
    }


def strip_tags(html: str) -> str:
    return re.sub(r"<[^>]+>", " ", html)


def word_count(html: str) -> int:
    return len([w for w in re.split(r"\s+", strip_tags(html)) if w.strip()])


def validate(package: dict) -> list[str]:
    """Returnerer problemer. Tom liste = klart til import."""
    problems: list[str] = []
    content = package.get("content_html", "")

    placeholders = sorted(set(PLACEHOLDER_RE.findall(content)))
    if placeholders:
        problems.append(f"pladsholdere tilbage: {len(placeholders)} ({', '.join(placeholders[:3])} …)")

    words = word_count(content)
    if words < MIN_WORDS:
        problems.append(f"for få ord: {words} < {MIN_WORDS}")

    if content.lower().count("<h1") != 1:
        problems.append("skal have præcis ét H1")

    slug = package.get("slug", "")
    if not SLUG_RE.match(slug):
        problems.append(f"ugyldigt slug: {slug!r}")

    meta = package.get("meta_description", "")
    if not meta or len(meta) > MAX_META:
        problems.append(f"meta-beskrivelse skal være 1-{MAX_META} tegn")

    if "affiliate-banner" not in content:
        problems.append("affiliate-markering mangler")

    if "Ofte stillede spørgsmål" not in content:
        problems.append("FAQ-afsnit mangler")

    return problems
