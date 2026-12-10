---
last_mapped_commit: e45dff9a40616bd3b5a9ce4e94d24870961edc3b
last_mapped_at: 2026-12-10
---
<!-- refreshed: 2026-12-10 -->
# Arkitektur

**Analysis Date:** 2026-12-10

## Systemoversigt

```text
┌─────────────────────────────────────────────────────────────────────────┐
│                    Kilde- og planlag (Git / Repo)                       │
├──────────────────────┬──────────────────────────┬───────────────────────┤
│  HTML-kladder (60)   │ SVG/WebP & CSS/PHP       │ Planer, Drift & Indeks│
│      `drafts/`       │       `assets/`          │ `docs/`, `docs/drift/`│
└──────────┬───────────┴────────────┬─────────────┴───────────┬───────────┘
           │                        │                         │
           ▼                        ▼                         ▼
┌─────────────────────────────────────────────────────────────────────────┐
│             Python Bygge-, Validerings- og Udrulningsværktøjer          │
│  `tools/build_site.py` · `tools/verify.py` · `tools/brygguiden_push.py` │
│  `tools/make_og_images.py` · `tools/job_runner.py` · `tools/sitegen/`   │
└──────────┬──────────────────────────────────────┬───────────────────────┘
           │                                      │
           ▼                                      ▼
┌─────────────────────────────┐      ┌────────────────────────────────────┐
│   Statisk HTML-site (`site/`)│      │    Live WordPress (`brygguiden.dk`)│
│   GitHub Pages (60 sider)   │      │  Simply.com · GeneratePress · Bridge│
│   `.github/workflows/site.yml`│     │  Command Center · Autopilot · MCP  │
└─────────────────────────────┘      └────────────────────────────────────┘
```

## Komponentansvar

| Komponent | Ansvar | Fil / Mappe |
| --- | --- | --- |
| Kildekladder | 60 forbrugerkladder med headerkommentar, brødtekst, tabel, figur og FAQPage JSON-LD | `drafts/` (`genudskrivning/`, `nye-sider/`, `0*.html`) |
| Driftsvejledninger | 9 interne SOP- og opsætningsvejledninger adskilt fra det offentlige site | `docs/drift/` |
| Figur- & OG-pipeline | Deterministisk SVG-generering pr. slug, `1200x630` `.webp` OG-billeder og idempotent markup | `tools/make_figures.py`, `tools/add_figures.py`, `tools/make_og_images.py`, `drafts/figures.json` |
| FAQPage-generator | Udtrækker FAQ-par og synkroniserer JSON-LD i alle 60 kladder | `tools/brygguiden_faq_schema.py` |
| Statisk site-generator | Pakker kladder (>= 800 ord) til 60 komplette sider, forside, 404, sitemap, OG/Article JSON-LD og 8 redirects | `tools/build_site.py`, `tools/sitegen/` (`pages.py`, `render.py`, `figures.py`) |
| Samlet verifikation | Kører 13 unit tests, Python-kompilering, link-, push-guard-, PHP-struktur/`php -l`- og roadmap-check | `tools/verify.py`, `tools/roadmap_status.py` |
| WordPress REST-udrulning | Opretter/opdaterer alle 60 kladder (altid kladde), omskriver billedstier og retter gammelt brand | `tools/brygguiden_push.py`, `tools/brygguiden_fix.py` |
| Signeret Bro (Bridge v0.2.0) | Idempotent job-API mellem Command Center og WP med karantæne (`bg_bridge_pending_*`) før publicering | `wp-plugin/brygguiden-bridge/`, `tools/bridge_client.py`, `tools/job_runner.py`, `tools/blueprint.py` |
| Tema- og AdSense-assets | 0-CLS AdSense CSS, forfatterboks, enkelt datoformat, footer-Kontakt og SVG-logo | `assets/brygguiden-adsense.css`, `assets/brygguiden-child-functions.php`, `assets/brygguiden-logo.svg` |

## Arkitekturmønster

