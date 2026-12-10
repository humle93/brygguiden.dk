---
last_mapped_commit: e45dff9a40616bd3b5a9ce4e94d24870961edc3b
last_mapped_at: 2026-12-10
---
# Tekniske Bekymringer og Gæld

**Analysis Date:** 2026-12-10

## Indhold, indeksering og live-paritet

**15 planlagte sider returnerer stadig HTTP 404 på live `brygguiden.dk`:**
- **Problem:** Ud af de 60 færdige forbrugerkladder i det statiske byg svarer 51 med `200` på `brygguiden.dk` (samt ældre sider målt før PR #9), mens 15 sider stadig er planlagt af Steamgears Autopilot og returnerer `404` (`docs/ROADMAP.md`, `docs/DEPLOY-PLAN.md`).
- **Filer:** `drafts/nye-sider/` (de 15 planlagte slugs), `docs/DEPLOY-PLAN.md`.
- **Konsekvens:** Interne links eller canonicals til de 15 adresser peger på ikke-publicerede URL'er indtil ejerens godkendelse af udgivelse.

**De 60 SVG-figurer skal uploades til `/wp-content/uploads/brygguiden/img/` på WordPress:**
- **Problem:** `tools/brygguiden_push.py` omskriver nu automatisk `src="/assets/img/..."` til `src="/wp-content/uploads/brygguiden/img/..."` ved push til WordPress, men selve de 60 SVG-filer skal fortsat uploades til uploads-mappen på live-serveren (`docs/DEPLOY-PLAN.md`).
- **Filer:** `assets/img/*.svg`, `tools/brygguiden_push.py`.
- **Konsekvens:** Hvis kladder med `<figure class="bg-figure">` vises på WordPress før SVG'erne er uploadet, giver figurerne 404 på live-sitet.

**`assets/ads.txt` i repoet har stadig pladsholder:**
- **Problem:** Det levende site (`https://brygguiden.dk/ads.txt`) returnerer `HTTP 200` med ejerens publisher-id, men repoets `assets/ads.txt` indeholder fortsat `pub-XXXXXXXXXXXXXXXX`, som kopieres til GitHub Pages (`build_site.py --check` udsteder advarsel).
- **Filer:** `assets/ads.txt`, `tools/build_site.py`.
- **Anbefaling:** Synkronisér `assets/ads.txt` med det verificerede publisher-id fra live-sitet.

## Legacy-rester og kodehygiejne

**Legacy text-domain og mønsterpræfiks i `assets/child-theme/functions.php`:**
- **Problem:** `assets/child-theme/functions.php` har fået fjernet `[[BUTIK]]` og opdateret footer-slugs i PR #9, men indeholder fortsat blokmønster-kategori `'kaffeguiden'`, text-domain `'kaffeguiden'` og hjælpefunktionen `kg_guide_boern()`, mens det nyere snippet `assets/brygguiden-child-functions.php` er rent opdateret. Også den ældre specifikation `docs/sider/kontakt.md` peger fortsat historisk på `/om-kaffeguiden/` og `/privatlivspolitik/`.
- **Filer:** `assets/child-theme/functions.php`, `assets/brygguiden-child-functions.php`, `docs/sider/kontakt.md`.
- **Konsekvens:** Lav risiko ved live drift pga. 301-redirects i Rank Math og `wp-plugin/brygguiden-redirects.php`, men kode- og dokumentationshygiejne bør ensartes.

**Brand-navn i Command Center seed-data:**
- **Problem:** `humle93/command-center/deploy/projects.seed.json` (linje 23 og 29) og `todos.seed.json` anvender stadig navnet `"Kaffeguiden"` for domænet `brygguiden.dk`.
- **Konsekvens:** Nye prompter/UI-visninger i Command Center kan arve det gamle navn, indtil seed/projektdata opdateres i Command Center.

## Infrastruktur, caching og AI-integration

**W3 Total Cache Redis-objektcache bypasses på Simply.com:**
- **Problem:** `objectcache.engine` står til `redis` mod `localhost:6379`, men Simply.com tilbyder ikke Redis på nuværende pakke (`docs/CACHING.md`). W3TC skriver bypass/pending-markørfiler ved hver request, så objektcachen lever nul sekunder på tværs af requests.
- **Løsning:** Skift til `file`-engine og ryd markørfiler efter ejerens godkendelse i AI Activity.

**Steamgears Autopilot mangler billednøgle og får HTTP 401 på MWAPI:**
- **Problem:** Dokumenteret i `humle93/steamgears-site/plugins/steamgears-autopilot/ROADMAP.md` (P42, P39): `brygguiden.dk` afviser MWAPI-nøglen (`HTTP 401`) og mangler billednøgle i AI Engine, hvilket har ført til 22–27 fejlede Pinterest-opslag (»needs a photo«).
- **Konsekvens:** Blokerer automatisk generering af AI-illustrationer (ROADMAP 6.4) og Pinterest-distribution (90-dages plan uge 7).

**Core Web Vitals ikke nyligt målt på mobil:**
- **Problem:** Delt PageSpeed-kvote var opbrugt ved kontrollen 9. december 2026 (`docs/DEPLOY-PLAN.md`), så live mobil LCP/INP/CLS efter udrulningen mangler måling.

## Manglende leverancer fra 90-dages planen

**Interaktive værktøjer mangler stadig:**
- **Problem:** `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md` kræver 3 interaktive værktøjer (`/udstyrs-finder/`, `/kaffe-beregner/`, Kaffeabonnement-sammenligner) samt e-mail capture, som ved kontrol stadig mangler i både repoet og på live-sitet (returnerede 404).
- **Filer:** `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md`.
- **Konsekvens:** Faserne mod dag-90 CRO og indtægtsmål kræver afklaring af, om værktøjerne bygges som dedikerede sider/blokke eller om scope justeres.

## Test- og miljøbegrænsninger

- **PHP-tests bruger in-memory WordPress-stubbe:** `tools/tests/test_bridge.py` kører nu 2 rigtige PHP-tests via `php`-CLI og `tools/verify.py` kører `php -l`, men den fulde kørsel mod en rigtig WordPress/MySQL-database (`wp_update_post`, `get_page_by_path`) kræver det levende miljø eller en staging-instans.

---

*Bekymringsanalyse: 2026-12-10*
