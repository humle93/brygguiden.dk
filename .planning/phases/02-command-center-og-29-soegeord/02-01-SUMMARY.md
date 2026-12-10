---
phase: 02-command-center-og-29-soegeord
plan: 01
subsystem: seo-seed-export
tags: [python, command-center, keywords, cannibalization, draft-first, unittest, brygguiden]
provides:
  - "Kanonisk 29-søgeordseksport i deploy/keywords-29.json mappet 1:1 til 29 byggede sider på brygguiden.dk (inkl. 3 interaktive værktøjer)"
  - "Deterministisk CLI-generator og kannibaliseringsvalidator tools/cc_seed_export.py (--write / --check) med tvungen publish_policy=draft"
  - "7 unit tests i tools/tests/test_cc_seed_export.py og opdateret REQUIRED_TESTS = 26 i tools/verify.py"
affects:
  - 02-command-center-og-29-soegeord
  - 03-cmp-og-search-console
actuals:
  tokens: 0
  tasks: 3
  commits: 1
tech-stack:
  added: []
  patterns:
    - "Deterministisk JSON-eksport med byte-paritetskontrol (--check) og sys.dont_write_bytecode = True"
    - "Dobbelt kannibaliseringskontrol: normaliseret nøgle + dansk æ/ø/å-translittereret nøgle samt 1:1 slug/target_url-unikhed"
key-files:
  created:
    - tools/cc_seed_export.py
    - deploy/keywords-29.json
    - tools/tests/test_cc_seed_export.py
    - .planning/phases/02-command-center-og-29-soegeord/CONTEXT.md
    - .planning/phases/02-command-center-og-29-soegeord/02-01-PLAN.md
    - .planning/phases/02-command-center-og-29-soegeord/02-01-SUMMARY.md
  modified:
    - tools/verify.py
    - README.md
    - docs/ROADMAP.md
    - .planning/ROADMAP.md
    - .planning/STATE.md
    - .planning/phases/01-kladde-og-live-verifikation/01-VERIFICATION.md
key-decisions:
  - "De 29 søgeord blev fordelt på 5 klynger (udstyr 9, brygmetoder 6, boenner 5, vand-og-vedligehold 6, interaktive-vaerktoejer 3) mod 100 % eksisterende slugs i tools/sitegen/pages.py"
  - "docs/ROADMAP.md punkt 3.4 fastholdes ærligt som ◐ og Fase 2 som ikke-afsluttet i .planning/ROADMAP.md, fordi live Command Center-import, SERP-måling og WP app-kode kræver kørende Command Center og ejer-login"
duration: 10min
completed: 2026-12-10
status: complete
---

# Fase 2 (Delplan 02-01): Command Center 29-søgeordseksport & Kannibaliseringsvalidator — Opsummering

**Byggede og verificerede den kanoniske repo-eksport af 29 danske søgeord (`deploy/keywords-29.json`) og validatoren `tools/cc_seed_export.py` med 1:1 mål-URL'er mod de byggede sider, 0 kannibalisering, tvungen `publish_policy: "draft"` og 7 nye unit tests (26/26 samlet).**

## Performance

- **Varighed:** ~10 min
- **Opgaver:** 3 af 3 gennemført i repoet
- **Nye/opdaterede artefakter:** `tools/cc_seed_export.py`, `deploy/keywords-29.json`, `tools/tests/test_cc_seed_export.py`, `tools/verify.py`, `README.md`, `docs/ROADMAP.md` samt `.planning/`

## Hvad blev bygget og verificeret

### 1. Kanonisk 29-søgeordseksport (`tools/cc_seed_export.py` + `deploy/keywords-29.json`)

| Klynge | Kategori | Antal | Dækkede slugs |
| --- | --- | --- | --- |
| `udstyr` | Udstyr og kværne | 9 | `espressomaskine`, `manuel-eller-fuldautomatisk-espressomaskine`, `kaffemaskine-med-kvaern`, `sage-barista-express-vs-delonghi-dedica`, `espressokvaern`, `kaffekvaern-til-filterkaffe`, `manuel-kaffekvaern`, `filterkaffemaskine`, `kaffevaegt` |
| `brygmetoder` | Brygmetoder | 6 | `pour-over`, `stempelkande`, `aeropress`, `mokkakande`, `cold-brew`, `stempelkande-vs-pour-over` |
| `boenner` | Bønner og ristning | 5 | `kaffeabonnement`, `lys-eller-moerk-ristning`, `kaffeboenner-opbevaring`, `kapselkaffe-vs-hele-boenner`, `arabica-vs-robusta` |
| `vand-og-vedligehold` | Vand, vedligehold og fejlfinding | 6 | `vandkvalitet-til-kaffe`, `vandfilter-til-espressomaskine`, `afkalkning-af-kaffemaskine`, `rens-kaffekvaern`, `kaffens-formaling`, `hvorfor-smager-kaffe-sur-eller-bitter` |
| `interaktive-vaerktoejer` | Interaktive værktøjer | 3 | `udstyrs-finder`, `kaffe-beregner`, `kaffeabonnement-sammenligner` |
| **Samlet** | **Alle 5 søjler** | **29** | **29 unikke byggede slugs (1:1 `https://brygguiden.dk/<slug>/`)** |

