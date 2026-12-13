# Phase 4: AdSense & Danske Affiliate-Netværk - Context

**Gathered:** 2026-12-10
**Status:** Ready for planning (`assets/ads.txt`-paritet udført i repoet; ejer-gates afventer)

<domain>
## Phase Boundary

Fase 4 omfatter indtægtsaktiveringen for Brygguiden (`brygguiden.dk`) under `MON-01`..`MON-04` svarende til `docs/ROADMAP.md` 5.1–5.5:
1. **`MON-01` (5.1):** `assets/ads.txt` i repoet matcher live `https://brygguiden.dk/ads.txt` med ejerens verificerede publisher-id (`pub-3051998776166018`), og AdSense-godkendelse / status `Fundet` bekræftes i Google AdSense.
2. **`MON-02` (5.2):** Google AdSense forbindes i Command Center under *Sites & AdSense* med aktiv rapportering pr. side og CLS-sikrede zoner (`assets/brygguiden-adsense.css`).
3. **`MON-03` (5.3, 5.4):** Konti oprettes hos danske og nordiske affiliate-netværk (Partner-Ads og Adtraction, evt. Awin/Daisycon), og der ansøges til relevante danske kaffebutikker.
4. **`MON-04` (5.5):** Godkendte affiliate-links lægges i ThirstyAffiliates som `/go/<navn>/` med `rel="sponsored nofollow"`, synlig reklamemarkering øverst på siden og verificerede testklik.

### Allerede udført i repoet (`2026-12-10`, read-only mod live)
- Read-only `curl -sS https://brygguiden.dk/ads.txt` bekræftede live-linjen `google.com, pub-3051998776166018, DIRECT, f08c47fec0942fa0`.
- `assets/ads.txt` blev synkroniseret til `google.com, pub-3051998776166018, DIRECT, f08c47fec0942fa0` uden pladsholdere.
- Regressionstests tilføjet i `tools/tests/test_ads_txt.py` (2 unit tests), `REQUIRED_TESTS = 31` i `tools/verify.py`, og `python3 -B tools/build_site.py --check` kører nu med `0 problem(er)` og nul `ads.txt`-advarsler.

### Udestående ejer-gates (ikke løst af repo-paritet alene)
- `docs/ROADMAP.md` punkt `5.1` forbliver ærligt `◐`, indtil ejeren bekræfter status `Fundet` / Godkendt i Google AdSense-dashboardet (og afhænger i praksis af CMP + Search Console i Fase 3).
- Alle live konti, programgodkendelser og `/go/`-redirects kræver ejerens login og godkendelse.

</domain>

<decisions>
## Implementation Decisions

### Repo-paritet og verifikation (`MON-01` del 1)
- **D-01:** `assets/ads.txt` skal altid stemme linje-for-linje med det verificerede live-svar fra `https://brygguiden.dk/ads.txt` (`google.com, pub-3051998776166018, DIRECT, f08c47fec0942fa0`) uden `XXXX`-, `TODO`- eller pladsholdermarkører.
- **D-02:** `tools/tests/test_ads_txt.py` kører automatisk via `tools/verify.py` (`unittest discover -s tools/tests`) med `sys.dont_write_bytecode = True`, så en genindført pladsholder øjeblikkeligt stopper CI og statisk byg.
- **D-03:** Ærlig roadmap-føring: repo-paritet på `assets/ads.txt` rydder `ads.txt`-blokeringen i `.planning/ROADMAP.md`, men lader `docs/ROADMAP.md` `5.1` stå som `◐`, indtil Google AdSense-brugerfladen viser `Fundet` og godkendt site.

### Annoncezoner, netværk og dansk markedsføringslov (`MON-02`..`MON-04`)
- **D-04:** Annoncezoner følger `assets/brygguiden-adsense.css` med faste minimumshøjder (top 120 px, in-article 310 px, bund 320 px) og placeres aldrig over det korte svar, inde i tabeller, i FAQ-blokke eller på tillidssider (`/om-brygguiden/`, `/kontakt/`, `/privatliv-og-cookies/`, `/affiliate-og-reklame/`, `/saadan-tester-vi/`).
- **D-05:** Affiliate-links går udelukkende via `/go/<navn>/` i ThirstyAffiliates med `rel="sponsored nofollow"` og tydelig reklamemarkering øverst før første link jf. `drafts/nye-sider/affiliate-og-reklame.html`.
- **D-06:** Ingen opdigtede produkttests, eksakte dagspriser eller forventede kommissionstal — kun dokumenterede egenskaber og typiske intervaller (`AGENTS.md`).

