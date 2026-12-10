---
last_mapped_commit: e45dff9a40616bd3b5a9ce4e94d24870961edc3b
last_mapped_at: 2026-12-10
---
# Kodebasestruktur

**Analysis Date:** 2026-12-10

## Mappelayout

```text
brygguiden.dk/
├── AGENTS.md                        # Arbejdsregler for agenter (brand, E-E-A-T, sprog, commit/push)
├── README.md                        # Projektoversigt og verifikationskommandoer
├── .gitignore                       # Ignorerer __pycache__/, *.py[cod] og genereret site/
├── .github/
│   └── workflows/
│       └── site.yml                 # CI/CD: python3 tools/build_site.py --check -> GitHub Pages
├── assets/
│   ├── ads.txt                      # ads.txt-skabelon (har pt. pub-XXXXXXXXXXXXXXXX pladsholder)
│   ├── brygguiden-adsense.css       # AdSense-optimeret CSS med faste annoncehøjder (0 CLS)
│   ├── brygguiden-child-functions.php # Child-tema snippet (forfatterboks, én dato, Kontakt, brand)
│   ├── brygguiden-logo.svg          # Brygguiden vektorlogo (320x72)
│   ├── brygguiden-og.webp           # Standard Open Graph WebP-billede (1200x630)
│   ├── child-theme/
│   │   ├── brygguiden-components.css # Komponent-CSS (.bg-brew-box, .bg-ad-slot, skjuler TRP)
│   │   └── functions.php            # Tidligere child-tema functions.php (indeholder kaffeguiden-nøgler)
│   └── img/                         # 60 genererede SVG-illustrationer (<slug>.svg, 960x540)
├── docs/
│   ├── BRIDGE-CONTRACT.md           # Kontrakt for signeret WordPress Bridge API (v0.2.0)
│   ├── CACHING.md                   # Målt cache-status på Simply.com (W3TC page + Redis-bypass)
│   ├── DEPLOY-PLAN.md               # Udrulningstrin, kontrolstatus, sitemap-diagnose og rollback
│   ├── MANUELLE-HANDLINGER.md       # Ejerafhængige trin i ROADMAP.md (login, konti, godkendelser)
│   ├── ROADMAP.md                   # Teknisk checkliste (kilde for tools/roadmap_status.py)
│   ├── UNIFIED-90-DAY-EXECUTION-PLAN.md # Fælles 12-ugers forretnings- og eksekveringsplan
│   ├── drift/                       # 9 interne drifts-, opsætnings- og AdSense/CRO-vejledninger
│   └── sider/
│       └── kontakt.md               # Oprindeligt udkast/specifikation til /kontakt/
├── drafts/
│   ├── 01-hvor-meget-kaffe-pr-kop.html # Komplet artikel fra 01-04-serien (997 ord i INDEX.md)
│   ├── 02-kaffens-formaling.html    # Udbygget artikel fra 01-04-serien (1047 ord i INDEX.md)
│   ├── 03-hvorfor-smager-kaffe-sur-eller-bitter.html # Udbygget artikel fra 01-04-serien (1024 ord)
│   ├── 04-afkalkning-af-kaffemaskine.html # Udbygget artikel fra 01-04-serien (1022 ord)
│   ├── figures.json                 # Kortlægning af alle 60 forbruger-slugs -> motivtema
│   ├── generatepress-date-fix.php   # Stand-alone PHP-snippet til enkelt datoformat
│   ├── reusable-blocks.html         # Genbrugelige HTML-blokke (affiliate, udstyr, produktboks)
│   ├── INDEX.md                     # Genereret indeks over alle 60 sider (via --index)
│   ├── UNPUBLISHED.md               # Liste over stubbe (0 pt.) samt hjælpefiler og docs/drift/
│   ├── genudskrivning/              # 18 udbyggede genudskrivninger af eksisterende WP-sider
│   └── nye-sider/                   # 38 nye forbruger- og tillidssider
├── tools/
│   ├── add_figures.py               # Indsætter <figure class="bg-figure"> i kladder (idempotent)
│   ├── blueprint.py                 # Bygger og validerer JSON-pakker til broen
│   ├── bridge_client.py             # HMAC-signeret REST-klient til brygguiden-bridge
│   ├── brygguiden_faq_schema.py     # Genererer/validerer FAQPage JSON-LD i alle 60 kladder
│   ├── brygguiden_fix.py            # REST-script til brandoprydning (Kaffeguiden -> Brygguiden)
│   ├── brygguiden_push.py           # Udruller 60 kladder til WP REST (altid kladde) + skriver INDEX.md
│   ├── build_site.py                # Statisk site-builder og validator (--check)
│   ├── job_runner.py                # Kører blueprint -> validering -> bro -> reports/jobs/ bevis
│   ├── make_figures.py              # Genererer 60 SVG-filer (med <title>) fra drafts/figures.json
│   ├── make_og_images.py            # Genererer 1200x630 OG WebP-billeder til standard- og sideskema
│   ├── roadmap_status.py            # Beregner og tjekker statusmarkeringer i docs/ROADMAP.md
│   ├── verify.py                    # Master-verifikationsscript (7 kontroller, REQUIRED_TESTS = 13)
│   ├── site/
│   │   ├── style.css                # Stylesheet til det statiske site
│   │   └── figures.css              # Figur-styling (.bg-figure) til det statiske site
│   ├── sitegen/
│   │   ├── __init__.py
│   │   ├── figures.py               # Emne-metadata (alt-tekst + dansk billedtekst)
│   │   ├── pages.py                 # Kladdeindlæsning, MIN_WORDS-tjek, ordtæller uden script, linkomskrivning
│   │   └── render.py                # HTML-skabeloner (forside, side, 404, 8 redirects, OG/Article JSON-LD, sitemap)
│   └── tests/
│       └── test_bridge.py           # 13 unit tests (WSGI Bridge, PHP CLI harness, Blueprint, Sitegen/BuildCheck)
├── wp-plugin/
│   ├── brygguiden-redirects.php     # Reserve-MU-plugin til 301-redirects (8 stier + /guides/<slug>/)
│   └── brygguiden-bridge/
│       ├── brygguiden-bridge.php    # MU-plugin entry point v0.2.0 (REST registrering + secret helper)
│       ├── readme.txt               # Installationsvejledning
│       └── includes/
│           ├── class-actions.php    # 7 allowlistede handlinger + validering + karantæne
│           ├── class-auth.php       # HMAC-SHA256 + timestamp + capability checks
│           ├── class-rest.php       # /jobs og /audit REST endpoints + X-BG-Job validering
│           └── class-store.php      # Idempotens, karantæne og audit-log i wp_options
└── .planning/                       # GSD projektstyring, kodebasekort og faseartefakter
```

