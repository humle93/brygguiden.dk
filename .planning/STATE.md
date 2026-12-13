---
gsd_state_version: '1.0'
milestone: v1.0
milestone_name: Brygguiden Leverance & Monetisering
status: executing
progress:
  total_phases: 5
  completed_phases: 1
  total_plans: 6
  completed_plans: 2
  percent: 33
---

# Projektstatus: Brygguiden (`brygguiden.dk`)

## Project Reference

See: .planning/PROJECT.md (updated 2026-12-10)

**Core value:** Troværdige, faktatjekede danske kaffeguides uden opdigtede tests eller priser, hvor alle ændringer går gennem kladder først og verificeres før publicering.
**Current focus:** Phase 2 — Command Center App-Kode & 29 Søgeord (`02-01` færdig og verificeret i repoet; `02-02-PLAN.md` + `02-VERIFICATION.md` (`human_needed`) afventer ejerens WP-applikationsadgangskode; samtlige Faser 2–5 er nu planlagt)

## Current Position

Phase: 2 of 5 (Command Center App-Kode & 29 Søgeord)
Plan: 1 of 2 in current phase (`02-01` complete; `02-02` planned & `human_needed`; Phases 3, 4 & 5 planned with `CONTEXT.md` + `*-01-PLAN.md`)
Status: In progress (`human_needed`) — Fase 1 `passed` (63 sider, 31/31 tests, 7/7 `verify.py`); Fase 2 `02-01` færdig og `02-02` + `02-VERIFICATION.md` (`human_needed`) oprettet; Fase 3 (`03-01-PLAN.md`), Fase 4 (`04-01-PLAN.md`, `assets/ads.txt` pladsholder-advarsel løst i `deba0b7`) og Fase 5 (`05-01-PLAN.md`) fuldt planlagt uden live-mutationer
Last activity: 2026-12-10 — Oprettede `02-02-PLAN.md` og `02-VERIFICATION.md` (`status: human_needed`), samt `CONTEXT.md` + `*-01-PLAN.md` for Fase 3 (`03-cmp-tcf-og-search-console`) og Fase 5 (`05-ai-illustrationer-og-dag-90`); afstemte `.planning/ROADMAP.md` og `.planning/STATE.md` (inkl. lukket `assets/ads.txt` pladsholder-blokering fra `deba0b7`)

Progress (GSD-planer): [███░░░░░░░] 33% — 2 af 6 planlagte planer gennemført (`01-01`, `02-01`); ikke ejerens hovedtal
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
| 3. CMP/TCF v2.2 & Search Console | 0/1 | - | - |
| 4. AdSense & Danske Affiliate-Netværk | 0/1 | - | - |
| 5. AI-Illustrationer & Dag-90 Evaluering | 0/1 | - | - |

## Accumulated Context

### Decisions

