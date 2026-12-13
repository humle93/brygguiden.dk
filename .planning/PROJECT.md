# Brygguiden (`brygguiden.dk`)

## What This Is

**Brygguiden** (`https://brygguiden.dk`) er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme, bygget på WordPress hos Simply.com (GeneratePress child-tema) med et statisk spejl bygget af `tools/build_site.py` til GitHub Pages. Dette repository fungerer som plan-, dokumentations-, kladde-, design- og brostyringsrepo, mens den daglige drift og publicering styres via Command Center (`humle93/command-center`), Steamgears Autopilot og Novamira MCP — altid med menneskelig godkendelse før udgivelse.

## Core Value

Troværdige, faktatjekkede danske kaffeguides uden opdigtede tests eller priser, hvor alle indholdsændringer valideres maskinelt som kladder før nogen side må gå live.

## Business Context

- **Målgruppe:** Danske hjemmebryggere, der søger konkrete brygmetoder, købsguides og fejlfinding af kaffeudstyr.
- **Indtægtsmodel:** Hybridmodel med Google AdSense som bund på informationssider og affiliate-provision fra danske kaffebutikker (Partner-Ads / Adtraction via `/go/<navn>/`) på købsguides.
- **Succeskriterium (Dag 90):** Dokumenteret organisk indeksering, affiliate-klik/konverteringer og begrundet Go/No-Go-beslutning mod kill-switch-kriteriet i `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md` (hvis 20 købsguides og værktøjer giver 0 kr. i kommission trods indeksering og trafik, parkeres projektet).
- **Strateginoter:** Se `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md`, `docs/ROADMAP.md` og `docs/DEPLOY-PLAN.md`.

## Requirements

### Valideret

- ✓ Fundament etableret: domæne på `https://brygguiden.dk`, dansk sprog (`da-DK`), GeneratePress child-tema, sikkerheds-/SEO-plugins og fungerende `/sitemap_index.xml` samt `/robots.txt` (`docs/ROADMAP.md` Fase 0: 8/8).
- ✓ Dansk indhold og E-E-A-T-oprydning i kladder: konsekvent **Brygguiden**-brand, forfatternavn **Brygguiden Redaktionen**, ét datoformat (`Opdateret: ...`) og tillidssider (`Om Brygguiden`, `Sådan tester vi`, `Affiliate og reklame`, `Privatliv og cookies`, `Kontakt`) (`docs/ROADMAP.md` Fase 1: 6/6).
- ✓ Design & Core Web Vitals-klargøring: 0-CLS AdSense CSS med faste annoncehøjder (`assets/brygguiden-adsense.css`), lokalt system-font-stack, SVG-logo (`assets/brygguiden-logo.svg`) og genbrugelige blokke (`docs/ROADMAP.md` Fase 2: 5/5).
- ✓ Komplet kladde- og figurbase: 63 forbrugerkladder i `drafts/` (alle 63 bygges som statiske sider >= 800 ord med 0 stubbe i `drafts/UNPUBLISHED.md`, efter `02`–`04` blev udbygget og 9 interne driftsvejledninger blev flyttet til `docs/drift/`), 63 gyldige `FAQPage`-schemaer, 63 unikke SVG-figurer i `assets/img/` samt `1200x630` Open Graph `.webp`-generering (`tools/make_og_images.py`).
- ✓ Command Center seed-konfiguration og Brygguiden Bridge: projekt- og todo-seeds registreret (`deploy/projects.seed.json`, `deploy/todos.seed.json`), signeret MU-plugin (`wp-plugin/brygguiden-bridge/` v0.2.0) med 13 beståede unit tests i `tools/tests/test_bridge.py` (inkl. PHP CLI-testsele) samt 7 beståede kontroller i `tools/verify.py` (inkl. `php -l`).

- ✓ **BASE-01..04:** Fuld baseline verificeret i Fase 1 (2026-12-10): 63 byggede sider (829–1.125 ord i brødteksten), 0 stubbe, 63 gyldige `FAQPage`-schemaer, 63 SVG + 63 OG WebP, 0 aktive pladsholdere/brandregressioner og `HTTP/2 200` på `/`, `/sitemap_index.xml` og `/robots.txt`.

### Aktive

- [ ] **CMD-01..04:** Forbindelse fra Command Center via WordPress-applikationsadgangskode, import af de 29 søgeord med første måling, opsætning af *Indholdsmaskinen* (kun kladder) samt skift af W3TC objektcache til `file` og upload af de 60 SVG-figurer til WordPress (`tools/brygguiden_push.py` omskriver allerede stierne) (Fase 2).
- [ ] **COMP-01..03:** Verifikation af Google-certificeret TCF v2.2 samtykkebanner med tydelig »Afvis«, Site Kit / Search Console-indsendelse af `sitemap_index.xml`, publicering af de sidste 15 planlagte Autopilot-sider efter ejerens godkendelse og mobil CWV-måling (Fase 3).
- [ ] **MON-01..04:** Repo-paritet for `assets/ads.txt` udført 10/12 (`pub-3051998776166018`); afventer AdSense UI-status (`Fundet`/Godkendt), aktiv AdSense-kobling i Command Center, programgodkendelser hos Partner-Ads og Adtraction samt verificerede `/go/`-links med reklamemarkering (Fase 4).
- [ ] **GROW-01..03:** genbrug af eksisterende AI-illustrationer mærket »Illustration (AI)«, afklaring/leverance af interaktive værktøjer og Dag-90 Go/No-Go-evaluering baseret på GSC- og netværksdata (Fase 5).

