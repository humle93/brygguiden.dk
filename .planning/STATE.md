---
gsd_state_version: '1.0'
milestone: v1.0
milestone_name: Brygguiden Leverance & Monetisering
status: executing
progress:
  total_phases: 5
  completed_phases: 1
  total_plans: 4
  completed_plans: 2
  percent: 20
---

# Projektstatus: Brygguiden (`brygguiden.dk`)

## Project Reference

See: .planning/PROJECT.md (updated 2026-12-10)

**Core value:** Troværdige, faktatjekede danske kaffeguides uden opdigtede tests eller priser, hvor alle ændringer går gennem kladder først og verificeres før publicering.
**Current focus:** Phase 2 — Command Center App-Kode & 29 Søgeord (`02-01` færdig i repoet; `02-02` afventer live Command Center og WP-applikationsadgangskode; Fase 4 `assets/ads.txt` repo-paritet udført `2026-12-10`)

## Current Position

Phase: 2 of 5 (Command Center App-Kode & 29 Søgeord)
Plan: 1 of 2 in current phase (`02-01` complete; `02-02` pending live access; `04-01` repo `assets/ads.txt` parity complete, owner gates pending)
Status: In progress — Fase 1 verifikation genopfrisket (63 sider, 31/31 tests, 7/7 `verify.py`); Fase 2 delplan `02-01` leveret i repoet (`deploy/keywords-29.json`, `tools/cc_seed_export.py`); Fase 4 `assets/ads.txt` synkroniseret read-only til `pub-3051998776166018` med 2 regressionstests og 0 `build_site.py --check`-advarsler
Last activity: 2026-12-10 — Synkroniserede `assets/ads.txt` mod live `https://brygguiden.dk/ads.txt` (`pub-3051998776166018`), tilføjede `tools/tests/test_ads_txt.py` (+2 tests → 31/31 samlet, `REQUIRED_TESTS = 31`), oprettede Fase 4 `CONTEXT.md` + `04-01-PLAN.md` og genopfriskede Fase 1 verifikations-digest

Progress (GSD-planer): [██░░░░░░░░] 20% — 2 af 4 planlagte planer; ikke ejerens hovedtal
Progress (checkliste, nævner 39): 26/39 ✓ = 66,7 % pr. 10/12 — GSD 1 26/26, GSD 2 0/3, GSD 3 0/3, GSD 4 0/5, GSD 5 0/2. Genberegn med `python3 tools/roadmap_status.py --gsd`.

## Performance Metrics

**Velocity:**
- Total plans completed: 2
- Average duration: 8 min
- Total execution time: 0.27 hours

**By Phase:**

| Phase | Plans | Total | Avg/Plan |
|-------|-------|-------|----------|
| 1. Kladde-, Schema- og Live-HTTP-Baseline | 1/1 | 6 min | 6 min |
| 2. Command Center App-Kode & 29 Søgeord | 1/2 | 10 min | 10 min |
| 4. AdSense & Danske Affiliate-Netværk | 0/1 | - | - |

## Accumulated Context

### Decisions

- [Onboarding]: Konsoliderede `docs/ROADMAP.md` (26/39 = 67 %), `docs/DEPLOY-PLAN.md` og `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md` til 5 eksekveringsfaser med bevaret draft-first og nul live-mutationer.
- [Phase 1]: Verificerede og genopfriskede baseline read-only mod `tools/verify.py` (`REQUIRED_TESTS = 31`): 63 byggede sider (829–1.125 ord ekskl. `<script>`/`<style>`), 0 stubbe i `drafts/UNPUBLISHED.md`, 9 interne driftsvejledninger i `docs/drift/`, 63 gyldige `FAQPage` JSON-LD, 63 SVG + 63 OG WebP, 31/31 tests (inkl. 2 PHP CLI-tests, Node JS-test, 7 seed-eksporttests, 3 GSD-roadmaptests og 2 `ads.txt`-tests), 7/7 `verify.py`-kontroller (inkl. `php -l`) og `HTTP/2 200` på `/`, `/sitemap_index.xml` og `/robots.txt` (`2026-12-10T14:58:32Z`–`14:58:34Z`).
- [Interactive Tools / UNIFIED §1.2]: Implementerede de 3 interaktive danske værktøjer (`udstyrs-finder`, `kaffe-beregner`, `kaffeabonnement-sammenligner`) i `drafts/nye-sider/` med `.bg-tool`-CSS i `tools/site/style.css` + `assets/brygguiden-adsense.css`, 3 nye SVG-figurer + OG WebP (63/63 sider), interne links fra `guides-oversigt.html` og `FAQPage`-schema. Værktøjerne er udelukkende bygget i repoet og er **ikke** udrullet til live WordPress endnu.
- [Phase 2 / 02-01]: Implementerede `tools/cc_seed_export.py` og `deploy/keywords-29.json` med 29 kanoniske danske søgeord fordelt på 5 klynger (`udstyr` 9, `brygmetoder` 6, `boenner` 5, `vand-og-vedligehold` 6, `interaktive-vaerktoejer` 3) mappet 1:1 til 29 byggede forbrugerslugger, 0 kannibalisering (normaliseret + dansk translittereret nøgle), tvungen `publish_policy: "draft"` og 7 unit tests (`tools/tests/test_cc_seed_export.py`). `docs/ROADMAP.md` punkt `3.4` forbliver ærligt `◐`, da live Command Center-import og første måling stadig afventer.
- [Phase 4 / MON-01 repo-paritet]: Bekræftede live `https://brygguiden.dk/ads.txt` read-only (`google.com, pub-3051998776166018, DIRECT, f08c47fec0942fa0`), synkroniserede `assets/ads.txt` til `pub-3051998776166018` uden pladsholdere, tilføjede 2 regressionstests i `tools/tests/test_ads_txt.py` (`REQUIRED_TESTS = 31` i `tools/verify.py`) og opnåede `0 problem(er)` samt nul placeholder-advarsler i `tools/build_site.py --check`. `docs/ROADMAP.md` `5.1` fastholdes ærligt som `◐`, indtil ejeren bekræfter `Fundet`/Godkendt-status i Google AdSense UI (`CONTEXT.md` + `04-01-PLAN.md`).

