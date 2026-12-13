# Krav: Brygguiden (`brygguiden.dk`)

**Defineret:** 2026-12-10
**Kerneværdi:** Troværdige, faktatjekkede danske kaffeguides uden opdigtede tests eller priser, hvor alle indholdsændringer valideres maskinelt som kladder før nogen side må gå live.

## v1 Krav

### Kladde-, Schema- og Live-HTTP-Baseline

- [x] **BASE-01**: Statisk site-byg (`python3 tools/build_site.py --check`) består uden fejl med alle 63 sider over 800 ord, 0 stubbe i `drafts/UNPUBLISHED.md`, gyldige relative links, 63 SVG-figurer, 63 OG WebP-billeder og 8 omdirigeringer.
- [x] **BASE-02**: Repoets verifikationssuite (`python3 tools/verify.py`, 7/7 inkl. `php -l`), bro-/byg-tests (31/31 i `tools/tests/`, målt 10/12) og FAQPage JSON-LD-kontrol (`python3 tools/brygguiden_faq_schema.py --check`, 63/63) passerer uden fejl.
- [x] **BASE-03**: Alle 63 forbrugerkladder i `drafts/` er skannet og fri for uafklarede `[[...]]`/`{{...}}`-pladsholdere, `Humle91`-forfatternavne og utilsigtede `Kaffeguiden`-brandregressioner (samt afstemt mod de 9 interne driftsvejledninger i `docs/drift/`).
- [x] **BASE-04**: Read-only HTTP-baseline (`curl -sSI`) mod `https://brygguiden.dk/`, `https://brygguiden.dk/sitemap_index.xml` og `https://brygguiden.dk/robots.txt` returnerer `HTTP/2 200` uden live-mutationer.

### Command Center & Søgeordsdrift

- [ ] **CMD-01**: WordPress-applikationsadgangskode er oprettet og forbundet i Command Center under Moduler → Forbindelser med bestået forbindelsestest (`docs/ROADMAP.md` 3.3).
- [ ] **CMD-02**: De 29 prioriterede søgeord er importeret i Command Center, knyttet til entydige mål-URL'er uden kannibalisering, og første måling er gemt (`docs/ROADMAP.md` 3.4).
- [ ] **CMD-03**: Flowet *Indholdsmaskinen* er opsat med tvungen kladde-først-spærring (ingen auto-publicering) og verificeret med mindst én kladdeleverance (`docs/ROADMAP.md` 3.5).
- [ ] **CMD-04**: W3TC objektcache er skiftet fra Redis-bypass til `file`-engine efter ejerens godkendelse (`docs/CACHING.md`), og de 63 SVG-figurer er uploadet til `/wp-content/uploads/brygguiden/img/` svarende til sti-omskrivningen i `tools/brygguiden_push.py`.

### Samtykke (CMP) & Search Console

- [ ] **COMP-01**: Google-certificeret samtykkebanner (CMP / TCF v2.2) er aktiveret med tydelig »Afvis«-funktion uden dobbeltbanner fra Complianz, verificeret i privat browser (`docs/ROADMAP.md` 4.2).
- [ ] **COMP-02**: Site Kit er forbundet, `brygguiden.dk` er bekræftet i Google Search Console, og `sitemap_index.xml` er indsendt med status »Lykkedes« (`docs/ROADMAP.md` 4.3).
- [ ] **COMP-03**: De 15 planlagte Autopilot-sider er publiceret efter ejerens godkendelse (samtlige forbrugerkladder live `200`), og mobil PageSpeed/Core Web Vitals er målt uden røde værdier (`docs/ROADMAP.md` 4.4).

### AdSense & Danske Affiliate-Netværk

