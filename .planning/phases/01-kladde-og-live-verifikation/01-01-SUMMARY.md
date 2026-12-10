---
phase: 01-kladde-og-live-verifikation
plan: 01
subsystem: verification
tags: [python, static-build, json-ld, faqpage, unittest, http-baseline, brygguiden]
provides:
  - "Verificeret statisk byg-baseline: 60 byggede sider (829-1125 ord ekskl. script/style), 0 stubbe i drafts/UNPUBLISHED.md, 60 SVG-figurer, 60 OG WebP-billeder, 8 redirects, 0 problemer"
  - "Verificeret test- og schema-baseline: 7/7 kontroller i verify.py (inkl. php -l), 13/13 unit tests i tools/tests/test_bridge.py, 60/60 gyldige FAQPage JSON-LD"
  - "Skanning af alle 60 forbrugerkladder (og 9 driftsfiler i docs/drift/): 0 Humle91-rester, 0 pladsholdere i drafts/, 0 utilsigtede Kaffeguiden-brandregressioner"
  - "Read-only live HTTP-baseline på brygguiden.dk: / (200), /sitemap_index.xml (200), /robots.txt (200), /ads.txt (200, 59 bytes), /om-kaffeguiden/ (301 -> /om-brygguiden/)"
affects:
  - 02-command-center-app-kode
  - 03-cmp-og-search-console
actuals:
  tokens: 0
  tasks: 3
  commits: 0
tech-stack:
  added: []
  patterns:
    - "Read-only baseline-verifikation med python3 -B og midlertidig outputmappe for at holde git-arbejdstræet rent"
    - "Draft-first garanti verificeret gennem test_bridge.py (WSGI + PHP CLI) og verify.py"
key-files:
  created:
    - .planning/phases/01-kladde-og-live-verifikation/01-01-PLAN.md
    - .planning/phases/01-kladde-og-live-verifikation/01-01-SUMMARY.md
    - .planning/phases/01-kladde-og-live-verifikation/01-VERIFICATION.md
  modified:
    - .planning/ROADMAP.md
    - .planning/STATE.md
    - .planning/REQUIREMENTS.md
    - .planning/PROJECT.md
key-decisions:
  - "Ingen kildefiler uden for .planning/ ændret; alle checks kørt read-only med --out /tmp og -B / PYTHONDONTWRITEBYTECODE=1"
  - "De dokumenterede forekomster af '[[…]]' i docs/drift/indholdsmaskinen.html og historiske 'Kaffeguiden'-nævnelser i drafts/nye-sider/om-brygguiden.html er verificeret som tilsigtet forklarende prosa og ikke regressioner"
duration: 6min
completed: 2026-12-10
status: complete
---

# Fase 1: Kladde-, Schema- og Live-HTTP-Baseline — Opsummering

**Komplet teknisk og redaktionel baseline verificeret mod `origin/main` (`e45dff9`) uden live-mutationer: 60 byggede sider, 0 stubbe, 60 gyldige FAQPage-schemaer, 13/13 unit tests, 7/7 verifikationskontroller (inkl. `php -l`) og `HTTP/2 200` på alle live kerneendepunkter.**

## Performance

- **Varighed:** ~6 min
- **Opgaver:** 3 af 3 gennemført
- **Filer oprettet/opdateret:** 7 filer udelukkende under `.planning/`

## Resultater og målte tal

### 1. Statisk byg, FAQ-schema, bro-tests og master-verifikation (`BASE-01`, `BASE-02`)

| Kontrol | Værktøj | Målt resultat |
| --- | --- | --- |
| Statisk byg | `tools/build_site.py` (`--check --out /tmp/brygguiden-site-check`) | **60 sider skrevet** (ordtal ekskl. `<script>`/`<style>`: **829–1.125 ord**), **0 stubbe** i `drafts/UNPUBLISHED.md`, **60 SVG-figurer**, **60 OG WebP-billeder** + standard `assets/brygguiden-og.webp`, **8 redirects**, **0 problem(er)** (forventet advarsel på `assets/ads.txt` placeholder `pub-XXXXXXXXXXXXXXXX`) |
| Unit tests | `tools/tests/test_bridge.py` (`unittest discover -s tools/tests -v`) | **13 af 13 tests bestået** på 0,682 s (`BridgeTest`: 8 inkl. 2 rigtige PHP CLI-tests, `BlueprintTest`: 3, `SitegenAndBuildCheckTest`: 2) |
| FAQPage JSON-LD | `tools/brygguiden_faq_schema.py` (`--check`) | **Alle FAQ-schemaer er gyldige** (60/60 forbrugerkladder har gyldig `FAQPage` JSON-LD) |
| Push-rapport (tør) | `tools/brygguiden_push.py` (`--report-only`) | **60 kladder** kontrolleret (`818–1.116 ord`), **0 problem(er)** |
| Master-verifikation | `tools/verify.py` | **VERIFIKATION OK — 7 kontroller bestået** (`tests 13/13`, `python-kompilering 17 filer`, `README-links 19`, `push-script altid kladde`, `PHP-struktur 9 inkl. php -l`, `roadmap-beregning 26/39 = 67 %`, `ingen håndskrevne fremskridtstal`) |

```bash
python3 -B tools/build_site.py --check --out /tmp/brygguiden-site-check && rm -rf /tmp/brygguiden-site-check
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools/tests -v
python3 -B tools/brygguiden_faq_schema.py --check
python3 -B tools/brygguiden_push.py --report-only
python3 tools/verify.py
```

