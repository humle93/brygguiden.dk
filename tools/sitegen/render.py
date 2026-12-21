"""Skabeloner til det statiske site: head, header, footer, sider og sitemap."""

from __future__ import annotations

import html
import json

from .pages import SITE_URL, Page, rewrite_links, sort_key

LASTMOD = "2026-12-10"
UPDATED = "10. december 2026"

# Permanente omdirigeringer, som det statiske site selv kan udstede (meta refresh).
REDIRECTS = {
    "om-kaffeguiden": "om-brygguiden",
    "affiliate": "affiliate-og-reklame",
    "privatlivspolitik": "privatliv-og-cookies",
    "kaffekvaern": "kaffekvaern-til-filterkaffe",
    "kaffeboenner": "supermarkedskaffe-vs-friskristet",
    "espresso": "espressomaskine",
    "begynder-setup-hjemmebarista": "guides-oversigt",
    "wilfa-bodum-sage-delonghi-kaffekvaern": "kaffekvaern-til-filterkaffe",
}

NAV = (
    ("Forside", "", "forside"),
    ("Alle guides", "guides-oversigt/", "guides-oversigt"),
    ("Om", "om-brygguiden/", "om-brygguiden"),
    ("Kontakt", "kontakt/", "kontakt"),
)
FOOTER_NAV = (
    ("Om Brygguiden", "om-brygguiden/"),
    ("Sådan tester vi", "saadan-tester-vi/"),
    ("Affiliate og reklame", "affiliate-og-reklame/"),
    ("Privatliv og cookies", "privatliv-og-cookies/"),
    ("Kontakt", "kontakt/"),
)


def head(
    *,
    title: str,
    description: str,
    canonical: str,
    prefix: str,
    og_type: str = "website",
    og_image: str | None = None,
) -> str:
    image_url = og_image or f"{SITE_URL}/assets/brygguiden-og.webp"
    esc_title = html.escape(title, quote=True)
    esc_desc = html.escape(description, quote=True)
    return (
        "<!doctype html>\n"
        '<html lang="da-DK">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{html.escape(title)}</title>\n"
        f'<meta name="description" content="{esc_desc}">\n'
        f'<link rel="canonical" href="{canonical}">\n'
        '<meta property="og:locale" content="da_DK">\n'
        '<meta property="og:site_name" content="Brygguiden">\n'
        f'<meta property="og:type" content="{og_type}">\n'
        f'<meta property="og:title" content="{esc_title}">\n'
        f'<meta property="og:description" content="{esc_desc}">\n'
        f'<meta property="og:url" content="{canonical}">\n'
        f'<meta property="og:image" content="{image_url}">\n'
        '<meta property="og:image:width" content="1200">\n'
        '<meta property="og:image:height" content="630">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        f'<meta name="twitter:title" content="{esc_title}">\n'
        f'<meta name="twitter:description" content="{esc_desc}">\n'
        f'<meta name="twitter:image" content="{image_url}">\n'
        f'<link rel="icon" href="{prefix}assets/brygguiden-logo.svg" type="image/svg+xml">\n'
        f'<link rel="stylesheet" href="{prefix}assets/style.css">\n'
        f'<link rel="stylesheet" href="{prefix}assets/figures.css">\n'
        '<meta name="theme-color" content="#b5651d">\n'
        "</head>\n"
    )


def header(prefix: str, current: str = "") -> str:
    links = "".join(
        f'<a href="{prefix}{path}"{" aria-current=\"page\"" if key == current else ""}>{label}</a>'
        for label, path, key in NAV
    )
    return (
        '<a class="skip" href="#indhold">Spring til indhold</a>\n'
        '<header class="site-header">\n'
        '  <div class="inner">\n'
        f'    <a class="brand" href="{prefix}"><img src="{prefix}assets/brygguiden-logo.svg"'
        ' alt="Brygguiden" width="320" height="72"></a>\n'
        f'    <nav class="site-nav" aria-label="Hovedmenu">{links}</nav>\n'
        "  </div>\n"
        "</header>\n"
    )


