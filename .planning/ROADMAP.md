# Roadmap: Brygguiden (`brygguiden.dk`)

## Oversigt

Dette GSD-roadmap konsoliderer repoets tekniske checkliste (`docs/ROADMAP.md`: 26/39 = 67 %, med alle 39 checklisteelementer dækket af kladder i `drafts/` og interne vejledninger i `docs/drift/`), udrulningsplanen (`docs/DEPLOY-PLAN.md`) og 12-ugers forretningsplanen (`docs/UNIFIED-90-DAY-EXECUTION-PLAN.md`) i 5 eksekveringsfaser frem mod fuld AdSense-, affiliate- og Dag-90-evaluering. Det tekniske fundament (Fase 0–2 i `docs/ROADMAP.md`) er allerede færdigt i repoet; Fase 1 i GSD låser den verificerede baseline, mens Faser 2–5 lukker de 13 resterende ejer-, konto- og live-udrulningsafhængigheder (`◐`).

## Milestones

- 🚧 **v1.0 Brygguiden Leverance & Monetisering** - Phases 1–5 (in progress)

## Phases

**Phase Numbering:**
- Integer phases (1, 2, 3, 4, 5): Planlagt leverance- og verifikationsforløb fra baseline til Dag-90-beslutning
- Decimal phases (2.1, 2.2): Eventuelle akutte indskud (markeres med INSERTED)

- [x] **Phase 1: Kladde-, Schema- og Live-HTTP-Baseline** - Verificér alle 63 forbrugerkladder (0 stubbe), 63 byggede sider, FAQPage/Article JSON-LD, 26 tests, brand-/pladsholder-frihed og read-only live HTTP-baseline på brygguiden.dk.
- [ ] **Phase 2: Command Center App-Kode & 29 Søgeord** - Forbind WordPress via applikationsadgangskode, importér de 29 søgeord (`deploy/keywords-29.json` klar i repo), opsæt Indholdsmaskinen (kladde først), upload de 63 SVG-figurer til WP og løs W3TC objektcache.
- [ ] **Phase 3: CMP/TCF v2.2 & Search Console** - Verificér TCF v2.2 samtykkebanner med tydelig »Afvis«, forbind Site Kit og Search Console med sitemap, udgiv resterende 15 kladder efter godkendelse og mål mobil CWV.
- [ ] **Phase 4: AdSense & Danske Affiliate-Netværk** - Synkronisér `assets/ads.txt`, forbind AdSense i Command Center og aktivér godkendte Partner-Ads- og Adtraction-links via `/go/<navn>/`.
- [ ] **Phase 5: AI-Illustrationer & Dag-90 Evaluering** - Tilføj AI-illustrationer mærket »Illustration (AI)«, færdiggør eller afklar interaktive værktøjer/CRO og gennemfør Dag-90 Go/No-Go-evaluering.

## Fremdrift mod `docs/ROADMAP.md` (nævner: de 39 checklistepunkter)

Checklisten gentages ikke her — punkterne står i [`docs/ROADMAP.md`](../docs/ROADMAP.md). Tabellen nedenfor ordner dem i GSD-faser. Kolonnen *Punkter* læses maskinelt af `python3 tools/roadmap_status.py --gsd`, som tæller ✓ pr. fase ud fra markeringerne i `docs/ROADMAP.md` og fejler, hvis et punkt mangler eller er mappet to gange. Procent pr. fase = ✓ i fasens punkter / fasens punkter; samlet = alle ✓ / 39.

| Fase | Punkter | Ejer-handling | Agent-handling |
| --- | --- | --- | --- |
| GSD 1 | 0.1-0.8, 1.1-1.6, 2.1-2.5, 3.1, 3.2, 4.1, 6.1, 6.2, 6.3, 6.6 | — (afsluttet) | Holde `tools/verify.py`, `build_site.py --check` og FAQ-schema grønne |
| GSD 2 | 3.3, 3.4, 3.5 | Oprette WP-applikationsadgangskode i Command Center; godkende W3TC `file`-objektcache | Importere `deploy/keywords-29.json`, sætte *Indholdsmaskinen* op som kladde-først, uploade 63 SVG'er via MCP |
| GSD 3 | 4.2, 4.3, 4.4 | Vælge/aktivere TCF v2.2-CMP; bekræfte Search Console (Google-konto); godkende de planlagte sider | Verificere »Afvis« i privat browser, indsende sitemap via Site Kit, måle PageSpeed mobil |
| GSD 4 | 5.1, 5.2, 5.3, 5.4, 5.5 | Bekræfte AdSense UI-status (`Fundet`/Godkendt); konti hos Partner-Ads/Adtraction | `assets/ads.txt` synkroniseret til live `pub-3051998776166018` (10/12); oprette `/go/`-links med `rel="sponsored nofollow"`, testklik |
| GSD 5 | 6.4, 6.5 | Godkende liveændringer og Dag-90-beslutning | Validere og genbruge eksisterende billeder, afstemme Pinterest-kø, samle Dag-90-tal |