## Mappers formål og nøgleplaceringer

**Indgange (Entry Points):**
- `tools/build_site.py` — Bygger hele det statiske HTML-site til `site/` (eller valgfri `--out` mappe).
- `tools/verify.py` — Samlet kvalitetsgate for hele repoet.
- `tools/brygguiden_push.py` — Synkroniserer alle 60 kladder til WordPress REST (med billedsti-omskrivning) og genererer `drafts/INDEX.md` med `--index`.
- `tools/job_runner.py` — Sender individuelle søgeords-blueprints gennem Brygguiden Bridge.
- `wp-plugin/brygguiden-bridge/brygguiden-bridge.php` — WordPress `rest_api_init`-hook.

**Kernelogik:**
- `tools/sitegen/pages.py`, `tools/sitegen/render.py`, `tools/sitegen/figures.py` — Parsing af kladder, oprensning af AdSense-markup, OG/JSON-LD og HTML-generering.
- `tools/make_og_images.py` — Generering af `1200x630` `.webp` Open Graph-billeder pr. side.
- `tools/roadmap_status.py` — Maskinel sandhed for statusberegningen i `docs/ROADMAP.md`.
- `wp-plugin/brygguiden-bridge/includes/` — Server-side håndhævelse af draft-first og godkendelsessignatur.

## Navnekonventioner

**Filer:**
- Kladder: `<slug>.html` i kebab-case med dansk ASCII-translitterering (`ae`, `oe`, `aa`, fx `kaffevaegt.html`, `saadan-tester-vi.html`).
- Figurer: `assets/img/<slug>.svg` matcher 1:1 med sidens slug og nøglen i `drafts/figures.json`.
- Python-scripts: `snake_case.py` i `tools/`.
- PHP-klasser i bridge: `class-<navn>.php` med `BG_<Navn>`-klasser og `bg_`-præfiksede funktioner/options.

**Mapper:**
- `drafts/genudskrivning/`: kun kladder, der opdaterer ældre tynde WordPress-sider in-place (18 filer).
- `drafts/nye-sider/`: nye forbruger- og tillidssider (38 filer).
- `drafts/0*.html`: udbyggede kerneartikler fra `01–04`-serien (4 filer, alle >= 997 ord).
- `docs/drift/`: interne driftsvejledninger, der ikke skal ud på det offentlige site (9 filer).

## Hvor nyt indhold og ny kode placeres

**Ny guide eller artikelkladde:**
- HTML-fil: `drafts/nye-sider/<slug>.html` (med headerkommentar, FAQ og >= 800 ord).
- Figurkortlægning: tilføj `"<slug>": {"motif": "...", "alt": "...", "caption": "..."}` (eller motivnavn) i `drafts/figures.json`, kør `python3 tools/make_figures.py` og `python3 tools/add_figures.py <slug>`.
- FAQ-schema: kør `python3 tools/brygguiden_faq_schema.py`.
- Indeks: kør `python3 tools/brygguiden_push.py --report-only --min-words 800 --index`.

**Nye hjælpescripts / tests:**
- CLI-værktøjer: `tools/<navn>.py` (husk `tools/verify.py` kompilerer alle `*.py` i repoet).
- Tests: `tools/tests/test_<modul>.py` (køres automatisk af `unittest discover -s tools/tests`).

## Særlige mapper

- `site/`: Genereret statisk output fra `tools/build_site.py`. **Commit:** Nej (listet i `.gitignore`; bygges frisk i GitHub Actions).
- `reports/jobs/`: Oprettes lokalt af `tools/job_runner.py` ved live `--apply` kørsler som job-bevis.
- `Claude Manual: Brygguiden.dk — Forretningsplan, Deploy & 90-Dages Roadmap (v2.0).docx`: Reference-manual i roden (binær `.docx`, kilde til 90-dages planen).

---

*Strukturanalyse: 2026-12-10*
