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

See: `.planning/PROJECT.md` · `.planning/ROADMAP.md` · `docs/ROADMAP.md`

**Core value:** Troværdige, faktatjekkede danske kaffeguides uden opdigtede tests eller priser, hvor alle ændringer går gennem kladder først og verificeres før publicering.
**Current focus:** Fase 2, plan `02-02` + forberedelse til Fase 3–4 (AdSense-afslag 17./27. dec. + `mwai/v1`-deaktivering + `SERPAPI_KEY` i Command Center).

## Current Position

Phase: 2 of 5 (Command Center App-Kode & 29 Søgeord)
Plan: 1 of 2 in current phase (`02-01` complete; `02-02` åben for `mwai/v1`, `SERPAPI_KEY`-måling og kladdetest)
Status: Opdateret med frisk live-scan **1. januar 2027**. Alle 3 beregnere, tidligere 404-stier, Complianz, Rank Math, `ads.txt` og `/go/timemore-c3/` (`HTTP 307`, Partner-Ads `58095`) er bekræftet live.
Last activity: 2027-01-01 — Live-scan: `133` publicerede indlæg, `21` sider, `0` uden billede / `0` under 300 ord i top 100.

Progress (GSD-planer): [███░░░░░░░] 33% — 2 af 6 planlagte planer gennemført (`01-01`, `02-01`); ikke ejerens hovedtal
Progress (checkliste, nævner 39): genberegn med `python3 tools/roadmap_status.py --gsd` (kilden er `docs/ROADMAP.md`).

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

### Live-verificeret 1. januar 2027 (erstatter ældre 10/12–17/12-antagelser)

- **Indhold:** `133` publicerede indlæg, `21` sider (`0` uden `featured_media`, `0` under 300 ord i top 100).
- **HTTP 200 & SEO:** `/`, `/robots.txt`, `/sitemap_index.xml`, `/ads.txt` (`pub-3051998776166018`), `/llms.txt`, `/.well-known/security.txt`, `/kaffe-beregner/`, `/udstyrs-finder/`, `/kaffeabonnement-sammenligner/`, `/kaffens-formaling/`, `/hvorfor-smager-kaffe-sur-eller-bitter/`, `/afkalkning-af-kaffemaskine/`.
- **Redirect & Partner-Ads:** `/abonnement-sammenligner/` viderestiller til `/kaffeabonnement-sammenligner/`; `/go/timemore-c3/` svarer `HTTP 307` til Partner-Ads (`partnerid=58095`).
- **Samtykke & brugere:** Complianz blocking aktiv (`cmplz_blocking=True`); `REST users` returnerer `HTTP 401`.
- **Fund der kræver handling:** `mwai/v1` og `mwai-ui/v1` er igen eksponeret i `/wp-json/` (`ai-engine` skal deaktiveres — rør aldrig `novamira`).

### Pending Todos (kun det, der reelt mangler)

- **Fase 2 (`02-02-PLAN.md`):**
  1. Bekræft og deaktivér `ai-engine` (`mwai/v1`).
  2. Indsæt `SERPAPI_KEY` i Command Center `.env`, så de 29 importerede søgeord i projekt 3 (`p3.db`) får første placeringsmåling.
  3. Gennemfør én verificeret prøveleverance (kladde) via *Indholdsmaskinen*.
- **Fase 3 (`03-01-PLAN.md`) & Fase 4 (`04-01-PLAN.md`):**
  1. Aflæs Googles nøjagtige AdSense-afslagsgrund fra 17./27. dec. i Politikcenter/Websites (genindsend **ikke** før årsagen er lukket).
  2. Kontrollér Rank Math-sitemappet mod GSC for eventuelle omdirigerede URL'er, og mål mobil Core Web Vitals.
  3. Eksporter første Partner-Ads affiliate-CSV til Command Center Phase 4.
- **Fase 5 (`05-01-PLAN.md`):**
  1. Gennemgå Prio 3-kladden (12V bil/camping, 26/12) — ingen nye uplanlagte kladder eller betalte AI-billedkald.
  2. Dag-90 Go/No-Go-evaluering.

### Blockers/Concerns

1. `SERPAPI_KEY` mangler i Command Centers `.env` (0 målinger på de 29 søgeord).
2. Google AdSense-afslag (17./27. dec.) kræver ejerens aflæsning i AdSense UI før eventuel genindsendelse.
3. `mwai/v1` er igen aktiv i `/wp-json/` ved live-scan 2027-01-01.
4. Præ-eksisterende `verify.py`-fejl på `main` (uden for GSD-synk): `drafts/nye-sider/kaffemaskine-til-bil-og-camping-12v-guide.html` (commit `e707799`) mangler forventede header-nøgler, og `docs/DEPLOY-PLAN.md` linje 206 udløser tekstmønster-tjekket i `verify.py`. Rettes separat i Phase 5 / ved næste draft-gennemgang.

## Session Continuity

Last session: 2027-01-01T23:25:00Z
Stopped at: Live-scan 2027-01-01 indarbejdet; rækkefølge låst i `command-center/.planning/PORTFOLIO-GSD-ORDER.md` (nr. 2 efter `command-center`).
Resume file: .planning/phases/02-command-center-og-29-soegeord/02-02-PLAN.md
