# Phase 5: AI-Illustrationer & Dag-90 Evaluering - Context

**Gathered:** 2026-12-10
**Status:** Ready for planning (afventer ejerens OpenAI-billednøgle + MWAPI-nøglefornyelse samt data fra Fase 3–4)

<domain>
## Phase Boundary

Fase 5 afslutter v1.0-milepælen for Brygguiden (`brygguiden.dk`) under `GROW-01`..`GROW-03` svarende til `docs/ROADMAP.md` 6.4–6.5 og Fase 2–3 i `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md`:
1. **`GROW-01` (6.4 + Pinterest-afvikling):** Ejeren indsætter en aktiv OpenAI-/billednøgle i *AI Engine → Settings* på `brygguiden.dk` og fornyer den afviste MWAPI-nøgle (`HTTP 401` målt 8/12 og 9/12). Herefter genererer og uploader agenten konsistente `16:9` WebP-artikelbilleder og udvalgte billeder efter `docs/drift/billedguide-ai.html`, tydeligt mærket »Illustration (AI)« (kun udgivet efter ejerens ja), og verificerer at Pinterest-køens 23 fejlede opslag (»needs a photo«) behandles uden fejl.
2. **`GROW-02` (Værktøjs-CRO & e-mail capture):** Efter live-udrulningen af de 3 interaktive værktøjer (`/udstyrs-finder/`, `/kaffe-beregner/`, `/kaffeabonnement-sammenligner/`) gennemføres eller scope-afklares simpel e-mail capture (med GDPR-samtykke) og udgående CTA-/CRO-forbedringer baseret på faktiske GSC- og klikdata.
3. **`GROW-03` (6.5 — Dag-90 Go/No-Go):** Indsamling af faktiske 90-dages nøgletal fra Google Search Console, GA4, Google AdSense og Partner-Ads/Adtraction (indekserede sider, placeringer 4–30 på mindst 10 søgeord, `/go/`-klik, konverteringsrate, kommission i kr. og AdSense RPM) og dokumenteret Go/No-Go-beslutning (inkl. originalplanens kill-switch eller begrundet forlængelse af måleperioden ved utilstrækkeligt datagrundlag).

</domain>

<decisions>
## Implementation Decisions

### Nøglefornyelse, `16:9` AI-illustrationer og tydelig mærkning (`GROW-01`)
- **D-01:** To målte nøgleblokeringer på `brygguiden.dk` skal løses af ejeren i `wp-admin` som første skridt (aldrig i git): (a) OpenAI-/billednøgle i *AI Engine → Settings* (målt manglende 2/12; MWAPI udstiller kun tekstmodeller), og (b) ny gyldig MWAPI-nøgle til erstatning for den nøgle, der svarede `HTTP 401` den 8/12 og 9/12.
- **D-02:** Alle AI-genererede artikelbilleder følger `docs/drift/billedguide-ai.html`: rolig nordisk redaktionel stil, `16:9`-format (`1200×675` WebP, lav filstørrelse til mobil LCP), faste `width`/`height`-attributter (0 CLS), beskrivende dansk `alt`-tekst, aldrig fotorealistiske forfalskninger af specifikke varemærkemaskiner som »egne testfotos«, og altid synlig billedtekst med mærkningen »Illustration (AI)«.
- **D-03:** Hver publiceret artikel tildeles et gyldigt `featured_media` (udvalgt billede), hvorefter Autopilot/Pinterest-køen verificeres: antagelsen om at de 23 fejlede Pinterest-opslag (»needs a photo«, opgjort 10/12) forsvinder når udvalgte billeder er sat, skal efterprøves og måles på `brygguiden.dk` — ikke antages på forhånd.

### Interaktive værktøjer, e-mail capture og GSC-drevet CRO (`GROW-02`)
- **D-04:** Når `/udstyrs-finder/`, `/kaffe-beregner/` og `/kaffeabonnement-sammenligner/` har samlet live trafik efter Fase 3, implementeres enten letvægts e-mail capture med udtrykkeligt dansk samtykke og henvisning til `/privatliv-og-cookies/` eller træffes en eksplicit, dokumenteret ejerbeslutning om scope-afgrænsning (`REQUIREMENTS.md` `GROW-02`).
- **D-05:** CRO på top-5 sider i GSC (Uge 9–10 i `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md`) udføres med dokumenteret før/efter-måling af udgående `/go/`-CTR og uden opdigtede priser, stjerner eller produkttests.