- [Onboarding]: Konsoliderede `docs/ROADMAP.md` (26/39 = 67 %), `docs/DEPLOY-PLAN.md` og `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md` til 5 eksekveringsfaser med bevaret draft-first og nul live-mutationer.
- [Phase 1]: Verificerede og genopfriskede baseline read-only mod `tools/verify.py` (`REQUIRED_TESTS = 31`): 63 byggede sider (829–1.125 ord ekskl. `<script>`/`<style>`), 0 stubbe i `drafts/UNPUBLISHED.md`, 9 interne driftsvejledninger i `docs/drift/`, 63 gyldige `FAQPage` JSON-LD, 63 SVG + 63 OG WebP, 31/31 tests (inkl. 2 PHP CLI-tests, Node JS-test, 7 seed-eksporttests, 3 GSD-roadmaptests og 2 `ads.txt`-tests), 7/7 `verify.py`-kontroller (inkl. `php -l`) og `HTTP/2 200` på `/`, `/sitemap_index.xml` og `/robots.txt` (`2026-12-10T14:58:32Z`–`14:58:34Z`).
- [Interactive Tools / UNIFIED §1.2]: Implementerede de 3 interaktive danske værktøjer (`udstyrs-finder`, `kaffe-beregner`, `kaffeabonnement-sammenligner`) i `drafts/nye-sider/` med `.bg-tool`-CSS i `tools/site/style.css` + `assets/brygguiden-adsense.css`, 3 nye SVG-figurer + OG WebP (63/63 sider), interne links fra `guides-oversigt.html` og `FAQPage`-schema. Værktøjerne pushes som kladder i `02-02` og publiceres/live-testes i `03-01` efter ejerens ja.
- [Phase 2 / 02-01 & 02-02]: Implementerede `tools/cc_seed_export.py` og `deploy/keywords-29.json` (29 kanoniske danske søgeord, 1:1 mål-URL'er, 0 kannibalisering, `publish_policy: "draft"`, 7 unit tests) i `02-01`. Udskilte live-udrulningen til `02-02-PLAN.md` (`autonomous: false`: ejer WP app-kode → agent synkroniserer 63 kladder + 63 SVG, skifter W3TC cache `redis` → `file`, importerer 29 søgeord og tester *Indholdsmaskinen*) og dokumenterede status i `02-VERIFICATION.md` (`status: human_needed`).
- [Phase 3 / 03-01]: Planlagde `CONTEXT.md` og `03-01-PLAN.md` (`autonomous: false`) for Google TCF v2.2 CMP uden Complianz-dobbeltbanner, Site Kit/GSC med `sitemap_index.xml`, ejer-godkendt publicering/mobil+desktop-verifikation af de 3 interaktive værktøjer og de 15 planlagte Autopilot-indlæg samt mobil Core Web Vitals.
- [Phase 4 / MON-01 repo-paritet (`deba0b7`)]: Synkroniserede `assets/ads.txt` til live `pub-3051998776166018` med 2 regressionstests i `tools/tests/test_ads_txt.py` (`REQUIRED_TESTS = 31`) og nul `build_site.py --check`-advarsler; `assets/ads.txt`-pladsholderadvarslen er dermed lukket og ikke længere en åben blokering, mens `docs/ROADMAP.md` `5.1` fastholdes ærligt som `◐`, indtil ejeren bekræfter `Fundet`/Godkendt i Google AdSense UI (`04-01-PLAN.md`).
- [Phase 5 / 05-01, beslutning 13/12]: Genbrug de 39 eksisterende pin-aktiver fra PR #10; match til WordPress og de 23 historiske køelementer separat. Billednøgle og MWAPI er ikke længere krav. Ingen nye billeder eller betalte AI-kald; tekstautomation må kun bruge OpenRouter `:free` / `openrouter/free`. Bevar ejer-gates for liveændringer og Dag-90-beslutningen.

### Pending Todos

- **Fase 2 (`02-02-PLAN.md`):** Ejer opretter WP-applikationsadgangskode i Command Center (`CMD-01`) og godkender W3TC `file`-cache → agent synkroniserer 63 kladder + 63 SVG'er (`CMD-04`), importerer `deploy/keywords-29.json` med første måling (`CMD-02`) og tester *Indholdsmaskinen* (`CMD-03`).
- **Fase 3 (`03-01-PLAN.md`):** Aktivér TCF v2.2 CMP uden dobbeltbanner (`COMP-01`), forbind Site Kit/GSC + `sitemap_index.xml` (`COMP-02`), publicér og live-verificér de 3 interaktive værktøjer + 15 planlagte indlæg efter ejer-ja og mål mobil CWV (`COMP-03`).
- **Fase 4 (`04-01-PLAN.md`):** Bekræft AdSense `Fundet`/Godkendt i Google AdSense UI (`5.1`), forbind AdSense i Command Center (`5.2`), opret/godkend Partner-Ads og Adtraction (`5.3`–`5.4`) og test `/go/<navn>/`-links i ThirstyAffiliates (`5.5`).
- **Fase 5 (`05-01-PLAN.md`):** Afslut offline audit i PR #10, match eksisterende aktiver til WP og historisk Pinterest-kø, afklar manglende billeder uden ny generering, og efterprøv live efter ejerens godkendelse. Afklar CRO og gennemfør Dag-90 Go/No-Go.

### Blockers/Concerns

- **Åbne ejer-/nøgleblokeringer** (kilder i `.planning/ROADMAP.md` → *Blokeringer*):
  1. WP-applikationsadgangskode til Command Center mangler (`02-02` / `CMD-01`).
  2. TCF v2.2 CMP, Google Search Console, AdSense UI-godkendelse (`5.1`) og Partner-Ads/Adtraction-konti kræver ejerens login (`03-01`, `04-01`).
  3. Historisk: billednøgle manglede (2/12), MWAPI gav `HTTP 401` (8–9/12), og 23 Pinterest-opslag fejlede (10/12). Nøglefornyelser er udgået som afhængighed; resterende blokeringer er verificeret WP-/kømatch, adgang og Pinterest-standardadgang.
- **Lukket repo-blokering (`deba0b7`):** Pladsholder-advarslen i `assets/ads.txt` er løst (`pub-3051998776166018`, dækket af `tools/tests/test_ads_txt.py` og 0 advarsler i `tools/build_site.py --check`).

## Session Continuity

Last session: 2026-12-10 16:10 UTC
Stopped at: Samtlige 5 GSD-faser har nu fuld kontekst og eksekveringsplaner (`6` planer i alt: `01-01` og `02-01` gennemført i repoet; `02-VERIFICATION.md` = `human_needed`; `02-02`, `03-01`, `04-01` og `05-01` klar til ejer-gated udførelse); næste stoppunkt er ejerens WP-applikationsadgangskode til `02-02-PLAN.md`
Resume file: .planning/phases/02-command-center-og-29-soegeord/02-02-PLAN.md
