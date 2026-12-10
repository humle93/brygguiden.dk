# Phase 3: CMP/TCF v2.2 & Search Console - Context

**Gathered:** 2026-12-10
**Status:** Ready for planning (afhænger af Fase 2 live-udrulning og ejerens Google-/WP-godkendelse)

<domain>
## Phase Boundary

Fase 3 klargør Brygguiden (`brygguiden.dk`) juridisk, indekseringsmæssigt og teknisk til AdSense- og affiliate-aktivering under `COMP-01`..`COMP-03` svarende til `docs/ROADMAP.md` 4.2–4.4 samt live-udrulning af de tre interaktive værktøjer fra `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md`:
1. **`COMP-01` (4.2):** Aktivering og kontrol af Google-certificeret samtykkebanner (CMP / IAB TCF v2.2) med tydelig »Afvis«-knap på første lag og deaktivering af Complianz' eget banner, så besøgende aldrig møder dobbeltbanner.
2. **`COMP-02` (4.3):** Forbindelse af Site Kit by Google og Google Search Console, ejerskabsbekræftelse for `brygguiden.dk` og indsendelse af `https://brygguiden.dk/sitemap_index.xml` med status »Lykkedes«.
3. **`COMP-03` (4.4 + interaktive værktøjer):** Ejer-godkendt publicering og live-verifikation af de 15 planlagte Autopilot-artikler (op fra 51 `HTTP 200`-sider målt 9. december) samt de 3 repo-byggede interaktive værktøjer (`/udstyrs-finder/`, `/kaffe-beregner/`, `/kaffeabonnement-sammenligner/` inkl. `.bg-tool`-CSS i child-temaet), kontrol for nul pladsholdere og måling af mobil PageSpeed / Core Web Vitals uden røde værdier.

</domain>

<decisions>
## Implementation Decisions

### Samtykkebanner uden dobbeltbanner (`COMP-01`)
- **D-01:** Kun ét samtykkebanner må vises for EU-/danske besøgende: når Googles europæiske TCF v2.2-samtykkemeddelelse aktiveres via Google AdSense → *Privatliv og meddelelser*, skal Complianz' frontend-banner slås fra (mens `/privatliv-og-cookies/` bevares som opdateret oplysningsside).
- **D-02:** »Afvis« (eller tilsvarende afvisning på første skærm uden skjulte mørke mønstre) skal verificeres i et friskt privat browservindue og blokere indlæsning af personaliserede annoncer og ikke-nødvendig sporing.

### Kanonisk sitemap og Search Console (`COMP-02`)
- **D-03:** Kun `https://brygguiden.dk/sitemap_index.xml` fra Rank Math indsendes i Google Search Console. Efter at W3TC objektcache er skiftet til `file` i Fase 2 (`02-02`), skal sitemap-cache tømmes efter ny publicering, så `post-sitemap.xml` og `page-sitemap.xml` afspejler alle offentlige URL'er med opdateret `lastmod`.

### Ejer-godkendt publicering, interaktive værktøjer og mobil CWV (`COMP-03`)
- **D-04:** Ingen af de 15 planlagte Autopilot-indlæg eller de 3 interaktive værktøjer (`/udstyrs-finder/`, `/kaffe-beregner/`, `/kaffeabonnement-sammenligner/`) må sættes til `publish` uden ejerens udtrykkelige godkendelse (`AGENTS.md` regel 3 og `docs/ROADMAP.md` regel 4).
- **D-05:** Før de 3 interaktive værktøjer publiceres på WordPress, skal den opdaterede `assets/brygguiden-adsense.css` (som indeholder både CLS-sikrede annoncehøjder og `.bg-tool`-stylingen) være synkroniseret til child-temaet, og værktøjerne skal bestå live funktionstest på både mobil (375 px) og desktop (input, beregning/filtrering, nul konsolfejl og tilgængelige labels).
- **D-06:** Mobil Core Web Vitals (LCP <= 2,5 s, CLS < 0,10, INP <= 200 ms) måles på repræsentative sider: forsiden `/`, en lang købsguide (`/kaffekvaern-til-filterkaffe/`), en af de nyudgivne guider og et interaktivt værktøj (`/kaffe-beregner/`).

</decisions>

<specifics>
## Specific Ideas

