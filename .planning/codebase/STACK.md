---
last_mapped_commit: e45dff9a40616bd3b5a9ce4e94d24870961edc3b
last_mapped_at: 2026-12-10
---
# Teknologistak

**Analysis Date:** 2026-12-10

## Sprog

**Primær (repository-værktøjer og kladder):**
- Python 3.12 (standardbibliotek + Pillow) — Statisk site-builder (`tools/build_site.py`), OG WebP-generator (`tools/make_og_images.py`), verifikationssuite (`tools/verify.py`), roadmap-beregner (`tools/roadmap_status.py`), figurgenerator (`tools/make_figures.py`), FAQ-schema-værktøj (`tools/brygguiden_faq_schema.py`), WordPress REST-/bro-klienter (`tools/brygguiden_push.py`, `tools/brygguiden_fix.py`, `tools/bridge_client.py`, `tools/job_runner.py`).
- HTML5 & CSS3 — 60 artikelkladder i `drafts/` med inline `Schema.org` `FAQPage` JSON-LD (samt 9 interne driftsvejledninger i `docs/drift/`) og AdSense-optimeret CSS med 0 CLS (`assets/brygguiden-adsense.css`, `assets/child-theme/brygguiden-components.css`, `tools/site/style.css`, `tools/site/figures.css`).
- SVG 1.1 & WebP — 60 genererede artikelfigurer i `assets/img/<slug>.svg`, vektorlogo i `assets/brygguiden-logo.svg` og `1200x630` Open Graph-billeder (`assets/brygguiden-og.webp` + per-side `.webp` ved byg).

**Sekundær (WordPress-lag og CI):**
- PHP 8.2+ (`declare(strict_types=1)`) — MU-pluginnet Brygguiden Bridge (`wp-plugin/brygguiden-bridge/`, v0.2.0), omdirigeringsreserve (`wp-plugin/brygguiden-redirects.php`) samt GeneratePress child-tema-snippets (`assets/brygguiden-child-functions.php`, `assets/child-theme/functions.php`).
- YAML — GitHub Actions workflow til byg og deploy af det statiske site (`.github/workflows/site.yml`).

## Runtime og afhængigheder

**Miljø:**
- Python 3.12 (primært standardbibliotek: `argparse`, `dataclasses`, `html`, `html.parser`, `hmac`, `hashlib`, `json`, `pathlib`, `re`, `shutil`, `subprocess`, `unittest`, `urllib`, `wsgiref`, plus `Pillow`/`PIL` i `tools/make_og_images.py` til `.webp` OG-billeder). Ingen `requirements.txt` eller `pyproject.toml` i repoet.
- PHP CLI tilgængelig til `php -l` og isolerede plugin-enhedstests (`tools/tests/test_bridge.py`).
- WordPress (målt 8. december 2026: WordPress 7.1.5 / PHP på Simply.com Apache-hosting med HTTP/2) som live-runtime for `https://brygguiden.dk`.
- GitHub Pages via `ubuntu-latest` runner som sekundær statisk runtime (`.github/workflows/site.yml`).

**Package Manager:**
- Ingen ekstern lockfile i `brygguiden.dk`; hele kernetestsuiten (`verify.py`) og broen kører uden eksterne runtime-pakker, mens OG-generering anvender systemets/miljøets `Pillow`.

## Frameworks og komponenter

**Core (live WordPress hos Simply.com):**
- **GeneratePress** + eget child-tema — Hovedtema og layoutlag for `brygguiden.dk`; CSS-udvidelser i `assets/brygguiden-adsense.css` og funktioner i `assets/brygguiden-child-functions.php`.
- **WordPress Plugins:** Rank Math SEO (sitemaps, redirects og meta), Complianz (GDPR/samtykke), Site Kit by Google, Wordfence, Redirection, Really Simple Security og W3 Total Cache (`2.11.1`, `file_generic` page cache).
- **Steamgears Autopilot (`v7.115.1`):** Multi-site WordPress-plugin fra søsterrepoet `humle93/steamgears-site/plugins/steamgears-autopilot/` med site-detektion (`SGAP_Site`), søgeordsindtag (`SGAP_Keywords`) og planlagt publicering.
- **Brygguiden Bridge (`0.2.0`):** Signeret MU-plugin i `wp-plugin/brygguiden-bridge/` under REST-namespace `brygguiden/v1`.