### Pending Todos

- Forbind WordPress via applikationsadgangskode under Command Center → Moduler → Forbindelser (`CMD-01`), importér `deploy/keywords-29.json` i kørende Command Center med første måling (`CMD-02`), kør én draft-test i *Indholdsmaskinen* (`CMD-03`), og upload de 63 SVG-figurer + skift W3TC objektcache til `file` (`CMD-04`) i delplan `02-02`.
- Push de 3 nye værktøjskladder (`/udstyrs-finder/`, `/kaffe-beregner/`, `/kaffeabonnement-sammenligner/`) som kladder i WordPress, synkronisér `.bg-tool`-CSS til child-temaet, og gennemfør live mobil-/desktop-test efter ejerens godkendelse (`GROW-02`).
- Gennemfør Fase 4 ejer-gates i `04-01-PLAN.md`: bekræft AdSense `Fundet`/Godkendt i Google AdSense UI (`5.1`), forbind AdSense i Command Center (`5.2`), opret/godkend Partner-Ads og Adtraction (`5.3`–`5.4`) og test `/go/<navn>/`-links i ThirstyAffiliates (`5.5`).

### Blockers/Concerns

- Eksterne ejerafhængigheder for Fase 2 (`02-02`): WordPress-applikationsadgangskode under Command Center → Moduler → Forbindelser (`CMD-01`), kørende Command Center-instans til import af `deploy/keywords-29.json` og første SERP-måling (`CMD-02`), ejer-godkendelse af W3TC `objectcache.engine = file` (`docs/CACHING.md`) og upload af de 63 SVG-filer til `/wp-content/uploads/brygguiden/img/`.
- Eksterne ejerafhængigheder for Fase 3–5: TCF v2.2 CMP, Search Console, AdSense UI-godkendelse (`5.1` — repoets `assets/ads.txt` er nu synkroniseret), Partner-Ads/Adtraction, AI Engine-billednøgle og live-godkendelse/test af de 3 interaktive værktøjer (`GROW-02`).
- Målte blokeringer (kilder i `.planning/ROADMAP.md` → *Blokeringer*): ingen OpenAI-/billednøgle i AI Engine på brygguiden.dk (2/12); 23 fejlede Pinterest-opslag »needs a photo« (seneste opgørelse 10/12, tidligere 22 → 27); MWAPI-nøglen afvist med HTTP 401 (8/12 og 9/12); `assets/ads.txt`-pladsholderen er løst i repoet (`pub-3051998776166018`, 10/12).

## Session Continuity

Last session: 2026-12-10 14:58 UTC
Stopped at: `assets/ads.txt` synkroniseret read-only til live `pub-3051998776166018` (`tools/tests/test_ads_txt.py`, `31/31` tests, `7/7` `verify.py`, 0 `build_site.py --check`-advarsler), Fase 4 `CONTEXT.md` + `04-01-PLAN.md` oprettet og Fase 1-verifikation genopfrisket (`ver=passed`, 0 stale warnings); afventer ejerens WP-applikationsadgangskode (`02-02`) samt AdSense UI/affiliate-gates (`04-01`)
Resume file: None