</decisions>

<specifics>
## Specific Ideas

- **Live-verifikation før AdSense-aktivering:** Bekræft i Google AdSense → *Sites* at `ads.txt`-status viser `Fundet`, og kontrollér i privat browser at TCF v2.2 CMP fra Fase 3 har fungerende »Afvis«-valg før annoncezoner aktiveres.
- **Trinvis affiliate-udrulning:** Start med Partner-Ads og Adtraction (de danske/nordiske kaffebutikker nævnt i `docs/drift/partner-ads-og-affiliate.html` og `docs/drift/affiliate-netvaerk.html`), opret top-15 `/go/<navn>/`-links i ThirstyAffiliates, og dokumentér mindst ét testklik i netværksrapporten.

</specifics>

<canonical_refs>
## Canonical References

### Roadmap & Manuelle handlinger
- `docs/ROADMAP.md` — Checklistelinjer `5.1`–`5.5`
- `docs/DEPLOY-PLAN.md` — Trin 5 (Ansøg om AdSense & Affiliate) og kontrolstatus
- `docs/MANUELLE-HANDLINGER.md` — Ejerhandlinger og beviser for `5.1`–`5.5`
- `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md` — Uge 1 og Fase 1-gate for affiliate-tracking og AdSense-afhængigheder

### Driftsvejledninger & Forbrugerside
- `drafts/nye-sider/affiliate-og-reklame.html` — Offentlig side om reklamemarkering og annoncepolitik
- `docs/drift/adsense-forbindelse.html` — Opsætning af AdSense i Command Center og annoncezoner (`5.2`)
- `docs/drift/partner-ads-og-affiliate.html` — Partner-Ads konto og programansøgninger (`5.3`)
- `docs/drift/affiliate-netvaerk.html` — Adtraction / Awin / Daisycon valg og linkstruktur (`5.4`)

### Kode & Validering
- `assets/ads.txt` — Publisher-erklæring til roden (synkroniseret til `pub-3051998776166018`)
- `assets/brygguiden-adsense.css` — CLS-sikrede annoncezoner
- `tools/build_site.py` — Kopierer `assets/ads.txt` til `site/ads.txt` og advarer ved placeholder
- `tools/tests/test_ads_txt.py` — Regressionstests for `assets/ads.txt`
- `tools/verify.py` — Master-verifikation (inkl. `REQUIRED_TESTS = 31` og Check 7)
- `wp-plugin/brygguiden-bridge/includes/class-actions.php` — `write_ads_txt`-validering mod Google-format

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `assets/ads.txt`: Indeholder den verificerede linje `google.com, pub-3051998776166018, DIRECT, f08c47fec0942fa0`.
- `tools/build_site.py`: Validerer automatisk at `site/ads.txt` indeholder en `pub-`-linje og ikke længere har `pub-XXXXXXXXXXXXXXXX`.
- `wp-plugin/brygguiden-bridge/includes/class-actions.php`: Har allerede `write_ads_txt` med streng formatkontrol (`google.com, pub-…, DIRECT, f08c47fec0942fa0`) til brug ved evt. fremtidige bridge-kald.

### Established Patterns
- Alle Python-værktøjer og tests køres med `sys.dont_write_bytecode = True` / `-B` / `PYTHONDONTWRITEBYTECODE=1`, så `__pycache__` aldrig lander i arbejdstræet.
- Ingen live WordPress-ændringer eller nye konti oprettes af agenter uden udtrykkelig ejerhandling og godkendelse.

### Integration Points
- Command Center → *Sites & AdSense* henter sideindtægt pr. URL, når ejeren forbinder AdSense (`MON-02`).
- ThirstyAffiliates på WordPress håndterer `/go/<navn>/`-viderestillinger (`MON-04`), så kaffebutik og netværk kan udskiftes centralt uden at ændre kladderne.

</code_context>

<deferred>
## Deferred Ideas

- Direkte risteri-aftaler og automatiseret prissynkronisering i `products.json` (`SCALE-01`, `SCALE-02` i `.planning/REQUIREMENTS.md` — udskudt til efter positiv Dag-90 Go-beslutning).

</deferred>

---

*Phase: 04-adsense-og-danske-affiliate-netvaerk*
*Context gathered: 2026-12-10*