### Uden for scope

- **Engelsk oversættelse af sitet** — Sitet er udelukkende dansk (`da-DK`); et engelsk site er et særskilt projekt med eget domæne.
- **Opdigtede produkttests eller eksakte dagspriser som facit** — Udstyrsguider er købsguides baseret på egenskaber og typiske prisintervaller.
- **Automatisk publicering uden menneskelig godkendelse** — Håndhæves i både `tools/brygguiden_push.py` (`DRAFT_STATUS = "draft"`) og `wp-plugin/brygguiden-bridge/` (`awaiting_approval`).
- **Direkte redigering af WordPress-kernen i dette repo** — Live-ændringer går gennem Command Center / MCP / Brygguiden Bridge.

## Kontekst

- **Repository-status (`docs/ROADMAP.md`):** 26/39 (67 %) markeret som færdige (`✓`), mens de øvrige 13 (`◐`) alle har færdigskrevne kladder eller interne driftsvejledninger i `drafts/` og `docs/drift/` (100 % dækning) og afventer ekstern login, godkendelse eller dato.
- **Live-tilstand målt 9. december 2026 (`docs/DEPLOY-PLAN.md`):** 65 kladder udrullet til WordPress 8. december via Novamira (før PR #9 udskilte 9 interne vejledninger til `docs/drift/`); 51 sider svarede `200` på `brygguiden.dk` ved målingen 9. december, mens 15 sider fortsat er planlagt i Autopilot og svarer `404`. Live `/ads.txt` svarer `200` med ejerens publisher-id, og `/om-kaffeguiden/` returnerer `HTTP/2 301` til `/om-brygguiden/`.
- **Grundtekster:** De første 14 grundtekster ligger i søsterrepoet `humle93/steamgears-site/docs/library/kaffeguiden-*` og redigeres dér for at undgå duplikering.

## Begrænsninger

- **Passiv indtægt:** Kun AdSense/displayannoncer og affiliate. Ingen WooCommerce, webshop, POD eller MWAPI. Tekstautomation må kun bruge OpenRouter `:free` / `openrouter/free`; stop ved manglende gratis kapacitet. Genbrug eksisterende billeder i Pinterest-recovery; ingen betalt billedgenerering.

- **Brand og sprog:** Brandnavnet er altid **Brygguiden** (aldrig *Kaffeguiden*); sprog er dansk med engelske tekniske termer (`AGENTS.md`).
- **Ingen live-mutation uden godkendelse:** Ingen skrivning eller publicering mod live WordPress fra dette GSD-onboarding/verifikationslag — kun read-only HTTP-kontroller.
- **Ingen secrets eller e-mails i git:** `WP_APP_PASSWORD`, `BRIDGE_SECRET` og eventuelle kontaktadresser må aldrig committes i `.planning/`-filer.
- **Verifikationsgate:** `python3 tools/verify.py` og `python3 tools/build_site.py --check` skal forblive grønne (herunder forbud mod håndskrevne fremskridtssætninger uden for `docs/ROADMAP.md`).

## Nøglebeslutninger

| Beslutning | Begrundelse | Resultat |
| --- | --- | --- |
| Konsekvent brand **Brygguiden** | Undgå navneforvirring i logo, menuer, SEO-titler og footer | ✓ Godkendt — gennemført i kladder og live 301 |
| Draft-first låst i kode (`brygguiden-bridge` v0.2.0 + `brygguiden_push.py`) | Forhindre utilsigtede live-ændringer og beskytte eksisterende sider | ✓ Godkendt — 13/13 tests og `verify.py` grøn |
| Én unik SVG-figur og OG WebP pr. forbrugerartikel via `make_figures.py` / `make_og_images.py` | Sikre visuel variation og rig SEO-metadata før AI-illustrationer | ✓ Godkendt — 63/63 SVG + 63 OG WebP verificeret |
| Interne driftsvejledninger udskilt til `docs/drift/` | Holde det offentlige site og WordPress-indhold rent for interne SOP'er | ✓ Godkendt — 9 filer i `docs/drift/`, 63 i `drafts/` |
| W3TC objektcache skiftes fra `redis` til `file` | Simply.com understøtter ikke Redis på nuværende plan (`docs/CACHING.md`) | — Afventer ejerens godkendelse |
| 90-dages kill-switch fastholdes | Stoppe eller dreje projektet ved 0 kr. kommission efter 90 dages trafik | — Afventer Dag-90 data |

---
*Last updated: 2026-12-10 efter initial doc-ingestion og GSD-onboarding*
