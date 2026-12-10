# Phase 2: Command Center og 29 søgeord - Context

**Gathered:** 2026-12-10
**Status:** Ready for execution (`02-01` færdig i repoet; `02-02` planlagt til live-udrulning efter ejerens WP-applikationsadgangskode)

<domain>
## Phase Boundary

Fase 2 forbereder og forbinder Brygguiden (`brygguiden.dk`) med Command Center omkring WordPress-applikationsadgangskode (`CMD-01`), de 29 prioriterede danske søgeord (`CMD-02`), kladde-først-flowet *Indholdsmaskinen* (`CMD-03`) samt upload af SVG-figurer og skift af W3TC objektcache (`CMD-04`).

Delplan `02-01` (fuldført i repoet) leverer den deterministiske repo-pakke uden live WordPress- eller Command Center-mutationer: en kanonisk, kannibaliseringskontrolleret 29-søgeordseksport (`deploy/keywords-29.json`) og CLI-/valideringsværktøjet (`tools/cc_seed_export.py`) med 7 unit tests (`tools/tests/test_cc_seed_export.py`). Delplan `02-02` (`autonomous: false`) dækker ejerens oprettelse af WordPress-applikationsadgangskode samt agentens efterfølgende live-udrulning af de 63 forbrugerkladder (`draft`-status), 63 SVG-figurer, 29 søgeord i Command Center, *Indholdsmaskinen*-kladdegaranti og skift af W3TC objektcache fra `redis` til `file`.

</domain>

<decisions>
## Implementation Decisions

### Kanonisk 29-søgeordsliste og 1:1 URL-mapping
- **D-01:** Samtlige 29 primære danske søgeord skal mappe 1:1 til 29 eksisterende, byggede forbrugerslugger fra `tools/sitegen/pages.py` (`load_pages()`), så ingen søgeord peger på døde URL'er, stubbe eller interne driftsguides (`docs/drift/`).
- **D-02:** Listen skal dække alle fem kaffefaglige søjler på `brygguiden.dk`: `udstyr` (9), `brygmetoder` (6), `boenner` (5), `vand-og-vedligehold` (6) og de tre nye interaktive værktøjer i `interaktive-vaerktoejer` (`udstyrs-finder`, `kaffe-beregner`, `kaffeabonnement-sammenligner`).

### Kannibaliserings- og brandværn
- **D-03:** Nul søgeordskannibalisering håndhæves både på normaliseret streng (`normalize_keyword()`) og dansk translittereret nøgle (`fold_keyword_key()`, hvor `æ/ø/å` foldes til `ae/oe/aa` og bindestreger/mellemrum sidestilles), samt på unikhed af `slug` og kanonisk `target_url` (`https://brygguiden.dk/<slug>/`).
- **D-04:** Tvungen `publish_policy: "draft"` skal gælde både på rodniveau og på hvert enkelt søgeord, så automatiske flows ikke kan aktivere auto-publicering.
- **D-05:** Alle felter skal være fri for forbudte brand- og forfattertokens (`FORBIDDEN_TOKENS` i `tools/cc_seed_export.py`). Volumen og sværhedsgrad angives som kvalitative intervaller (`lav`, `mellem`, `høj`) jf. `docs/drift/soegeord-i-command-center.html` — aldrig opdigtede eksakte tal eller priser.

### Deterministisk eksport og testbarhed
- **D-06:** `deploy/keywords-29.json` skrives deterministisk som UTF-8 JSON uden volatile tidsstempler, så `python3 -B tools/cc_seed_export.py --check` kan verificere fuld byte-paritet i CI og lokalt.
- **D-07:** `tools/cc_seed_export.py` sætter `sys.dont_write_bytecode = True` før import af `sitegen.pages`, og `tools/verify.py` opdateres med det nye totale antal unit tests (`REQUIRED_TESTS = 26`).

</decisions>

<specifics>
## Specific Ideas

- CLI-grænseflade: `--write` (skriver `deploy/keywords-29.json`) og `--check` (validerer format-paritet, eksakt antal `29`, 100 % byggede slugs, 0 dubletter/kannibalisering, 0 forbudte brandtokens og `publish_policy == "draft"`, exit `0` ved grøn og `1` ved fejl) samt valgfri `--file` til hermiske tests.
- Ærlighed i statusrapportering: `docs/ROADMAP.md` punkt `3.4` forbliver `◐` indtil de 29 søgeord faktisk er importeret i et kørende Command Center og den første måling foreligger.

</specifics>

<canonical_refs>
## Canonical References

### Roadmap & Driftsvejledninger
- `docs/ROADMAP.md` — Punkt 3.1–3.5 (Command Center) samt kontroloversigt
- `docs/drift/soegeord-i-command-center.html` — Regler for de 29 søgeord, 1:1 URL-ejerskab, intention og interval-volumen (`Lav`, `mellem`, `høj`)
- `docs/drift/indholdsmaskinen.html` — Draft-only garanti og stop-punkt mod kannibalisering
- `docs/drift/wordpress-app-kode.html` — Oprettelse af WP applikationsadgangskode (`CMD-01`)
- `docs/CACHING.md` — Beslutning om skift af W3TC `objectcache.engine` til `file` (`CMD-04`)

### Kodebase & Validering
- `tools/sitegen/pages.py` — Kilde til de 63 byggede sider (`load_pages()`, `SITE_URL`)
- `tools/verify.py` — Master-verifikation (7 kontroller, `REQUIRED_TESTS`, regel 7 mod håndskrevne fremskridtstal)
- `AGENTS.md` — Brand-, sprog-, kladde-først- og commit-regler

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets
- `tools/sitegen/pages.py`: `load_pages(verbose=False)` returnerer alle validerede `Page`-objekter (>= 800 ord, ekskl. `UNPUBLISHED.md` og `docs/drift/`).
- `tools/tests/test_interactive_tools.py`: Etablerer allerede testdækning for `udstyrs-finder`, `kaffe-beregner` og `kaffeabonnement-sammenligner`.

### Established Patterns
- Python CLI-værktøjer i `tools/` bruger `sys.dont_write_bytecode = True`, standardbiblioteket, `--check` read-only flag og `exit 0/1`.
- `tools/verify.py` kører `unittest discover -s tools/tests` med `PYTHONDONTWRITEBYTECODE=1` og håndhæver `REQUIRED_TESTS`.

### Integration Points
- `deploy/keywords-29.json` fungerer som statisk, versionsstyret seed-artefakt klar til import i Command Center (`CMD-02`), når Command Center og WordPress-forbindelsen er aktive.

</code_context>

<deferred>
## Deferred Ideas

- Live WordPress applikationsadgangskode under Command Center → Moduler → Forbindelser (`CMD-01`)
- Live import af `deploy/keywords-29.json` i kørende Command Center og første SERP-måling (`CMD-02`)
- Live testkørsel af *Indholdsmaskinen* i Command Center (`CMD-03`)
- Upload af de 63 SVG-figurer til `/wp-content/uploads/brygguiden/img/` og W3TC `objectcache.engine = file` efter ejerens godkendelse (`CMD-04`)

</deferred>

---

*Phase: 02-command-center-og-29-soegeord*
*Context gathered: 2026-12-10*
