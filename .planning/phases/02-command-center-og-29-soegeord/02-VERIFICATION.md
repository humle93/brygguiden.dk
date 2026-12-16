---
phase: 02-command-center-og-29-soegeord
verified: 2026-12-16T18:11:52Z
status: human_needed
score: 4/8 must-haves verified (02-01 repo-pakke 4/4 bestået; 02-02 live-udrulning 0/4 afventer ejer)
covered_files:
  - .planning/phases/02-command-center-og-29-soegeord/02-01-PLAN.md
  - .planning/phases/02-command-center-og-29-soegeord/02-01-SUMMARY.md
  - .planning/phases/02-command-center-og-29-soegeord/02-02-PLAN.md
  - .planning/phases/02-command-center-og-29-soegeord/CONTEXT.md
  - deploy/keywords-29.json
  - docs/CACHING.md
  - tools/brygguiden_push.py
  - tools/cc_seed_export.py
  - tools/tests/test_cc_seed_export.py
covered_digest: "v4:sha256:ddc362b0d9ddb1428a4ebb6435b784f01ddfe817d1ac595b8c6f7bddd50dfc51"
behavior_unverified: 4
---

# Fase 2: Command Center App-Kode & 29 Søgeord — Verifikationsrapport

**Phase Goal:** Etablere verificeret WordPress-forbindelse fra Command Center via applikationsadgangskode, forberede og importere de 29 prioriterede søgeord med første måling, aktivere kladde-først-flowet *Indholdsmaskinen*, uploade de 63 SVG-figurer til WP uploads og skifte W3TC objektcache (`docs/ROADMAP.md` 3.3–3.5, `docs/CACHING.md`).
**Verified:** 2026-12-10T16:10:00Z
**Status:** human_needed

## Livekontrol 15. december 2026