**Samlet mønster:** Dual-target statisk indholdsgenerator og draft-first WordPress-styringsrepo med adskilte interne driftsvejledninger.

**Nøglekarakteristika:**
- **Repoet ejer ikke WordPress-kernen:** `brygguiden.dk` indeholder kildedokumenter, kladder, designassets, MU-pluginnet til broen og Python-CLI-værktøjer. WordPress-kernen ligger hos Simply.com.
- **Én kilde, to outputmål:** De 60 forbrugerkladder i `drafts/` driver både det statiske GitHub Pages-spejl (`tools/build_site.py`) og kladdeudrulningen til WordPress (`tools/brygguiden_push.py`), mens de 9 interne driftsvejledninger i `docs/drift/` holdes ude af bygget.
- **Draft-first håndhævet i kode:** Hverken `brygguiden_push.py` (`DRAFT_STATUS = "draft"`) eller `wp-plugin/brygguiden-bridge` (`import_draft`) må publicere direkte. Alle forslag (nye, opdaterede og live-mål) stager indholdet i `bg_bridge_pending_<md5(slug)>`, så `publish_job` kræver en signeret godkendelse (`X-BG-Approval`).
- **Minimal runtime-afhængighed:** Kernetools og broen bruger udelukkende Python 3.12 standardbibliotek (med `Pillow`/`PIL` i `tools/make_og_images.py`), og det statiske site bruger system-fonts uden eksterne CDN-kald.

## Lag og afhængigheder

**1. Indholds- og datakildelag (`drafts/`, `docs/drift/`, `assets/`, `docs/`):**
- Indeholder 60 forbrugerkladder (18 genudskrivninger, 38 nye sider, 4 fra `01–04`-serien), 0 stubbe under 800 ord (`drafts/UNPUBLISHED.md`), figurkortlægning (`drafts/figures.json`), 60 SVG-filer (`assets/img/`), standard-OG (`assets/brygguiden-og.webp`) og 9 interne driftsvejledninger (`docs/drift/`).
- De første 14 grundtekster ligger i søsterrepoet `humle93/steamgears-site/docs/library/kaffeguiden-*` og duplikeres ikke hertil som særskilte kildekopier (`AGENTS.md` regel 2).

**2. Genererings- og valideringslag (`tools/sitegen/`, `tools/*.py`):**
- `tools/sitegen/pages.py` udgør domænemodellen `Page` og validerer metadata-headers, slug-unikhed, ordtal ekskl. `<script>`/`<style>`, `MIN_WORDS = 800`, samt at `drafts/UNPUBLISHED.md` stemmer overens med oversprungne stubbe.
- `tools/sitegen/render.py` genererer skabelon-HTML med relative links, brødkrummer, Open Graph/Twitter-tags, `Article` + `BreadcrumbList` JSON-LD, `fetchpriority="high"` på figurer, byline (`Brygguiden Redaktionen`), 8 redirect-kortlægninger og fjerner WordPress-specifikke AdSense-pladsholdere (`clean_body()`).
- `tools/verify.py` verificerer hele repoets integritet via 7 kontroller inkl. 13 tests og `php -l`.

**3. Transport- og WordPress-integrationslag (`wp-plugin/`, `tools/bridge_client.py`, `tools/job_runner.py`):**
- `tools/blueprint.py` danner strukturerede JSON-pakker med `[[FILL: ...]]`-pladsholdere, som `validate()` blokerer fra afsendelse, indtil rigtig tekst er indsat.
- `tools/bridge_client.py` sender HMAC-signerede requests til `wp-plugin/brygguiden-bridge/includes/class-rest.php`.
- På serveren validerer `BG_Auth` tidsvindue + signatur + WP-capability, `BG_REST` validerer `X-BG-Job`-formatet (`[a-zA-Z0-9_-]{6,64}`), `BG_Store` sikrer idempotens pr. `X-BG-Job`, og `BG_Actions` udfører kun de 7 allowlistede handlinger.
- Command Center (`humle93/command-center`) og Steamgears Autopilot (`humle93/steamgears-site`) fungerer som eksternt kontrolplan for søgeordsfoder (`deploy/feed.seed.json`) og planlagt publicering, mens Novamira MCP/OAuth bruges til godkendte live-operationer.