### Datadrevet Dag-90 Go/No-Go uden opdigtede tal (`GROW-03`)
- **D-06:** Dag-90 rapporten følger `docs/drift/dag-90-beslutning.html` og `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md` §4 (Uge 12): alle tal skal have eksakt måleperiode og primærkilde (GSC, Partner-Ads, Adtraction, AdSense/Command Center).
- **D-07:** Tre mulige udfald er tilladt: **Go / Skalér** (mindst 10 søgeord i pos. 4–30 samt dokumenterede `/go/`-klik og første indtægt/RPM), **No-Go / Parkér** (kill-switch: 20 købsguides + Udstyrs-finder er indekseret med trafik efter 90 dage, men giver 0 kr. i kommission), eller **Forlæng måleperioden** hvis live-aktiveringen af CMP/GSC/affiliate har kørt kortere end 90 dage. Et udokumenteret »Go« er forbudt.

</decisions>

<specifics>
## Specific Ideas

- **Samspil med eksisterende SVG-figurer:** Repoets 63 deterministiske SVG-diagrammer (`assets/img/<slug>.svg`) forbliver tekniske oversigtsfigurer i guiderne, mens de nye `16:9` »Illustration (AI)«-WebP'er tjener som redaktionelle artikelillustrationer og WordPress `featured_media` til sociale kort og Pinterest.
- **Pinterest-verifikation:** Kontrollér både eksisterende 23 fejlede kø-elementer og mindst ét nyt planlagt pin-opslag for destinations-URL, billede og status (Uge 7 i 90-dagesplanen: 20–30 pins).

</specifics>

<canonical_refs>
## Canonical References

### Roadmap, Blokeringer & 90-dagesplan
- `docs/ROADMAP.md` — Checklistelinjer `6.4` og `6.5`
- `.planning/ROADMAP.md` — Tabel over målte blokeringer (AI Engine billednøgle 2/12, 23 fejlede Pinterest-opslag 10/12, MWAPI HTTP 401 8–9/12)
- `docs/MANUELLE-HANDLINGER.md` — Ejerhandlinger og beviser for `6.4` og `6.5`
- `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md` — §1 (Kill-switch), Uge 7 (Pinterest), Uge 8 (e-mail capture), Uge 9–10 (GSC CRO) og Uge 12 (Dag-90 regnskab og Go/No-Go)

### Driftsvejledninger
- `docs/drift/billedguide-ai.html` — Stil-, format-, CLS- og mærkningsregler for »Illustration (AI)«
- `docs/drift/dag-90-beslutning.html` — Beslutningskriterier og datatjekliste for Dag 90

### Eksisterende Billed- og Testværktøjer
- `tools/make_og_images.py` — Eksisterende WebP-generering i repoet (`1200×630` OG-billeder)
- `drafts/figures.json` — Emne- og billedtekstmetadata for alle 63 forbrugersider
- `tools/verify.py` — Master-verifikation (inkl. Check 7 mod håndskrevne fremskridtstal)

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `drafts/figures.json` og `tools/sitegen/pages.py`: Giver den komplette liste over de 63 forbrugerslugger, titler og emnekategorier til batch-generering og alt-tekst/mærkningskontrol af `16:9` artikelbilleder.
- `assets/brygguiden-adsense.css`: Indeholder allerede `.bg-figure`-styling til billeder med `figcaption`, hvor »Illustration (AI)« vises konsistent.

### Established Patterns
- Enhver ny hjælpescript-fil i `tools/` skal sætte `sys.dont_write_bytecode = True` og bestå `tools/verify.py`.
- Ingen billeder eller kladdeændringer publiceres på `brygguiden.dk` uden ejerens udtrykkelige godkendelse.

### Integration Points
- WordPress `featured_media` på de publicerede indlæg føder både Open Graph/social deling og Steamgears Autopilot Pinterest-modulet (`needs a photo`-gaten).
- Command Center samler søgeordsplaceringer (fra Fase 2) og AdSense-sideindtægt (fra Fase 4) som input til Dag-90-opgørelsen.

</code_context>

<deferred>
## Deferred Ideas

- `SCALE-01` (næste bølge af 20 kommercielle artikler og direkte risteri-aftaler) og `SCALE-02` (automatiseret produktpris-/lagerfeed) afventer en positiv Dag-90 Go-beslutning (`REQUIREMENTS.md`).

</deferred>

---

*Phase: 05-ai-illustrationer-og-dag-90*
*Context gathered: 2026-12-10*