def footer(prefix: str) -> str:
    links = "".join(f'<a href="{prefix}{path}">{label}</a>' for label, path in FOOTER_NAV)
    return (
        '<footer class="site-footer">\n'
        '  <div class="inner">\n'
        '    <p class="footer-brand">Brygguiden — danske guides om kaffe og kaffeudstyr.</p>\n'
        f'    <nav aria-label="Om og vilkår">{links}</nav>\n'
        '    <p class="footer-copy">© 2026 Brygguiden</p>\n'
        "  </div>\n"
        "</footer>\n"
    )


def figure(item: Page, prefix: str) -> str:
    """Figurblok med dansk alt-tekst og billedtekst; tom hvis kladden allerede har den."""
    if not item.figure or '<figure class="bg-figure">' in item.body:
        return ""
    alt = html.escape(item.figure["alt"], quote=True)
    caption = html.escape(item.figure["caption"])
    return (
        '<figure class="bg-figure">\n'
        f'  <img src="{prefix}{item.figure["file"]}" alt="{alt}"'
        ' width="960" height="540" fetchpriority="high" decoding="async">\n'
        f"  <figcaption>{caption}</figcaption>\n"
        "</figure>\n"
    )


def _article_and_breadcrumb_ld(item: Page, image_url: str) -> str:
    article_ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": item.title,
        "description": item.description,
        "image": image_url,
        "datePublished": LASTMOD,
        "dateModified": LASTMOD,
        "inLanguage": "da-DK",
        "mainEntityOfPage": {"@type": "WebPage", "@id": item.canonical},
        "author": {
            "@type": "Organization",
            "name": "Brygguiden Redaktionen",
            "url": f"{SITE_URL}/om-brygguiden/",
        },
        "publisher": {
            "@type": "Organization",
            "name": "Brygguiden",
            "url": f"{SITE_URL}/",
            "logo": {"@type": "ImageObject", "url": f"{SITE_URL}/assets/brygguiden-logo.svg"},
        },
    }
    breadcrumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Forside", "item": f"{SITE_URL}/"},
            {"@type": "ListItem", "position": 2, "name": "Alle guides", "item": f"{SITE_URL}/guides-oversigt/"},
            {"@type": "ListItem", "position": 3, "name": item.title, "item": item.canonical},
        ],
    }
    return (
        '<script type="application/ld+json">\n'
        + json.dumps(article_ld, ensure_ascii=False, separators=(",", ":"))
        + "\n</script>\n"
        '<script type="application/ld+json">\n'
        + json.dumps(breadcrumb_ld, ensure_ascii=False, separators=(",", ":"))
        + "\n</script>\n"
    )


def page(item: Page, slugs: set[str]) -> str:
    prefix = "../"
    og_image = f"{SITE_URL}/assets/og/{item.slug}.webp"
    breadcrumbs = (
        '<nav class="breadcrumbs" aria-label="Brødkrumme">'
        f'<a href="{prefix}">Forside</a> <span aria-hidden="true">›</span> '
        f'<a href="{prefix}guides-oversigt/">Guides</a> <span aria-hidden="true">›</span> '
        f'<span>{html.escape(item.title)}</span>'
        "</nav>"
    )
    return (
        head(
            title=item.seo_title or item.title,
            description=item.description,
            canonical=item.canonical,
            prefix=prefix,
            og_type="article",
            og_image=og_image,
        )
        + "<body>\n"
        + header(prefix, item.slug)
        + '<main id="indhold">\n'
        + breadcrumbs
        + "\n<article>\n"
        + f"<h1>{html.escape(item.title)}</h1>\n"
        + f'<p class="byline">Brygguiden Redaktionen · Opdateret: {UPDATED}</p>\n'
        + figure(item, prefix)
        + rewrite_links(item.body, slugs, prefix, set(REDIRECTS))
        + "\n</article>\n"
        + f'<p class="backlink"><a href="{prefix}guides-oversigt/">Se alle guides</a></p>\n'
        + "</main>\n"
        + footer(prefix)
        + _article_and_breadcrumb_ld(item, og_image)
        + "</body>\n</html>\n"
    )