## Dataflow

**Statisk byg- og publiceringsflow (`GitHub Pages`):**
1. Redaktør/agent opdaterer kladde i `drafts/` og opdaterer evt. `drafts/figures.json`.
2. `tools/make_figures.py` genererer `assets/img/<slug>.svg` (med `<title>`), `tools/add_figures.py` indsætter `<figure class="bg-figure">` med `fetchpriority="high"`, `tools/brygguiden_faq_schema.py` opdaterer `FAQPage` JSON-LD, og `tools/make_og_images.py` genererer `1200x630` `.webp` OG-billeder.
3. `tools/build_site.py --check` kalder `load_pages()` → udskriver 60 sider + forside/404/sitemap/robots/`ads.txt`/8 redirects/60 SVG/60 OG WebP til `site/` → verificerer H1=1, links (inkl. rå stier i HTML), JSON-LD, ordtal, figurer, OG-filer og unikke titler/alts/captions.
4. Push til `main` udløser `.github/workflows/site.yml`, der bygger og deployer `site/` til GitHub Pages.

**Kladde-til-WordPress-flow (via REST / Bridge / Command Center):**
1. Via REST-vej: `tools/brygguiden_push.py` læser `drafts/genudskrivning/`, `drafts/nye-sider/` og `drafts/0*.html` (alle 60 filer), stripper AdSense-pladsholdere, omskriver `/assets/img/` til `/wp-content/uploads/brygguiden/img/`, kører tør kørsel som standard og kræver `--apply` + `WP_USER`/`WP_APP_PASSWORD` for at skrive `status="draft"` med Rank Math-meta.
2. Via Bridge-vej: `tools/job_runner.py` bygger/indlæser JSON-blueprint → `validate()` afviser pladsholdere og < 800 ord → `BridgeClient.call("import_draft")` sender til `POST /wp-json/brygguiden/v1/jobs`.
3. `BG_Actions::import_draft()` stager altid indholdet i `bg_bridge_pending_<md5(slug)>`: nye/opdaterede kladder gemmes som `draft` med `content_hash`, mens eksisterende `publish`-sider returnerer `state: "awaiting_approval"` uden at ændre live-siden.
4. Menneskelig godkendelse udløser `job_runner.py --publish --job-id ... --content-hash ...`, som vedhæfter `X-BG-Approval` og lader `BG_Actions::publish_job()` udgive og rydde karantænen.

## Fejlhåndtering og sikkerhedskontroller

- **Fail-fast i statisk byg:** `load_pages()` stopper med `SystemExit`, hvis en header mangler `Slug`/`Titel`/`Rank Math Description`, ved duplikeret slug, eller hvis en side < 800 ord mangler i `drafts/UNPUBLISHED.md` (eller hvis `UNPUBLISHED.md` indeholder forældede rækker). `build_site.py --check` fejler også på ukendte interne `/slug/`-links eller gamle `/guides/`-stier i kladdernes HTML.
- **Dry-run som standard:** Alle muterende Python-scripts (`brygguiden_push.py`, `brygguiden_fix.py`, `bridge_client.py`, `job_runner.py`) er read-only/dry-run uden `--apply`.
- **Server-side validering i PHP:** `BG_REST::handle_job()` afviser ugyldig `X-BG-Job` (`422 bg_bad_job_id`); `BG_Actions::validate()` afviser tomme felter og `[[`/`{{`-pladsholdere; `write_ads_txt()` accepterer udelukkende `google.com, pub-<10+ cifre>, DIRECT, f08c47fec0942fa0`.
- **Revisionsspor:** `job_runner.py` skriver markdown-bevis til `reports/jobs/<job_id>.md`; `BG_Store::audit()` logger de seneste 500 handlinger i WordPress.

---

*Arkitekturanalyse: 2026-12-10*