- `CMD-01`: Den konfigurerede Brygguiden-forbindelse returnerede HTTP 401 fra WordPress. Der kræves en fungerende applikationsadgangskode.
- `CMD-02`: Delvis verificeret. Command Center `7.118.0` indeholder 21 af de 29 søgerækker efter import. De 7 eksisterende tracker-rækker blev bevaret. Fem planlagte mål giver 404, tre andre rækker afventer validering af søgefrasen. Ingen baseline blev målt. [Liveimport og afvigelser](../../../docs/ROADMAP.md#command-center--liveimport-15-december-2026).
- `CMD-03`: Ingen WordPress-kladdeleverance registreret for de eksisterende Command Center-kladder. Live-testen afventer fungerende WordPress-adgang.

## Goal Achievement

### Observable Truths

| # | Truth | Status | Evidence |
| --- | --- | --- | --- |
| 1 | `python3 -B tools/cc_seed_export.py --check` verificerer `deploy/keywords-29.json` med præcis 29 unikke danske søgeord mappet 1:1 til 29 byggede forbrugerslugger (inkl. de 3 interaktive værktøjer), 0 kannibalisering, 0 forbudte brandtokens og `publish_policy: "draft"` (`02-01`). | ✓ VERIFIED | Deterministisk repo-eksport og validator verificeret lokalt: `29/29` unikke søgeord på tværs af alle 5 klynger (`udstyr` 9, `brygmetoder` 6, `boenner` 5, `vand-og-vedligehold` 6, `interaktive-vaerktoejer` 3) passerer `--check` med exit 0. |
| 2 | `tools/tests/test_cc_seed_export.py` (7 unit tests) og hele `tools/verify.py` (7 kontroller inkl. `31/31` unit tests og `php -l`) samt `tools/brygguiden_push.py` kladde-lås (`DRAFT_STATUS = "draft"`) består uden fejl (`02-01`). | ✓ VERIFIED | `python3 tools/verify.py` returnerer `VERIFIKATION OK — 7 kontroller bestået` (`tests 31/31`, `push-script altid kladde`, `roadmap-beregning 26/39`, Check 7 grøn). |
| 3 | WordPress-applikationsadgangskode er oprettet af ejeren og forbundet i Command Center under *Moduler → Forbindelser* med grøn forbindelsestest (`02-02` / `CMD-01` / `ROADMAP` 3.3). | ⏳ HUMAN NEEDED | Kræver ejerens login i WordPress (`Brugere → Profil`) og Command Center; dokumenteret som Task 1 i `02-02-PLAN.md` og `docs/drift/wordpress-app-kode.html`. |
| 4 | De 63 forbrugerkladder (inkl. de 3 interaktive værktøjer) er synkroniseret som kladder til WordPress, alle 63 SVG-figurer ligger i `/wp-content/uploads/brygguiden/img/`, og W3TC `objectcache.engine` er skiftet fra `redis` til `file` (`02-02` / `CMD-04`). | ⏳ HUMAN NEEDED | Afventer ejerens WP-applikationsadgangskode og W3TC-godkendelse (`docs/CACHING.md`); dokumenteret som Task 2 i `02-02-PLAN.md`. |
| 5 | `deploy/keywords-29.json` er importeret i det kørende Command Center med første baseline-måling (`CMD-02` / `ROADMAP` 3.4), og *Indholdsmaskinen* har bestået én testkørsel med tvungen `draft`-status uden publicering (`CMD-03` / `ROADMAP` 3.5). | ⏳ HUMAN NEEDED | Afventer aktiv WP-forbindelse og kørende Command Center; dokumenteret som Task 3 i `02-02-PLAN.md`. |

**Score:** 2/2 automatiserbare repo-sandheder verificeret (`02-01`); 3 live/ejer-afhængige sandheder afventer menneskelig handling (`02-02`).

### Required Artifacts

| Artifact | Expected | Status | Details |
| --- | --- | --- | --- |
| `.planning/phases/02-command-center-og-29-soegeord/02-01-PLAN.md` | Repo-plan for 29-søgeordseksport | ✓ EXISTS + SUBSTANTIVE | Fuldført uden live-mutationer |
| `.planning/phases/02-command-center-og-29-soegeord/02-01-SUMMARY.md` | Måle- og testopsummering for `02-01` | ✓ EXISTS + SUBSTANTIVE | Dokumenterer alle 5 søgeordsklynger og unit tests |
| `.planning/phases/02-command-center-og-29-soegeord/02-02-PLAN.md` | Ejer-gated live-udrulningsplan (`autonomous: false`) | ✓ EXISTS + SUBSTANTIVE | Dækker WP app-kode, 63 kladder/SVG, W3TC `file`-cache, 29 søgeord og *Indholdsmaskinen* |
| `deploy/keywords-29.json` | Kanonisk 29-søgeordspakke med `publish_policy: "draft"` | ✓ EXISTS + SUBSTANTIVE | Valideret 1:1 mod byggede slugs i `tools/sitegen/pages.py` |
| `tools/cc_seed_export.py` | CLI-eksportør og kannibaliseringsvalidator | ✓ EXISTS + SUBSTANTIVE | Består `--check` og 7 unit tests i `tools/tests/test_cc_seed_export.py` |
| `tools/brygguiden_push.py` | Draft-only push-script med SVG-stiomskrivning | ✓ EXISTS + SUBSTANTIVE | Håndhæver `DRAFT_STATUS = "draft"` og `/wp-content/uploads/brygguiden/img/` |

**Artifacts:** 6/6 repo-artefakter verificeret

## Requirements Coverage

| Requirement | Status | Blocking Issue |
| --- | --- | --- |
| CMD-01: WordPress-applikationsadgangskode forbundet i Command Center (`3.3`) | ⏳ HUMAN NEEDED | Ejer skal oprette WP Application Password i `wp-admin` og forbinde i Command Center (`02-02` Task 1) |
| CMD-02: De 29 prioriterede søgeord i Command Center + første måling (`3.4`) | ◐ PARTIAL (`human_needed`) | Repo-pakke `deploy/keywords-29.json` er 100 % verificeret (`02-01`); live import og første måling i Command Center afventer (`02-02` Task 3) |
| CMD-03: *Indholdsmaskinen* opsat som kladde-først med testleverance (`3.5`) | ⏳ HUMAN NEEDED | Kræver aktiv WP-forbindelse i kørende Command Center (`02-02` Task 3) |
| CMD-04: W3TC `objectcache.engine = file` + upload af 63 SVG-figurer | ⏳ HUMAN NEEDED | Kræver ejerens godkendelse i *AI Activity* / WP app-kode (`02-02` Task 2) |

## Human Verification Required

1. **Opret WordPress Application Password og godkend W3TC `file`-cache (`02-02` Task 1):**
   - **Handling:** Opret applikationsadgangskoden `Command Center` under `wp-admin → Brugere → Profil`, indsæt den i Command Center → *Moduler → Forbindelser*, verificér grøn forbindelsestest, og godkend skift af W3TC `objectcache.engine` fra `redis` til `file`.
   - **Forventet bevis:** Grønt forbindelsesbadge i Command Center uden secrets i git.
2. **Kør live-synkronisering af 63 kladder, 63 SVG'er og W3TC `file`-cache (`02-02` Task 2):**
   - **Handling:** Lad agenten uploade `assets/img/*.svg` til `/wp-content/uploads/brygguiden/img/`, køre `tools/brygguiden_push.py --apply` (kladde-status) og skifte W3TC objektcache til `file`.
   - **Forventet bevis:** `HTTP/2 200` på `/wp-content/uploads/brygguiden/img/<slug>.svg`, alle 63 kladder ajourført i WordPress og `Object Caching > 0` uden nye `w3tc-redis-bypass-*`-filer.
3. **Importér `deploy/keywords-29.json` og test *Indholdsmaskinen* i Command Center (`02-02` Task 3):**
   - **Handling:** Importér `deploy/keywords-29.json`, gem første SERP-måling, og kør én test i *Indholdsmaskinen* med tvungen `draft`-politik.
   - **Forventet bevis:** 29 aktive søgeord med baseline-måling samt én ny kladde i WordPress uden auto-publicering, hvorefter `3.3`–`3.5` i `docs/ROADMAP.md` skiftes fra `◐` til `✓`.

## Gaps Summary

**Ingen kode- eller repo-mangler i Fase 2.** Hele repo-leverancen (`02-01`) er bygget og dækket af automatiske tests (`31/31` i `tools/verify.py`). Fasens resterende leverance (`02-02`) er udelukkende gated af ejerens WordPress-applikationsadgangskode, W3TC-godkendelse og kørende Command Center (`status: human_needed`).

---
*Verified: 2026-12-10T16:10:00Z*
*Verifier: Antigravity subagent*

## Genkontrol 16. december 2026

29/29 mål bestod lokalt. 63/63 SVG-filer svarede korrekt. W3TC viste 56/95 diskcache-træffere. WordPress viste 9 indlæg i kladde og 15 planlagte. Ingen masseændring af publicerede indlæg. Seneste dokumenterede CC-import var 21/29. Forbindelse, første måling, kladdeparitet og prøveleverance er stadig ikke verificeret.