**Snapshot 10/12 2026** (output af `python3 tools/roadmap_status.py --gsd`; genberegn før brug — tallet her er ikke kilden):

| Fase | ✓ / punkter | % | Status |
| --- | --- | --- | --- |
| GSD 1 | 26/26 | 100 % | Complete (verificeret 10/12) |
| GSD 2 | 0/3 | 0 % | `human_needed` — repo-del `02-01` verificeret; live-plan `02-02` mangler måling og dokumenteret prøveleverance |
| GSD 3 | 0/3 | 0 % | Planlagt (`03-01-PLAN.md`) — afventer GSD 2 & ejerens CMP/GSC-opsætning |
| GSD 4 | 0/5 | 0 % | Planlagt (`04-01-PLAN.md`) — `assets/ads.txt` repo-paritet løst i `deba0b7`; live/UI afventer GSD 3 & ejer |
| GSD 5 | 0/2 | 0 % | Planlagt (`05-01-PLAN.md`) — afventer billedaudit, WP-/kømatch og livebevis |
| **I alt** | **26/39** | **66,7 %** | 13 ◐ har kladde/driftsguide, men handlingen er ikke udført |

> Plan-tælleren i `STATE.md` (`completed_plans/total_plans`) måler GSD-planer, ikke checklistepunkter. Ejerens tal er checkliste-tallet ovenfor (nævner 39).

## Blokeringer (målt, med kilde)