**Testing:**
- Python `unittest` (`python3 -m unittest discover -s tools/tests`) med 13 tests fordelt på lokal WSGI `StubBridge`, PHP CLI `run_php()`-testsele, `BlueprintTest` og `SitegenAndBuildCheckTest` (`tools/tests/test_bridge.py`).
- Samlet verifikationsscript (`tools/verify.py`) med 7 automatiske kontroller inkl. `REQUIRED_TESTS = 13`, Python-kompilering (17 filer), link-, push-guard-, PHP-struktur/`php -l`- og roadmap-check.

**Build / Udvikling:**
- `tools/build_site.py` + `tools/sitegen/` (`pages.py`, `render.py`, `figures.py`) — Bygger `site/` (60 sider + forside + `404.html` + `sitemap.xml` + `robots.txt` + `ads.txt` + 8 redirect-stier + 60 SVG-figurer + 60 OG WebP-billeder).
- `tools/make_figures.py` og `tools/add_figures.py` — Genererer 60 deterministiske SVG-illustrationer (`960x540` med `<title>`) fra `drafts/figures.json` og indsætter `<figure class="bg-figure">` med `fetchpriority="high"`.
- `tools/make_og_images.py` — Genererer standard-OG `assets/brygguiden-og.webp` og side-specifikke `1200x630` `.webp`-billeder i `assets/og/<slug>.webp`.
- `tools/brygguiden_faq_schema.py` — Udtrækker `<h2>Ofte stillede spørgsmål</h2>` + `<h3>`/`<p>`-par og skriver `FAQPage` JSON-LD i alle 60 kladder.
- `tools/roadmap_status.py` — Beregner og validerer fremdriftstal direkte fra statusmarkeringerne (`✓`, `◐`, `☐`) i `docs/ROADMAP.md`.

## Nøgleafhængigheder og styring

**Kritiske interne moduler:**
- `tools/sitegen/pages.py` — Indlæser 60 kladder, fjerner AdSense-pladsholdere i statisk output, tæller ord uden `<script>`/`<style>`, håndhæver `MIN_WORDS = 800` og validerer mod `drafts/UNPUBLISHED.md`.
- `tools/sitegen/render.py` — Pakker kladder ind i responsivt HTML-skabelonlag med Open Graph/Twitter-tags, `Article` + `BreadcrumbList` JSON-LD og 8 redirect-kortlægninger uden eksterne font- eller CDN-kald (`system-ui` + `Georgia`).
- `assets/brygguiden-adsense.css` — Reserverer faste annoncehøjder (`min-height`: top 120 px, in-article 310 px, bund 320 px, sticky sidebar 630 px, sidebar-boks 280 px) for at sikre 0 CLS og skjuler tomme slots med `:has(ins.adsbygoogle[data-ad-status="unfilled"])`.
- `wp-plugin/brygguiden-bridge/includes/` (`class-auth.php`, `class-rest.php`, `class-actions.php`, `class-store.php`) — HMAC-SHA256-verifikation, `X-BG-Job`-validering, idempotens (`bg_bridge_jobs`), karantæne (`bg_bridge_pending_*` for både nye, opdaterede og publicerede sider) og revisionslog (`bg_bridge_audit`).

## Konfiguration

**Miljøvariabler (kun lokalt/CI ved kørsel mod WordPress, aldrig i git):**
- `WP_URL` — Standard `https://brygguiden.dk` (`tools/brygguiden_push.py`, `tools/brygguiden_fix.py`).
- `WP_USER` og `WP_APP_PASSWORD` — WordPress-applikationsadgangskode til Basic Auth ved `--apply`.
- `BRIDGE_SECRET` — Delt HMAC-hemmelighed defineret i `wp-config.php` på serveren (`wp-plugin/brygguiden-bridge/brygguiden-bridge.php`) og i `tools/bridge_client.py`.
- `BRIDGE_URL` — Standard `https://brygguiden.dk/wp-json/brygguiden/v1`.

**Build-konfiguration:**
- `.github/workflows/site.yml` — Kører `python3 tools/build_site.py --check` på Python 3.12 og deployer `site/` til GitHub Pages.
- `.gitignore` — Ekskluderer `__pycache__/`, `*.py[cod]` og genereret `site/`.

## Platformkrav

**Udvikling:**
- Python 3.12 + Pillow (`PIL`) + PHP CLI (til `php -l` og PHP-enhedstests i `test_bridge.py`).

**Produktion:**
- **WordPress-produktion:** Simply.com (Apache, HTTP/2, PHP 7.4+/8.2+), styret via Command Center (`humle93/command-center`), Novamira MCP/OAuth og Brygguiden Bridge (`0.2.0`).
- **Statisk spejl:** GitHub Pages bygget fra `main` ved hvert push.

---

*Stack-analyse: 2026-12-10*