*Miljønote:* Både `php -l` i `tools/verify.py` og de to PHP CLI-enhedstests i `tools/tests/test_bridge.py` kørte grønt mod `php`-binæren i containeren.

### 2. Skanning af alle 60 kladder og 9 driftsfiler for pladsholdere, forfatter og brand (`BASE-03`)

- **Samlede HTML-forbrugerkladder skannet i `drafts/`:** 60 (`18` i `drafts/genudskrivning/`, `38` i `drafts/nye-sider/`, `4` `0*.html` i `drafts/`: `01` 997 ord, `02` 1.047 ord, `03` 1.024 ord, `04` 1.022 ord i `INDEX.md`).
- **Interne driftsvejledninger skannet i `docs/drift/`:** 9 (`817–893 ord`).
- **`Humle91` / `humle93`:** **0** forekomster i alle 60 kladder og 9 driftsvejledninger.
- **`[[...]]` / aktive `{{...}}`-pladsholdere uden for JSON-LD:** **0** forekomster i alle 60 forbrugerkladder i `drafts/`. Eneste match i `docs/drift/` er redaktionel syntaks-forklaring (`[[…]]`) i `docs/drift/indholdsmaskinen.html`.
- **`Kaffeguiden`-brandregressioner:** **0** utilsigtede regressioner i kladder og **0** i `docs/drift/`. Eneste kladde med ordet er `drafts/nye-sider/om-brygguiden.html` (5 historiske forekomster, der forklarer navneskiftet til **Brygguiden**).
- **Supplerende observation uden for `drafts/`:** `assets/child-theme/functions.php` fik fjernet `[[BUTIK]]` i PR #9, men bevarer fortsat legacy text-domain/mønsterpræfiks `'kaffeguiden'` og hjælpefunktionen `kg_guide_boern()` (registreret i `.planning/codebase/CONCERNS.md`; produktionssnippettet `assets/brygguiden-child-functions.php` er rent).

### 3. Read-only live HTTP-baseline (`BASE-04`)

Udført `2026-12-10T03:25:47Z` via `curl -sSI` mod Simply.com Apache/HTTP/2 (ingen live WordPress-mutationer):

| URL | HTTP-status | Detaljer |
| --- | --- | --- |
| `https://brygguiden.dk/` | `HTTP/2 200` | `content-type: text/html; charset=UTF-8`, `server: Simply.com` |
| `https://brygguiden.dk/sitemap_index.xml` | `HTTP/2 200` | `content-type: text/xml; charset=UTF-8`, `x-robots-tag: noindex`, `cache-control: no-cache, no-store, must-revalidate, max-age=0` |
| `https://brygguiden.dk/robots.txt` | `HTTP/2 200` | `content-type: text/html; charset=UTF-8`, `server: Simply.com` (`User-agent: *`, `Sitemap: https://brygguiden.dk/sitemap_index.xml`) |
| `https://brygguiden.dk/ads.txt` *(ekstra)* | `HTTP/2 200` | `content-type: text/plain`, `content-length: 59` (live ejer-ID aktivt; repoets `assets/ads.txt` afventer synkronisering i Fase 4) |
| `https://brygguiden.dk/om-kaffeguiden/` *(ekstra)* | `HTTP/2 301` | `location: https://brygguiden.dk/om-brygguiden/`, `x-redirect-by: Rank Math` |

## Task Commits

Alle Fase 1-opgaver blev kørt read-only mod eksisterende kode og live-site og samles i ét atomisk planning-commit efter endt verifikation (`docs(planning): opret GSD .planning, kodebasekort og Fase 1 verifikation`).

## Files Created/Modified

- `.planning/phases/01-kladde-og-live-verifikation/01-01-PLAN.md` — Plan for Fase 1 baseline-verifikation
- `.planning/phases/01-kladde-og-live-verifikation/01-01-SUMMARY.md` — Denne måle- og resultatrapport
- `.planning/phases/01-kladde-og-live-verifikation/01-VERIFICATION.md` — Goal-backward verifikationsrapport
- `.planning/ROADMAP.md` — Fase 1 markeret `[x]` komplet
- `.planning/REQUIREMENTS.md` — `BASE-01`..`BASE-04` markeret `[x]` Complete
- `.planning/PROJECT.md` — `BASE-01`..`BASE-04` flyttet til Valideret
- `.planning/STATE.md` — Position rykket til Fase 2

## Decisions & Deviations

- **Ingen planafvigelser:** Alle 3 opgaver gennemført som planlagt uden ændring af kildekladder eller live WordPress.
- **Synkroniseret med PR #9 (`e45dff9`):** Efter rebase på opdateret `origin/main` afspejler samtlige tal i Fase 1 den strømlinede struktur med 60 forbrugerkladder (0 stubbe), 9 interne driftsvejledninger i `docs/drift/`, OG WebP-pipeline (`tools/make_og_images.py`), Brygguiden Bridge v0.2.0, 13 unit tests og `php -l`.
- **Tørre midlertidige stier:** Statisk byg blev testet med `--out /tmp/brygguiden-site-check` og opryddet bagefter for at undgå ændringer i arbejdskataloget.

## Next Phase Readiness

Fase 1-baseline er 100 % verificeret og grøn. Projektet er klar til **Fase 2: Command Center App-Kode & 29 Søgeord**, hvor næste trin kræver ejerens WordPress-applikationsadgangskode under Command Center → Moduler → Forbindelser (`CMD-01`..`CMD-04`).

## Self-Check: PASSED

- Alle 3 opgavekørsler gennemført og målt direkte (`✓`).
- 0 ændringer uden for `.planning/` og 0 live WordPress-mutationer (`✓`).