def home(pages: list[Page]) -> str:
    cards = "\n".join(
        f'      <li><a href="{item.slug}/">'
        f'<span class="card-title">{html.escape(item.title)}</span>'
        f'<span class="card-text">{html.escape(item.description)}</span></a></li>'
        for item in sorted(pages, key=lambda entry: sort_key(entry.title))
    )
    return (
        head(
            title="Brygguiden — danske guides om kaffe, udstyr og brygning",
            description=(
                "Brygguiden samler danske guides om kaffe: brygmetoder, kværne, espressomaskiner, "
                "bønner, mælkekaffe og fejlfinding. Start med metoden, udstyret eller fejlfindingen."
            ),
            canonical=f"{SITE_URL}/",
            prefix="",
            og_type="website",
            og_image=f"{SITE_URL}/assets/brygguiden-og.webp",
        )
        + "<body>\n"
        + header("", "forside")
        + '<main id="indhold">\n'
        + '  <section class="hero">\n'
        + "    <h1>Bedre kaffe, én metode ad gangen</h1>\n"
        + f"    <p>Brygguiden er en dansk guideside om kaffe, udstyr og brygning derhjemme. "
        f"Her ligger alle {len(pages)} sider: brygmetoder og opskrifter, købsguides, bønner og "
        "ristning, mælkekaffe og fejlfinding. Hver side har en kort konklusion øverst, en "
        "fremgangsmåde og svar på de spørgsmål, der typisk kommer bagefter.</p>\n"
        + '    <p class="hero-links"><a class="button" href="guides-oversigt/">Find din guide</a>'
        ' <a class="button button-quiet" href="om-brygguiden/">Om Brygguiden</a></p>\n'
        + "  </section>\n"
        + '  <section class="all-pages">\n'
        + "    <h2>Alle sider</h2>\n"
        + '    <p class="section-note">Sorteret efter titel. Vil du have dem grupperet efter '
        'ærinde, så brug <a href="guides-oversigt/">guideoversigten</a>.</p>\n'
        + '    <ul class="guide-grid">\n'
        + cards
        + "\n    </ul>\n"
        + "  </section>\n"
        + "</main>\n"
        + footer("")
        + "</body>\n</html>\n"
    )


def not_found() -> str:
    prefix = "/"
    markup = (
        head(
            title="Siden findes ikke | Brygguiden",
            description="Siden findes ikke. Gå til forsiden eller find din guide i oversigten.",
            canonical=f"{SITE_URL}/404.html",
            prefix=prefix,
        )
        + "<body>\n"
        + header(prefix)
        + '<main id="indhold">\n'
        + '  <article class="not-found">\n'
        + "    <h1>Siden findes ikke</h1>\n"
        + "    <p>Adressen findes ikke her. Måske er den skrevet forkert, eller også er siden flyttet.</p>\n"
        + '    <p><a href="/">Til forsiden</a> · <a href="/guides-oversigt/">Alle guides</a></p>\n'
        + "  </article>\n"
        + "</main>\n"
        + footer(prefix)
        + "</body>\n</html>\n"
    )
    # En 404-side skal ikke pege på en canonical-adresse, der svarer 404.
    return markup.replace(
        f'<link rel="canonical" href="{SITE_URL}/404.html">\n',
        '<meta name="robots" content="noindex">\n',
    )


def redirect(source: str, target: str) -> str:
    """Lille statisk omdirigeringsside: rigtig 301 kræver serveren (WordPress)."""
    url = f"{SITE_URL}/{target}/"
    return (
        head(
            title="Siden er flyttet | Brygguiden",
            description=f"Siden /{source}/ er flyttet til /{target}/.",
            canonical=url,
            prefix="../",
        )
        .replace(
            "<head>\n",
            '<head>\n<meta name="robots" content="noindex, follow">\n'
            f'<meta http-equiv="refresh" content="0; url={url}">\n',
        )
        + "<body>\n"
        + header("../")
        + '<main id="indhold">\n'
        + "  <article>\n"
        + "    <h1>Siden er flyttet</h1>\n"
        + f'    <p>Indholdet ligger nu på <a href="../{target}/">{url}</a>. Du bliver sendt videre automatisk.</p>\n'
        + "  </article>\n"
        + "</main>\n"
        + footer("../")
        + "</body>\n</html>\n"
    )


def sitemap(pages: list[Page]) -> str:
    entries = [f"  <url><loc>{SITE_URL}/</loc><lastmod>{LASTMOD}</lastmod><priority>1.0</priority></url>"]
    for item in sorted(pages, key=lambda entry: entry.slug):
        entries.append(
            f"  <url><loc>{item.canonical}</loc><lastmod>{LASTMOD}</lastmod><priority>0.8</priority></url>"
        )
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )


def robots() -> str:
    return f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n"