- [ ] **MON-01**: Repoets `assets/ads.txt` er synkroniseret med det verificerede publisher-id fra live `https://brygguiden.dk/ads.txt` (`pub-3051998776166018` udført 10/12), og AdSense-godkendelsesstatus (`Fundet`/Godkendt) er bekræftet af ejeren (`docs/ROADMAP.md` 5.1).
- [ ] **MON-02**: AdSense er forbundet i Command Center under Sites & AdSense med aktiv status (`docs/ROADMAP.md` 5.2).
- [ ] **MON-03**: Konti hos Partner-Ads og Adtraction (evt. Awin/Daisycon) er oprettet med dokumenterede programgodkendelser til danske kaffeforhandlere (`docs/ROADMAP.md` 5.3, 5.4).
- [ ] **MON-04**: Godkendte affiliate-links er oprettet i ThirstyAffiliates som `/go/<navn>/` med `rel="sponsored nofollow"`, tydelig reklamemarkering øverst og verificeret kliksporing (`docs/ROADMAP.md` 5.5).

### AI-Illustrationer, Værktøjer & Dag-90 Evaluering

- [ ] **GROW-01**: Eksisterende artikelbilleder og pins er valideret, entydigt matchet til WordPress og Pinterest-køen, og efter ejerens godkendelse er fremhævede billeder med »Illustration (AI)« live-verificeret uden nye billedfejl. Ingen ny billedgenerering eller MWAPI (`docs/ROADMAP.md` 6.4).
- [ ] **GROW-02**: Status på interaktive værktøjer (`/udstyrs-finder/`, `/kaffe-beregner/`, abonnement-sammenligner) og e-mail capture fra `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md` er implementeret eller eksplicit scope-afklaret.
- [ ] **GROW-03**: GSC-baseret CRO-optimering og Dag-90 økonomi (klik, konverteringsrate, kommission, RPM) er opgjort med en begrundet Go/No-Go-beslutning (`docs/ROADMAP.md` 6.5).

## v2 Krav (Udskudt / Senere skalering)

- **SCALE-01**: Udvidelse med næste bølge af 20 kommercielle artikler og direkte risteri-aftaler efter positivt Dag-90 Go-resultat.
- **SCALE-02**: Automatiseret produktpris- og lageropdatering mod `products.json` og danske kaffebutikkers feeds.

## Uden for scope

| Emne | Begrundelse |
| --- | --- |
| Engelsk oversættelse af `brygguiden.dk` | Sitet er kun dansk (`da-DK`); et engelsk site kræver separat domæne |
| Opdigtede tests eller eksakte priser | Strider mod E-E-A-T og `docs/ROADMAP.md`; kun reelle observationer og intervaller |
| Auto-publicering uden menneskeligt ja | Håndhæves teknisk af draft-first i `brygguiden-bridge` og `brygguiden_push.py` |
| Secrets / applikationskoder i git | Håndteres udelukkende via miljøvariabler, `wp-config.php` og Command Center secret store |

## Sporbarhed (Traceability)

| Krav | Fase | Status |
| --- | --- | --- |
| BASE-01 | Phase 1 | Complete |
| BASE-02 | Phase 1 | Complete |
| BASE-03 | Phase 1 | Complete |
| BASE-04 | Phase 1 | Complete |
| CMD-01 | Phase 2 | Pending |
| CMD-02 | Phase 2 | Pending |
| CMD-03 | Phase 2 | Pending |
| CMD-04 | Phase 2 | Pending |
| COMP-01 | Phase 3 | Pending |
| COMP-02 | Phase 3 | Pending |
| COMP-03 | Phase 3 | Pending |
| MON-01 | Phase 4 | Pending |
| MON-02 | Phase 4 | Pending |
| MON-03 | Phase 4 | Pending |
| MON-04 | Phase 4 | Pending |
| GROW-01 | Phase 5 | Pending |
| GROW-02 | Phase 5 | Pending |
| GROW-03 | Phase 5 | Pending |

**Dækning:**
- v1-krav i alt: 18
- Kortlagt til faser: 18
- Ikke-kortlagte: 0 ✓

---
*Krav defineret: 2026-12-10*
*Sidst opdateret: 2026-12-10 efter doc-ingestion*
