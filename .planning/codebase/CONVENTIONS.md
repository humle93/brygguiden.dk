---
last_mapped_commit: e45dff9a40616bd3b5a9ce4e94d24870961edc3b
last_mapped_at: 2026-12-10
---
# Kode- og Indholdskonventioner

**Analysis Date:** 2026-12-10

## Redaktionelle og brandmæssige konventioner

**Brand og sprog:**
- Brandnavnet er altid **Brygguiden** i logo (`assets/brygguiden-logo.svg`), titler, navigation, footer og nye tekster (`AGENTS.md` regel 1).
- Alt brugervendt indhold, dokumentation og commit-beskeder er på dansk, mens tekniske termer (fx `canonical`, `slug`, `FAQPage`, `CLS`, `HMAC`) beholdes på engelsk.
- Redaktionsnavnet er altid **Brygguiden Redaktionen** (aldrig `Humle91` eller personlige brugernavne).
- Datoer vises i ét entydigt format (`Opdateret: <dato>` eller `Publiceret: <dato>` hvis uændret — håndhævet i `assets/brygguiden-child-functions.php`).

**Indholdsstandard og E-E-A-T:**
- Hovedguider skal være **800–1.500 ord** (`MIN_WORDS = 800` i `tools/sitegen/pages.py` og `tools/blueprint.py`).
- Kladder under 800 ord må ikke udgives og skal dokumenteres eksplicit i `drafts/UNPUBLISHED.md`, ellers fejler `tools/build_site.py`.
- Ingen opdigtede produkttests, laboratoriemålinger eller eksakte dagspriser som facit — udstyrssider er købsguides med typiske prisintervaller (`docs/ROADMAP.md`).
- Hver HTML-kladde indledes med en maskinlæsbar HTML-kommentarheader:
  ```html
  <!--
  Titel: ...
  Slug: ...
  Rank Math Title: ...
  Rank Math Description: ...
  Rank Math Focus Keyword: ...
  Roadmap: ...
  -->
  ```
- Efterfulgt af `<figure class="bg-figure">` (med `fetchpriority="high"` samt unik alt-tekst og billedtekst pr. artikel), `<div class="bg-brew-box">` (det korte svar), brødtekst med `<figure class="wp-block-table">` sammenligningstabel, `<h2>Ofte stillede spørgsmål</h2>` (`<h3>`-spørgsmål + `<p>`-svar) og et inline `<script type="application/ld+json">` med gyldig `FAQPage`-markup genereret af `tools/brygguiden_faq_schema.py`.
- Interne driftsvejledninger placeres i `docs/drift/` i stedet for `drafts/nye-sider/`, så det offentlige forbruger-site og `build_site.py` holdes rent.

## Roadmap- og dokumentationsdisciplin

- **Ingen håndskrevne fremskridtstal uden for `docs/ROADMAP.md`:** `tools/verify.py` (`check_no_handwritten_numbers()`) scanner samtlige `*.md`-filer i repoet og fejler, hvis andre Markdown-filer indeholder mønstre som `<N> af <M> punkter`, `<N> % færdig/klar/kladde`, `<N> punkter` eller `alle <N> punkter`.
- Statusprocenter beregnes maskinelt af `tools/roadmap_status.py` ud fra `✓` / `◐` / `☐` i `docs/ROADMAP.md`.
- Grundteksterne til de første 14 guider ligger i `humle93/steamgears-site/docs/library/kaffeguiden-*` og duplikeres ikke hertil.

## Python-konventioner (`tools/`)

**Navngivning og struktur:**
- `from __future__ import annotations` øverst i modulerne.
- Type annotations anvendes konsekvent på funktioner, dataclasses (`Page` i `tools/sitegen/pages.py`) og returtyper.
- Modulkonstanter skrives i `UPPER_SNAKE_CASE` (`ROOT`, `MIN_WORDS`, `DRAFT_STATUS`, `REDIRECTS`); funktioner og variabler i `snake_case`.
- Indrykning med 4 mellemrum; UTF-8 encoding eksplicit angivet ved alle `read_text(encoding="utf-8")` / `write_text(..., encoding="utf-8")` kald.

**Import-organisering:**
1. `from __future__ import annotations`
2. Python standardbibliotek (alfabetisk)
3. `sys.path.insert(0, ...)` til lokal `tools/`-opløsning
4. Lokale importer (`sitegen`, `blueprint`, `bridge_client`, `roadmap_status`) med `# noqa: E402` hvor relevant

**Sikkerheds- og driftsmønstre i CLI:**
- **Tør kørsel som standard:** Scripts, der kan ændre WordPress (`brygguiden_push.py`, `brygguiden_fix.py`, `bridge_client.py`, `job_runner.py`), udfører aldrig skrivning uden `--apply`.
- **Tvungen draft-only:** `tools/brygguiden_push.py` hardcoder `DRAFT_STATUS = "draft"`, og `tools/verify.py` (`check_push_script()`) verificerer med regex, at `"status": "publish"` aldrig indføres.
- **Bytecode-fri verifikation:** `tools/verify.py` sætter `sys.dont_write_bytecode = True` og `PYTHONDONTWRITEBYTECODE=1`, så verifikationen ikke efterlader `.pyc` / `__pycache__` i arbejdstræet.
- **Dansk slug-translitterering:** `blueprint.py` (`slugify()`) og `pages.py` (`sort_key()`) mapper `æ→ae`, `ø→oe`, `å→aa` før `unicodedata.normalize("NFKD", ...)`, da Unicode-dekomponering ellers dropper danske specialtegn.

## PHP-konventioner (`wp-plugin/`, `assets/`)

- **Strict types & sikkerhedsguard:** Plugin-filer i `wp-plugin/brygguiden-bridge/` erklærer `declare(strict_types=1);` og starter med `if (!defined('ABSPATH')) { exit; }` (kontrolleret af `tools/verify.py` inkl. `php -l` når `php` er installeret).
- **WordPress coding style:** Snippets i `assets/` bruger WordPress-parentesafstand (`if ( ... )`), `esc_html()`, `esc_attr()`, `esc_url()`, `sanitize_title()` og `wp_safe_redirect()`.
- **Arkitekturlås:** `wp-plugin/brygguiden-bridge` må aldrig have vilkårlig PHP-eksekvering (`eval`/systemkald); kun eksplicitte allowlistede metoder i `BG_Actions`. `BG_REST::handle_job()` håndhæver `^[a-zA-Z0-9_-]{6,64}$` på `X-BG-Job`.
- **Autoload-bevidsthed:** Alle options i `BG_Store` oprettes med `autoload = 'no'`.

## CSS-konventioner (`assets/brygguiden-adsense.css`, `tools/site/`)

- CSS Custom Properties i `:root` (`--bg-page: #faf8f5`, `--accent: #b5651d`, `--text-main: #231c18`, `--font-sans`, `--font-serif`).
- Alle brugervendte AdSense-zoner skal bære klassen `.bg-ad-slot` + størrelsesklasse (`.bg-ad-top`, `.bg-ad-in-article`, `.bg-ad-bottom`, `.bg-ad-sidebar-sticky`, `.bg-ad-sidebar-box`) med eksplicit `min-height` og `ANNONCE`-label via `::before`.
- Ingen eksterne webfont-kald eller tredjeparts CSS-frameworks.

---

*Konventionsanalyse: 2026-12-10*