- **De 15 planlagte Autopilot-slugs der skal verificeres `HTTP 200` efter publicering:** `americano-vs-filterkaffe`, `arabica-vs-robusta`, `cupping-derhjemme`, `dansk-kaffekultur`, `espresso-forhold-og-dosis`, `kaffegrums-i-haven`, `kaffens-vej-fra-boenne-til-kop`, `koffeinfri-kaffe`, `pre-infusion-og-blooming`, `ristretto-espresso-lungo`, `single-origin-vs-blend`, `smagshjulet-for-kaffe`, `supermarkedskaffe-vs-friskristet`, `tamping-og-distribution`, `vasket-vs-naturlig-kaffe`.
- **WAF-hensyn ved HTTP-kontrol:** Simply.coms WAF svarer `HTTP 454` på visse browser-UA'er fra datacenter-IP'er (`docs/CACHING.md`); automatiserede `curl`-tjek mod live-URL'er køres med standard `curl` UA og cache-busting hvor relevant.

</specifics>

<canonical_refs>
## Canonical References

### Roadmap & Driftsvejledninger
- `docs/ROADMAP.md` — Checklistelinjer `4.2`–`4.4`
- `docs/DEPLOY-PLAN.md` — Trin 2 (Design & CLS), Trin 3 (15 planlagte sider + 3 værktøjer), Trin 4 (CMP & Search Console) og Sitemap-fejlfinding
- `docs/MANUELLE-HANDLINGER.md` — Ejerhandlinger og beviser for `4.2` og `4.3`
- `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md` — §1.2 og Uge 1, 2 og 5 (CMP, GSC og live-krav for de 3 interaktive værktøjer)
- `docs/drift/site-kit-og-search-console.html` — Trinvis opsætning af Site Kit, GSC og `sitemap_index.xml`

### Forbrugerkladder, CSS & Validering
- `drafts/nye-sider/privatliv-og-cookies.html` — Offentlig privatlivs- og cookieside
- `drafts/nye-sider/udstyrs-finder.html` — Interaktiv Udstyrs-finder
- `drafts/nye-sider/kaffe-beregner.html` — Interaktiv Kaffe-økonomiberegner
- `drafts/nye-sider/kaffeabonnement-sammenligner.html` — Interaktiv Kaffeabonnement-sammenligner
- `assets/brygguiden-adsense.css` — CLS-sikrede annoncezoner + `.bg-tool`-komponentstyling
- `tools/tests/test_interactive_tools.py` — Eksisterende HTML/tilgængeligheds- og Node JS-adfærdstests for værktøjerne
- `tools/verify.py` — Master-verifikation (7 kontroller, inkl. Check 7)

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `assets/brygguiden-adsense.css`: Indeholder både `.bg-ad-*` minimumshøjder (`120 px` / `310 px` / `320 px` mod CLS) og fuld `.bg-tool`-styling til de 3 interaktive værktøjer.
- `tools/tests/test_interactive_tools.py`: Verificerer allerede offline at alle 3 værktøjer har korrekte formularfelter, ARIA/label-koblinger, FAQ-schema og fejlfri JavaScript-beregning under Node.js.

### Established Patterns
- Rank Math sitemap-invalidering efter ny publicering kræver tømning af Rank Math sitemap-storage samt `wp_cache_flush()` og `w3tc_flush_all()` (`docs/DEPLOY-PLAN.md`).
- Alle repo-tjek køres med `python3 -B` / `PYTHONDONTWRITEBYTECODE=1`.

### Integration Points
- Fase 3 er en direkte forudsætning for Fase 4 (`04-01-PLAN.md`): Google AdSense og affiliate-ansøgninger forudsætter aktivt TCF v2.2 CMP, fuldt indekserbart sitemap i Search Console og live, fejlfri forbrugersider.

</code_context>

<deferred>
## Deferred Ideas

- E-mail capture på de interaktive værktøjer (Uge 8 i `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md` — håndteres/scope-afklares i Fase 5 under `GROW-02`).
- AdSense annoncezone-aktivering og Partner-Ads/Adtraction `/go/`-links (håndteres i Fase 4 `04-01-PLAN.md`).

</deferred>

---

*Phase: 03-cmp-tcf-og-search-console*
*Context gathered: 2026-12-10*