Valideringsregler håndhævet i `tools/cc_seed_export.py`:
- **Eksakt antal:** Præcis `29` søgeord (`count == 29`).
- **1:1 slug-eksistens:** Samtlige 29 slugs verificeres mod `tools/sitegen/pages.py` (`load_pages(verbose=False)`), inkl. match af `page_title` og `source_draft`.
- **Nul kannibalisering:** Dubletter afvises både efter `normalize_keyword()` og dansk translittereret `fold_keyword_key()` (`æ/ø/å` ↔ `ae/oe/aa`, bindestreg ↔ mellemrum) samt 1:1-unikhed på `slug` og `target_url`.
- **Tvungen kladdestatus:** Både rodniveau og alle 29 rækker kræver `publish_policy == "draft"`.
- **Brand- og forfatterværn:** Afviser forbudte legacy-tokens (`FORBIDDEN_TOKENS`).
- **Deterministisk paritet:** `--write` skriver deterministisk UTF-8 JSON; `--check` verificerer indhold og formatering 1:1 (exit `0` ved grøn, `1` ved fejl).

### 2. Unit tests og master-verifikation

- `tools/tests/test_cc_seed_export.py`: 7 tests dækker eksakt 29-antal og klynge-/værktøjsdækning, 1:1 slug-eksistens og afvisning af ukendt slug, afvisning af duplikeret og dansk-translittereret kannibalisering, afvisning af duplikeret mål-slug/`target_url`, tvungen `draft`-politik, brandværn og `--write`/`--check` CLI-paritet.
- `tools/verify.py`: `REQUIRED_TESTS` hævet fra `19` til `26`.

| Kontrol | Kommando | Resultat |
| --- | --- | --- |
| Søgeordseksport | `python3 -B tools/cc_seed_export.py --check` | `OK: 29/29 søgeord verificeret ... (1:1 mål-URL'er, 0 dubletter, 0 forbudte brandtokens, publish_policy=draft)` |
| Unit tests | `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools/tests -v` | `Ran 26 tests ... OK` |
| Master-verifikation | `python3 -B tools/verify.py` | `VERIFIKATION OK — 7 kontroller bestået` (`tests 26/26`, `python-kompilering`, `README-links`, `push-script`, `PHP-struktur inkl. php -l`, `roadmap-beregning 26/39`, `ingen håndskrevne fremskridtstal`) |
| Statisk sitebyg | `python3 -B tools/build_site.py --check --out /tmp/bg-site-check` | `63 sider skrevet`, `0 problem(er)` |
| FAQPage JSON-LD | `python3 -B tools/brygguiden_faq_schema.py --check` | `Alle FAQ-schemaer er gyldige.` (`63/63`) |

## Decisions & Deviations

- Ingen live WordPress- eller Command Center-mutationer er udført (efter krav).
- `docs/ROADMAP.md` punkt `3.4` forbliver ærligt `◐`, fordi `deploy/keywords-29.json` er klar og verificeret i repoet, mens den faktiske import og første SERP-måling i Command Center afventer live-adgang (`02-02`).

## Remaining Phase 2 Live Prerequisites (`02-02`)

1. **CMD-01:** Opret WordPress-applikationsadgangskode og forbind `brygguiden.dk` under Command Center → Moduler → Forbindelser (`docs/drift/wordpress-app-kode.html`).
2. **CMD-02 (live):** Importér `deploy/keywords-29.json` i det kørende Command Center og tag den første baseline SERP-/visningsmåling (`docs/drift/soegeord-i-command-center.html`).
3. **CMD-03:** Opsæt og gennemfør én testkørsel af *Indholdsmaskinen* med tvungen `draft`-status (`docs/drift/indholdsmaskinen.html`).
4. **CMD-04:** Upload alle 63 SVG-figurer til `/wp-content/uploads/brygguiden/img/` og skift W3TC `objectcache.engine` fra `redis` til `file` efter ejerens godkendelse (`docs/CACHING.md`).

## Self-Check: PASSED

- `deploy/keywords-29.json` passerer `python3 -B tools/cc_seed_export.py --check` (`✓`).
- Alle 26 unit tests og alle 7 kontroller i `tools/verify.py` består uden efterladt `__pycache__` (`✓`).
