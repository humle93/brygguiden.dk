#!/usr/bin/env python3
"""Brygguiden – eksport og kannibaliseringskontrol for de 29 prioriterede søgeord.

Bygger og validerer den kanoniske liste over 29 danske søgeord (`deploy/keywords-29.json`)
knyttet 1:1 til 29 eksisterende forbrugerkladder og interaktive værktøjer i `drafts/`.
Listen bruges som sikkert, kladde-låst importgrundlag til Command Center (ROADMAP 3.4).

Brug:
    python3 -B tools/cc_seed_export.py --write   # skriv deterministisk deploy/keywords-29.json
    python3 -B tools/cc_seed_export.py --check   # validér mod byggede sider og 0 kannibalisering
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

# Undgå at skrive __pycache__ i repoet før import af lokale moduler.
sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

from sitegen.pages import SITE_URL, Page, load_pages  # noqa: E402

OUTPUT_PATH = ROOT / "deploy" / "keywords-29.json"
EXPECTED_COUNT = 29
PUBLISH_POLICY = "draft"
FORBIDDEN_TOKENS = ("kaffeguiden", "humle91")

DANISH_TRANSLITERATION = str.maketrans(
    {
        "æ": "ae",
        "ø": "oe",
        "å": "aa",
        "ä": "ae",
        "ö": "oe",
        "ü": "ue",
        "ß": "ss",
    }
)

CLUSTER_ORDER = (
    "udstyr",
    "brygmetoder",
    "boenner",
    "vand-og-vedligehold",
    "interaktive-vaerktoejer",
)
REQUIRED_CLUSTERS = set(CLUSTER_ORDER)
REQUIRED_TOOL_SLUGS = (
    "udstyrs-finder",
    "kaffe-beregner",
    "kaffeabonnement-sammenligner",
)
VALID_INTENTS = {"commercial", "informational", "tool"}
VALID_TIERS = {"lav", "mellem", "høj"}


@dataclass(frozen=True)
class SeedSpec:
    keyword: str
    slug: str
    cluster: str
    category: str
    intent: str
    volume_tier: str
    difficulty_tier: str


CANONICAL_SEEDS: tuple[SeedSpec, ...] = (
    # 1. Udstyr og købsguides (9)
    SeedSpec("espressomaskine", "espressomaskine", "udstyr", "Udstyr og kværne", "commercial", "høj", "høj"),
    SeedSpec(
        "manuel eller fuldautomatisk espressomaskine",
        "manuel-eller-fuldautomatisk-espressomaskine",
        "udstyr",
        "Udstyr og kværne",
        "commercial",
        "mellem",
        "mellem",
    ),
    SeedSpec(
        "kaffemaskine med kværn",
        "kaffemaskine-med-kvaern",
        "udstyr",
        "Udstyr og kværne",
        "commercial",
        "høj",
        "mellem",
    ),
    SeedSpec(
        "sage barista express vs delonghi dedica",
        "sage-barista-express-vs-delonghi-dedica",
        "udstyr",
        "Udstyr og kværne",
        "commercial",
        "mellem",
        "lav",
    ),
    SeedSpec("kaffekværn til espresso", "espressokvaern", "udstyr", "Udstyr og kværne", "commercial", "mellem", "lav"),
    SeedSpec(
        "kaffekværn til filterkaffe",
        "kaffekvaern-til-filterkaffe",
        "udstyr",
        "Udstyr og kværne",
        "commercial",
        "mellem",
        "lav",
    ),
    SeedSpec("manuel kaffekværn", "manuel-kaffekvaern", "udstyr", "Udstyr og kværne", "commercial", "mellem", "lav"),
    SeedSpec("filterkaffemaskine", "filterkaffemaskine", "udstyr", "Udstyr og kværne", "commercial", "høj", "mellem"),
    SeedSpec("kaffevægt", "kaffevaegt", "udstyr", "Udstyr og kværne", "commercial", "mellem", "lav"),
    # 2. Brygmetoder og opskrifter (6)
    SeedSpec("pour over", "pour-over", "brygmetoder", "Brygmetoder", "informational", "mellem", "mellem"),
    SeedSpec("stempelkande", "stempelkande", "brygmetoder", "Brygmetoder", "informational", "høj", "mellem"),
    SeedSpec("aeropress opskrift", "aeropress", "brygmetoder", "Brygmetoder", "informational", "mellem", "lav"),
    SeedSpec("mokkakande", "mokkakande", "brygmetoder", "Brygmetoder", "informational", "mellem", "lav"),
    SeedSpec("cold brew", "cold-brew", "brygmetoder", "Brygmetoder", "informational", "mellem", "mellem"),
    SeedSpec(
        "stempelkande vs pour over",
        "stempelkande-vs-pour-over",
        "brygmetoder",
        "Brygmetoder",
        "commercial",
        "lav",
        "lav",
    ),
    # 3. Bønner, ristning og abonnement (5)
    SeedSpec("kaffeabonnement", "kaffeabonnement", "boenner", "Bønner og ristning", "commercial", "høj", "mellem"),
    SeedSpec(
        "lys eller mørk ristning",
        "lys-eller-moerk-ristning",
        "boenner",
        "Bønner og ristning",
        "informational",
        "mellem",
        "lav",
    ),
    SeedSpec(
        "opbevaring af kaffebønner",
        "kaffeboenner-opbevaring",
        "boenner",
        "Bønner og ristning",
        "informational",
        "mellem",
        "lav",
    ),
    SeedSpec(
        "kapselkaffe vs hele bønner",
        "kapselkaffe-vs-hele-boenner",
        "boenner",
        "Bønner og ristning",
        "commercial",
        "mellem",
        "lav",
    ),
    SeedSpec("arabica vs robusta", "arabica-vs-robusta", "boenner", "Bønner og ristning", "informational", "mellem", "lav"),
    # 4. Vand, vedligehold og fejlfinding (6)
    SeedSpec(
        "vandkvalitet til kaffe",
        "vandkvalitet-til-kaffe",
        "vand-og-vedligehold",
        "Vand, vedligehold og fejlfinding",
        "informational",
        "lav",
        "lav",
    ),
    SeedSpec(
        "vandfilter til espressomaskine",
        "vandfilter-til-espressomaskine",
        "vand-og-vedligehold",
        "Vand, vedligehold og fejlfinding",
        "commercial",
        "mellem",
        "lav",
    ),
    SeedSpec(
        "afkalkning af kaffemaskine",
        "afkalkning-af-kaffemaskine",
        "vand-og-vedligehold",
        "Vand, vedligehold og fejlfinding",
        "informational",
        "høj",
        "mellem",
    ),
    SeedSpec(
        "rens kaffekværn",
        "rens-kaffekvaern",
        "vand-og-vedligehold",
        "Vand, vedligehold og fejlfinding",
        "informational",
        "lav",
        "lav",
    ),
    SeedSpec(
        "kaffens formaling",
        "kaffens-formaling",
        "vand-og-vedligehold",
        "Vand, vedligehold og fejlfinding",
        "informational",
        "mellem",
        "lav",
    ),
    SeedSpec(
        "hvorfor smager kaffe sur eller bitter",
        "hvorfor-smager-kaffe-sur-eller-bitter",
        "vand-og-vedligehold",
        "Vand, vedligehold og fejlfinding",
        "informational",
        "mellem",
        "lav",
    ),
    # 5. Interaktive værktøjer (3)
    SeedSpec(
        "udstyrs finder kaffe",
        "udstyrs-finder",
        "interaktive-vaerktoejer",
        "Interaktive værktøjer",
        "tool",
        "lav",
        "lav",
    ),
    SeedSpec(
        "kaffe beregner",
        "kaffe-beregner",
        "interaktive-vaerktoejer",
        "Interaktive værktøjer",
        "tool",
        "mellem",
        "lav",
    ),
    SeedSpec(
        "kaffeabonnement sammenligner",
        "kaffeabonnement-sammenligner",
        "interaktive-vaerktoejer",
        "Interaktive værktøjer",
        "tool",
        "lav",
        "lav",
    ),
)


class SeedExportError(ValueError):
    """Fejl i søgeordslisten eller dens validering."""


def normalize_keyword(keyword: str) -> str:
    """Normaliserer mellemrum, bindestreger og store/små bogstaver med bevarede danske tegn."""
    cleaned = re.sub(r"[-_/]+", " ", keyword.casefold())
    cleaned = cleaned.replace("'", "")
    return " ".join(cleaned.split())


def fold_keyword_key(keyword: str) -> str:
    """Dansk translittereret nøgle til streng dublet-/kannibaliseringstest (æ/ø/å == ae/oe/aa)."""
    lowered = normalize_keyword(keyword).translate(DANISH_TRANSLITERATION)
    ascii_text = unicodedata.normalize("NFKD", lowered).encode("ascii", "ignore").decode("ascii")
    return " ".join(re.sub(r"[^a-z0-9]+", " ", ascii_text).split())


def pages_catalog(pages: list[Page] | None = None) -> dict[str, Page]:
    loaded = pages if pages is not None else load_pages(verbose=False)
    return {page.slug: page for page in loaded}


def build_export(pages: list[Page] | None = None) -> dict:
    """Opbygger det kanoniske JSON-payload ud fra CANONICAL_SEEDS og de byggede sider."""
    by_slug = pages_catalog(pages)
    entries: list[dict] = []

    for index, seed in enumerate(CANONICAL_SEEDS, 1):
        if seed.slug not in by_slug:
            raise SeedExportError(f"Mål-slug '{seed.slug}' findes ikke i de byggede sider (sitegen/pages.py)")
        page = by_slug[seed.slug]
        entries.append(
            {
                "id": index,
                "keyword": seed.keyword,
                "normalized_keyword": normalize_keyword(seed.keyword),
                "slug": seed.slug,
                "target_url": f"{SITE_URL}/{seed.slug}/",
                "cluster": seed.cluster,
                "category": seed.category,
                "intent": seed.intent,
                "volume_tier": seed.volume_tier,
                "difficulty_tier": seed.difficulty_tier,
                "source_draft": page.source,
                "page_title": page.title,
                "publish_policy": PUBLISH_POLICY,
            }
        )

    cluster_counts = {
        cluster: sum(1 for entry in entries if entry["cluster"] == cluster)
        for cluster in CLUSTER_ORDER
    }

    payload = {
        "schema_version": 1,
        "site": "brygguiden.dk",
        "brand": "Brygguiden",
        "language": "da-DK",
        "base_url": SITE_URL,
        "roadmap_point": "3.4",
        "publish_policy": PUBLISH_POLICY,
        "count": len(entries),
        "clusters": cluster_counts,
        "keywords": entries,
    }

    problems = validate_payload(payload, by_slug)
    if problems:
        raise SeedExportError("; ".join(problems))
    return payload


def render_json(payload: dict) -> str:
    return json.dumps(payload, ensure_ascii=False, indent=2) + "\n"


def _find_forbidden_tokens(value: object, path: str = "root") -> list[str]:
    hits: list[str] = []
    if isinstance(value, dict):
        for key, item in value.items():
            hits.extend(_find_forbidden_tokens(item, f"{path}.{key}"))
    elif isinstance(value, list):
        for idx, item in enumerate(value):
            hits.extend(_find_forbidden_tokens(item, f"{path}[{idx}]"))
    elif isinstance(value, str):
        lowered = value.casefold()
        for token in FORBIDDEN_TOKENS:
            if token in lowered:
                hits.append(f"forbudt brand/forfattertoken '{token}' i {path}: {value!r}")
    return hits


def validate_payload(
    payload: object,
    by_slug: dict[str, Page] | None = None,
    *,
    expected_payload: dict | None = None,
) -> list[str]:
    """Validerer hele søgeordseksporten mod 29-krav, 0 kannibalisering, draft-politik og brandregler."""
    if by_slug is None:
        by_slug = pages_catalog()

    problems: list[str] = []
    if not isinstance(payload, dict):
        return ["rodobjektet i JSON skal være et objekt"]

    if payload.get("site") != "brygguiden.dk":
        problems.append(f"ugyldigt site-felt: {payload.get('site')!r}")
    if payload.get("brand") != "Brygguiden":
        problems.append(f"ugyldigt brand-felt: {payload.get('brand')!r}")
    if payload.get("language") != "da-DK":
        problems.append(f"ugyldigt language-felt: {payload.get('language')!r}")
    if payload.get("base_url") != SITE_URL:
        problems.append(f"ugyldig base_url: {payload.get('base_url')!r}")
    if payload.get("publish_policy") != PUBLISH_POLICY:
        problems.append(
            f"top-level publish_policy skal være '{PUBLISH_POLICY}', fik {payload.get('publish_policy')!r}"
        )

    problems.extend(_find_forbidden_tokens(payload))

    entries = payload.get("keywords")
    if not isinstance(entries, list):
        problems.append("'keywords' skal være en liste")
        return problems

    if payload.get("count") != EXPECTED_COUNT:
        problems.append(f"count skal være {EXPECTED_COUNT}, fik {payload.get('count')!r}")
    if len(entries) != EXPECTED_COUNT:
        problems.append(f"forventede præcis {EXPECTED_COUNT} søgeord, fandt {len(entries)}")

    seen_norm: dict[str, int] = {}
    seen_folded: dict[str, int] = {}
    seen_slugs: dict[str, int] = {}
    seen_urls: dict[str, int] = {}
    seen_clusters: set[str] = set()

    for idx, entry in enumerate(entries, 1):
        if not isinstance(entry, dict):
            problems.append(f"række #{idx} skal være et objekt")
            continue

        keyword = str(entry.get("keyword") or "").strip()
        norm_kw = str(entry.get("normalized_keyword") or "").strip()
        slug = str(entry.get("slug") or "").strip()
        target_url = str(entry.get("target_url") or "").strip()
        cluster = str(entry.get("cluster") or "").strip()
        category = str(entry.get("category") or "").strip()
        intent = str(entry.get("intent") or "").strip()
        volume_tier = str(entry.get("volume_tier") or "").strip()
        difficulty_tier = str(entry.get("difficulty_tier") or "").strip()
        source_draft = str(entry.get("source_draft") or "").strip()
        page_title = str(entry.get("page_title") or "").strip()
        entry_policy = entry.get("publish_policy")

        if entry_policy != PUBLISH_POLICY:
            problems.append(
                f"række #{idx} ({slug or keyword}): publish_policy skal være '{PUBLISH_POLICY}', fik {entry_policy!r}"
            )
        if not keyword:
            problems.append(f"række #{idx}: keyword mangler")
        else:
            expected_norm = normalize_keyword(keyword)
            if norm_kw != expected_norm:
                problems.append(
                    f"række #{idx} ({keyword}): normalized_keyword={norm_kw!r} matcher ikke {expected_norm!r}"
                )
            if expected_norm in seen_norm:
                problems.append(
                    f"dubleret/kannibaliserende søgeord '{keyword}' i række #{idx} (allerede i #{seen_norm[expected_norm]})"
                )
            else:
                seen_norm[expected_norm] = idx

            folded = fold_keyword_key(keyword)
            if folded in seen_folded and seen_folded[folded] != idx:
                problems.append(
                    f"kannibaliserende variant '{keyword}' i række #{idx} kolliderer med række #{seen_folded[folded]}"
                )
            else:
                seen_folded[folded] = idx

        if not slug:
            problems.append(f"række #{idx}: slug mangler")
        else:
            if slug in seen_slugs:
                problems.append(
                    f"dubleret mål-slug '{slug}' i række #{idx} (allerede i #{seen_slugs[slug]})"
                )
            else:
                seen_slugs[slug] = idx

            expected_url = f"{SITE_URL}/{slug}/"
            if target_url != expected_url:
                problems.append(
                    f"række #{idx} ({slug}): target_url={target_url!r} skal være {expected_url!r}"
                )
            if target_url in seen_urls:
                problems.append(
                    f"dubleret target_url '{target_url}' i række #{idx} (allerede i #{seen_urls[target_url]})"
                )
            else:
                seen_urls[target_url] = idx

            page = by_slug.get(slug)
            if page is None:
                problems.append(f"række #{idx}: slug '{slug}' findes ikke i de byggede sider (sitegen/pages.py)")
            else:
                if page_title != page.title:
                    problems.append(
                        f"række #{idx} ({slug}): page_title matcher ikke bygget side ({page_title!r} != {page.title!r})"
                    )
                if source_draft != page.source:
                    problems.append(
                        f"række #{idx} ({slug}): source_draft matcher ikke bygget side ({source_draft!r} != {page.source!r})"
                    )

        if cluster not in REQUIRED_CLUSTERS:
            problems.append(f"række #{idx} ({slug}): ukendt cluster {cluster!r}")
        else:
            seen_clusters.add(cluster)

        if not category:
            problems.append(f"række #{idx} ({slug}): category mangler")
        if intent not in VALID_INTENTS:
            problems.append(f"række #{idx} ({slug}): ugyldig intent {intent!r}")
        if volume_tier not in VALID_TIERS:
            problems.append(f"række #{idx} ({slug}): ugyldig volume_tier {volume_tier!r}")
        if difficulty_tier not in VALID_TIERS:
            problems.append(f"række #{idx} ({slug}): ugyldig difficulty_tier {difficulty_tier!r}")

    missing_clusters = sorted(REQUIRED_CLUSTERS - seen_clusters)
    if missing_clusters:
        problems.append(f"manglende klynge(r): {', '.join(missing_clusters)}")

    missing_tools = [tool for tool in REQUIRED_TOOL_SLUGS if tool not in seen_slugs]
    if missing_tools:
        problems.append(f"manglende interaktive værktøjer: {', '.join(missing_tools)}")

    if expected_payload is not None and payload != expected_payload:
        problems.append("filens indhold afviger fra deterministisk eksport fra tools/cc_seed_export.py")

    return problems


def write_export(out_path: Path = OUTPUT_PATH, pages: list[Page] | None = None) -> Path:
    payload = build_export(pages)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(render_json(payload), encoding="utf-8")
    return out_path


def check_export(in_path: Path = OUTPUT_PATH, pages: list[Page] | None = None) -> list[str]:
    if not in_path.exists():
        return [f"filen findes ikke: {in_path}"]

    try:
        raw_text = in_path.read_text(encoding="utf-8")
        loaded = json.loads(raw_text)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as err:
        return [f"kan ikke læse gyldig UTF-8 JSON fra {in_path}: {err}"]

    by_slug = pages_catalog(pages)
    expected = build_export(list(by_slug.values()))
    problems = validate_payload(loaded, by_slug, expected_payload=expected)
    if not problems and raw_text != render_json(expected):
        problems.append(f"{in_path} har uens JSON-formatering; kør --write for deterministisk UTF-8-eksport")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Eksportér og validér de 29 prioriterede søgeord til Command Center."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="skriv deterministisk deploy/keywords-29.json")
    mode.add_argument("--check", action="store_true", help="validér eksisterende deploy/keywords-29.json")
    parser.add_argument("--file", default=str(OUTPUT_PATH), help="målfil (standard: deploy/keywords-29.json)")
    args = parser.parse_args(argv)

    target = Path(args.file)

    if args.write:
        try:
            written = write_export(target)
        except SeedExportError as err:
            print(f"FEJL: {err}", file=sys.stderr)
            return 1
        rel = written.relative_to(ROOT).as_posix() if written.is_relative_to(ROOT) else str(written)
        print(f"Skrev {EXPECTED_COUNT} søgeord (draft-kun, 0 kannibalisering) til {rel}")
        return 0

    problems = check_export(target)
    if problems:
        print(f"FEJL: {len(problems)} problem(er) i {target}:")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print(
        f"OK: {EXPECTED_COUNT}/{EXPECTED_COUNT} søgeord verificeret i {target} "
        "(1:1 mål-URL'er, 0 dubletter, 0 forbudte brandtokens, publish_policy=draft)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