| Blokering | Målt | Kilde | Rammer | Løses af |
| --- | --- | --- | --- | --- |
| Historisk billednøgle manglede; ny nøgle er ikke en afhængighed | 2/12 2026 | `steamgears-site/docs/projektstatus.md` | Ingen ny billedgenerering i recovery | Genbrug eksisterende aktiver (PR #10) |
| Fejlede Pinterest-opslag »needs a photo« (ingen udvalgt billede) | 22 (2/12), 27 (3/12), 23 (10/12) | `steamgears-site/plugins/steamgears-autopilot/ROADMAP.md` | GSD 5 | Match eksisterende billeder og køelementer, verificér efter godkendelse |
| Historisk MWAPI `HTTP 401` | 8–9/12 2026 | `steamgears-site/plugins/steamgears-autopilot/ROADMAP.md` | Ikke længere aktiv afhængighed | Brug kun gratis OpenRouter til tekstautomation; ingen MWAPI-kald |
| ~~`assets/ads.txt` indeholder stadig `pub-XXXXXXXXXXXXXXXX`~~ **Løst i `deba0b7` (ikke længere åben repo-blokering):** synkroniseret til live `pub-3051998776166018` | 10/12 2026 (`curl` mod `https://brygguiden.dk/ads.txt`, `build_site.py --check` 0 advarsler, `test_ads_txt.py`) | `assets/ads.txt`, `tools/tests/test_ads_txt.py` (`deba0b7`) | GSD 4 (5.1 — `docs/ROADMAP.md` 5.1 forbliver `◐` indtil AdSense UI `Fundet`/Godkendt bekræftes) | Ejer bekræfter AdSense UI (`04-01` Task 2) |
| WP-applikationsadgangskode til Command Center mangler | 10/12 2026 (STATE) | `docs/ROADMAP.md` 3.3 | GSD 2 | Ejer (`02-02` Task 1) |

*Antagelse (ikke målt):* at de 23 fejlede opslag forsvinder, når udvalgte billeder er sat — det er pluginnets dokumenterede adfærd, men ikke efterprøvet på brygguiden.dk.

## 🚧 v1.0 Brygguiden Leverance & Monetisering (In Progress)

### Phase 1: Kladde-, Schema- og Live-HTTP-Baseline
**Goal**: Verificere og dokumentere en fuldt testet baseline for alle 63 forbrugerkladder i `drafts/`, det statiske byg (63 sider, 0 stubbe, 63 SVG + 63 OG WebP), `FAQPage` JSON-LD, fravær af pladsholdere/brandregressioner og read-only HTTP-svar på `https://brygguiden.dk` uden live-mutationer.
**Depends on**: Nothing (first phase)
**Requirements**: [BASE-01, BASE-02, BASE-03, BASE-04]
**Success Criteria** (what must be TRUE):
  1. `python3 -B tools/build_site.py --check` bygger alle 63 sider (>= 800 ord) med 0 problemer, 63 SVG-figurer, 63 OG WebP-billeder, 8 omdirigeringer og 0 stubbe i `drafts/UNPUBLISHED.md`.
  2. `python3 -B tools/verify.py` (7/7 kontroller inkl. `php -l` og 31/31 unit tests i `tools/tests/`) og `python3 -B tools/brygguiden_faq_schema.py --check` (63/63 gyldige FAQ-schemaer) består uden fejl.
  3. Skanning af alle 63 forbrugerkladder i `drafts/` bekræfter 0 `Humle91`-forekomster, 0 aktive `[[FILL]]`/`{{...}}`-pladsholdere og 0 utilsigtede `Kaffeguiden`-brandregressioner, mens de 9 interne vejledninger ligger adskilt i `docs/drift/`.
  4. Read-only `curl -sSI` mod `https://brygguiden.dk/`, `https://brygguiden.dk/sitemap_index.xml` og `https://brygguiden.dk/robots.txt` bekræfter `HTTP/2 200` uden ændringer på det levende site.
**Plans**: 1 plan

Plans:
- [x] 01-01: Kør fuld kladde-, schema-, brand-, unit-test- og read-only live-HTTP-verifikation og dokumentér baseline

### Phase 2: Command Center App-Kode & 29 Søgeord

**Kontrol 17/12 2026.** Projekt 3 har 29/29 mål og 0/29 målinger. WP REST virker. De 45 udgivne og 14 planlagte sider blev bevaret. Se [livekontrol](phases/02-command-center-og-29-soegeord/02-LIVE-20261217.md).

**Goal**: Etablere verificeret WordPress-forbindelse fra Command Center via applikationsadgangskode, forberede og importere de 29 prioriterede søgeord med første måling, aktivere kladde-først-flowet *Indholdsmaskinen*, uploade de 63 SVG-figurer til WP uploads og skifte W3TC objektcache (`docs/ROADMAP.md` 3.3–3.5, `docs/CACHING.md`).
**Depends on**: Phase 1
**Requirements**: [CMD-01, CMD-02, CMD-03, CMD-04]
**Success Criteria** (what must be TRUE):
  1. WordPress-applikationsadgangskode er forbundet under Moduler → Forbindelser i Command Center, og forbindelsestesten er grøn (`ROADMAP` 3.3).
  2. De 29 søgeord er valideret i `deploy/keywords-29.json` via `tools/cc_seed_export.py` (1:1 mål-URL'er, 0 kannibalisering, `publish_policy: "draft"`), importeret i kørende Command Center, og første baseline-måling ligger i Command Center (`ROADMAP` 3.4).
  3. *Indholdsmaskinen* er sat op med tvungen `draft`-status og har bestået én testkørsel uden publicering (`ROADMAP` 3.5).
  4. W3TC `objectcache.engine` er skiftet fra `redis` til `file` efter ejerens godkendelse, og de 63 SVG-filer ligger i `/wp-content/uploads/brygguiden/img/` svarende til sti-omskrivningen i `tools/brygguiden_push.py`.
**Plans**: 2 plans

Plans:
- [x] 02-01: Byg og verificér kanonisk 29-søgeordseksport (`deploy/keywords-29.json`), kannibaliseringsvalidator (`tools/cc_seed_export.py`) og 7 unit tests
- [ ] 02-02: Ejer opretter WP-applikationsadgangskode; agent synkroniserer 63 kladder + 63 SVG'er, skifter W3TC cache fra `redis` til `file`, importerer 29 søgeord i Command Center og tester *Indholdsmaskinen*

### Phase 3: CMP/TCF v2.2 & Search Console
**Goal**: Sikre GDPR-compliant Google CMP (TCF v2.2) med tydelig »Afvis«-funktion, bekræfte domænet i Google Search Console via Site Kit med indsendt `sitemap_index.xml`, publicere/verificere de 3 interaktive værktøjer samt de resterende 15 Autopilot-kladder efter ejerens godkendelse og måle mobil Core Web Vitals (`docs/ROADMAP.md` 4.2–4.4).
**Depends on**: Phase 2
**Requirements**: [COMP-01, COMP-02, COMP-03]
**Success Criteria** (what must be TRUE):
  1. Google-certificeret CMP/TCF v2.2-banner vises i privat browser uden dobbeltbanner fra Complianz, og »Afvis« blokerer annoncer/sporing (`ROADMAP` 4.2).
  2. Site Kit og Google Search Console er forbundet, og `sitemap_index.xml` viser status »Lykkedes« uden kritiske indekseringsfejl (`ROADMAP` 4.3).
  3. De 3 interaktive værktøjer (`/udstyrs-finder/`, `/kaffe-beregner/`, `/kaffeabonnement-sammenligner/`) og de 15 planlagte Autopilot-sider svarer `200` på `brygguiden.dk` efter ejerens godkendelse (op fra 51 målt 9. dec.), og mobil PageSpeed/CWV er grøn uden røde målinger (`ROADMAP` 4.4).
**Plans**: 1 plan

Plans:
- [ ] 03-01: Aktivér TCF v2.2 CMP + Site Kit/GSC, live-verificér de 3 interaktive værktøjer og 15 planlagte indlæg efter ejer-ja, og mål mobil CWV

**Livekontrol 15/12:** Alle 63 SVG-filer til Plan 02-02 er tilgængelige. 21 af 29 validerede søgeord er importeret i det kørende Command Center. Placeringer er ikke målt, og Brygguidens WordPress-forbindelse returnerede HTTP 401. [Liveimport og afvigelser](../docs/ROADMAP.md#command-center--liveimport-15-december-2026). Plan 03-01's sitemap svarer og viser 91 URL'er, herunder den gamle `/om-kaffeguiden/`, der viderestiller. Search Console-status, Command Center-kladdetest og W3TC er endnu ikke verificeret. [Måling og næste kontroller](../docs/ROADMAP.md#søgesynlighed-og-livekontrol--15-december-2026).

### Phase 4: AdSense & Danske Affiliate-Netværk
**Goal**: Synkronisere `assets/ads.txt` i repoet med ejerens verificerede `pub-`-id på live-sitet, forbinde AdSense i Command Center og aktivere godkendte danske affiliate-programmer (Partner-Ads, Adtraction) som `/go/<navn>/` med korrekt reklamemarkering (`docs/ROADMAP.md` 5.1–5.5).
**Depends on**: Phase 3
**Requirements**: [MON-01, MON-02, MON-03, MON-04]
**Success Criteria** (what must be TRUE):
  1. `assets/ads.txt` i repoet matcher live `https://brygguiden.dk/ads.txt` med ejerens publisher-id, og Google AdSense viser godkendt/`Fundet` status (`ROADMAP` 5.1).
  2. AdSense-integrationen i Command Center (Sites & AdSense) er aktiv (`ROADMAP` 5.2).
  3. Mindst ét dansk kaffeaffiliate-program er godkendt hos Partner-Ads og ansøgninger hos Adtraction er aktive (`ROADMAP` 5.3, 5.4).
  4. Prioriterede `/go/<navn>/`-links i ThirstyAffiliates omdirigerer korrekt med `rel="sponsored nofollow"`, synlig reklamemarkering og bekræftet testklik (`ROADMAP` 5.5).
**Plans**: 1 plan

Plans:
- [ ] 04-01: `assets/ads.txt`-paritet udført i repoet (`pub-3051998776166018`, `deba0b7`); bekræft AdSense UI (`Fundet`/Godkendt), aktivér AdSense-kobling i Command Center og udrul Partner-Ads/Adtraction `/go/`-links

### Phase 5: AI-Illustrationer & Dag-90 Evaluering
**Goal**: Validere og genbruge eksisterende AI-illustrationer mærket »Illustration (AI)«, afstemme Pinterest-køen, færdiggøre CRO/e-mail-afklaring og gennemføre Dag-90 Go/No-Go. Ingen nye billeder, betalte AI-kald eller MWAPI.
**Depends on**: Phase 4
**Requirements**: [GROW-01, GROW-02, GROW-03]
**Success Criteria** (what must be TRUE):
  1. Eksisterende artikelbilleder og pins er valideret offline; entydigt WP-/kømatch er dokumenteret, og godkendte featured-media-ændringer er live-verificeret med »Illustration (AI)«-mærkning og uden nye billedfejl (`ROADMAP` 6.4).
  2. De tre interaktive værktøjer (`/udstyrs-finder/`, `/kaffe-beregner/`, `/kaffeabonnement-sammenligner/`) har dokumenteret live CRO / e-mail capture eller en eksplicit scope-afklaring fra ejeren (`GROW-02`).
  3. Dag-90 rapport med GSC-placeringer, affiliate-klik, konverteringsrate, kommission og RPM foreligger med en dokumenteret Go/No-Go-beslutning (`ROADMAP` 6.5).
**Plans**: 1 plan

Plans:
- [ ] 05-01: Validér og genbrug eksisterende billeder, afstem Pinterest-køen efter ejerens godkendelse og gennemfør Dag-90 Go/No-Go-evaluering

## Progress

**Execution Order:**
Phases execute in numeric order: 1 → 2 → 3 → 4 → 5

| Phase | Plans Complete | Status | Completed |
| --- | --- | --- | --- |
| 1. Kladde-, Schema- og Live-HTTP-Baseline | 1/1 | Complete | 2026-12-10 |
| 2. Command Center App-Kode & 29 Søgeord | 1/2 | In progress (`human_needed` på `02-02`) | - |
| 3. CMP/TCF v2.2 & Search Console | 0/1 | Planned | - |
| 4. AdSense & Danske Affiliate-Netværk | 0/1 | Planned (`assets/ads.txt` paritet i `deba0b7`) | - |
| 5. AI-Illustrationer & Dag-90 Evaluering | 0/1 | Planned | - |

## Driftskontrol 16. december 2026

29/29 mål bestod lokalt. 63/63 SVG-filer svarede korrekt. W3TC viste 56/95 diskcache-træffere. WordPress viste 9 indlæg i kladde og 15 planlagte. Ingen masseændring af publicerede indlæg. Seneste dokumenterede CC-import var 21/29. Forbindelse, første måling, kladdeparitet og prøveleverance er stadig ikke verificeret.

17 af 18 planlagte /go/-stier gav HTTP 307 med korrekt Partner-Ads-kode via ThirstyAffiliates. 12 eksisterende links fik ændret statuskode, og 5 nye fik KitchenOne-destinationer. Timemore C3 afventer gyldig produktside. Ingen salg eller provision verificeret. AI Engine er deaktiveret. security.txt er aktiv. MU-plugin ligger lokalt i deploy/, da serveren afviste PHP-upload uden for sandkassen. /kaffeabonnementer/ giver fortsat 404.

## Live-scan 1. januar 2027

**Faktisk tilstand målt live over HTTPS + WP REST (1. januar 2027):**

- **Publiceret indhold:** `133` publicerede indlæg og `21` sider (`0` uden udvalgt billede og `0` under 300 ord i de første 100 indlæg).
- **Teknisk bundlag (`HTTP 200`):** `/`, `/robots.txt`, `/sitemap_index.xml`, `/ads.txt` (`pub-3051998776166018`), `/llms.txt` og `/.well-known/security.txt` (`kontakt@brygguiden.dk`). `1` canonical, `1` meta-description, `1` H1 og `cmplz_blocking=True` på både forside og seneste indlæg.
- **Værktøjer og tidligere 404-stier (`HTTP 200`):** `/kaffe-beregner/`, `/udstyrs-finder/`, `/kaffeabonnement-sammenligner/` (samt `/abonnement-sammenligner/` → redirect til `/kaffeabonnement-sammenligner/`), `/kaffens-formaling/`, `/hvorfor-smager-kaffe-sur-eller-bitter/` og `/afkalkning-af-kaffemaskine/`.
- **Affiliate (`/go/`):** `/go/timemore-c3/` svarer nu `HTTP 307` videre til Partner-Ads (`partnerid=58095`).
- **Åbne krav (kun det, der reelt mangler — jf. `command-center/.planning/PORTFOLIO-GSD-ORDER.md`):**
  1. **GSD 2 (`02-02`):** `mwai/v1` og `mwai-ui/v1` optræder igen i `/wp-json/` — bekræft og deaktivér `ai-engine` (rør aldrig `novamira`). Indsæt `SERPAPI_KEY` i Command Centers `.env`, så de 29 importerede søgeord i `p3.db` får første placeringsmåling, og gennemfør én verificeret prøveleverance (kladde) i *Indholdsmaskinen*.
  2. **GSD 3–4 (`03-01` / `04-01`):** Aflæs Googles præcise AdSense-afslagsgrund fra 17./27. december i Politikcenter/Websites, kontrollér Rank Math-sitemappet mod GSC for eventuelle omdirigerede URL'er, mål mobil Core Web Vitals, og genindsend først AdSense-vurdering når årsagen er lukket.
  3. **GSD 5 (`05-01`):** Gennemgå Prio 3-kladden fra 26/12 (kaffemaskine til bil og camping, 12V), genbrug eksisterende billeder (ingen betalte AI-billedkald) og kør Dag-90 evaluering.

