---
last_mapped_commit: e45dff9a40616bd3b5a9ce4e94d24870961edc3b
last_mapped_at: 2026-12-10
---
# Test- og Verifikationsmønstre

**Analysis Date:** 2026-12-10

## Test- og verifikationsværktøjer

**Test Runner:**
- Python `unittest` (indbygget i Python 3.12)
- Testmappe: `tools/tests/` (minimum `REQUIRED_TESTS = 13` håndhævet i `tools/verify.py`)
- Ingen eksterne Python test-frameworks; PHP-tests kører via `php` CLI-subproces mod WordPress-teststubbe.

**Verifikationskommandoer:**
```bash
python3 tools/verify.py                                 # Master-suite (7 kontroller, exit 0 = OK)
python3 tools/verify.py --json                          # Maskinlæsbart JSON-output
python3 tools/build_site.py --check                     # Byg site/ + tjek H1, links, JSON-LD, ordtal, OG WebP og figurer
python3 tools/brygguiden_faq_schema.py --check          # Validér FAQ-par og JSON-LD i alle 60 kladder
python3 tools/roadmap_status.py                         # Beregn og afstem docs/ROADMAP.md
python3 tools/brygguiden_push.py --report-only          # Rapportér ordtal og pladsholdere uden netværkskald
python3 -m unittest discover -s tools/tests -v          # Kør alle 13 bro-, blueprint- og build-check-tests
```

## Teststruktur i `tools/tests/`

**Placering og navngivning:**
- Tests ligger samlet under `tools/tests/` som `test_*.py`.
- Aktuel testfil: `tools/tests/test_bridge.py` med tre testklasser (13 tests i alt):
  1. `BridgeTest` (8 tests):
     - `test_signature_formel` — verificerer HMAC-SHA256-formel `hmac(secret, "<ts>\n<body>")` mod PHP-specifikationen.
     - `test_import_draft_giver_kladde` — bekræfter at `import_draft` giver `state == "draft_created"`.
     - `test_samme_job_koeres_kun_en_gang` — bekræfter idempotens (`replayed: True` ved gentaget `job_id` + identisk body).
     - `test_samme_job_med_andet_indhold_giver_konflikt` — bekræfter HTTP `409` (`bg_job_conflict`) ved genbrug af `job_id` med ændret payload.
     - `test_forkert_hemmelighed_afvises` — bekræfter HTTP `401` ved forkert `BRIDGE_SECRET`.
     - `test_publish_kraever_godkendelse` — bekræfter at `publish_job` uden gyldig `X-BG-Approval` giver `forbidden`, og med gyldig `approval_signature()` giver `published`.
     - `test_php_import_draft_stages_new_and_updated_draft_for_publish_job` — kører rigtig PHP (`BG_Actions::import_draft`, `BG_Store::get_pending`, `BG_Actions::publish_job`) mod WordPress-teststubbe.
     - `test_php_rest_rejects_invalid_x_bg_job_header` — verificerer i rigtig PHP (`BG_REST::handle_job`), at ugyldige `X-BG-Job`-headere afvises med `422 bg_bad_job_id`.
  2. `BlueprintTest` (3 tests):
     - `test_tomt_blueprint_stoppes` — verificerer at `bp.validate()` fanger pladsholdere og < 800 ord.
     - `test_udfyldt_blueprint_er_gyldigt` — verificerer at gyldig tekst >= 800 ord uden pladsholdere giver tom fejlliste.
     - `test_slug_udledes_af_danske_ord` — verificerer dansk translitterering (`kaffekværn` → `kaffekvaern`).
  3. `SitegenAndBuildCheckTest` (2 tests):
     - `test_word_count_ignores_script_tags` — bekræfter at JSON-LD/`<script>` ikke tælles med i brødtekstens ordtal.
     - `test_build_site_check_fails_on_unknown_internal_slug_links` — bekræfter at `build_site.check()` afviser ukendte `/slug/`- og forældede `/guides/.../`-links.

## Mocking-mønster

**Lokal WSGI HTTP-stub & PHP CLI testsele (`StubBridge` + `PHP_HARNESS` i `tools/tests/test_bridge.py`):**
- `StubBridge`: bruger `wsgiref.simple_server.make_server("127.0.0.1", 0, cls.stub)` i en daemon-tråd til ægte lokale HTTP-kald fra `BridgeClient` med signatur-, idempotens-, `409`- og godkendelsestjek.
- `run_php()`: kalder `php`-binæren direkte med in-memory stubbe (`$GLOBALS['wp_options']`, `$GLOBALS['wp_posts']`, `WP_REST_Request`, `WP_Error`) og loader `wp-plugin/brygguiden-bridge/brygguiden-bridge.php`.
- **Begrænsning:** PHP-enhedstests køres mod in-memory stubbe og ikke mod en live WordPress/MySQL-database (`wp_update_post`, `get_page_by_path`).

## Statisk site- og indholdskontrol

**`tools/verify.py` (7 obligatoriske gates):**
1. `tests (13/13)`: Kører `unittest discover -s tools/tests` med `PYTHONDONTWRITEBYTECODE=1`.
2. `python-kompilering (17 filer)`: `compile()` på samtlige `*.py`-filer uden at skrive `.pyc`.
3. `README-links (19)`: Kontrollerer at alle relative markdown-links i `README.md` peger på eksisterende filer.
4. `push-script (altid kladde)`: Kontrollerer at `tools/brygguiden_push.py` bevarer `DRAFT_STATUS = "draft"` og ikke indeholder `publish`.
5. `PHP-struktur (9)`: Kontrollerer `<?php`, `ABSPATH`-guard i `wp-plugin/`, balancerede `{}` / `()` samt `php -l` på alle 9 PHP-filer når `php` er installeret.
6. `roadmap-beregning`: Kører `roadmap_status.analyze()` og kræver 0 uoverensstemmelser mellem `✓`/`◐`/`☐` og overskrift/fasetabeller.
7. `ingen håndskrevne fremskridtstal`: Afviser uautoriserede fremskridtssætninger i andre `*.md`-filer end `docs/ROADMAP.md`.

**`tools/build_site.py --check`:**
- Bygger alle 60 sider over `MIN_WORDS = 800` fra `drafts/` og verificerer:
  - Alle stubbe under 800 ord står opført i `drafts/UNPUBLISHED.md` (0 stubbe aktuelt) og ingen forældede stubbe findes dér.
  - Præcis 1 `<h1>` pr. genereret HTML-side.
  - Ingen døde interne relative links (både i bygget og via `_check_raw_internal_links()` på kildekladderne).
  - Alle `<script type="application/ld+json">`-blokke (`FAQPage`, `Article`, `BreadcrumbList`) parses som gyldig JSON.
  - Ingen dublerede sidetitler, `alt`-tekster eller billedtekster.
  - Hver side har `<figure class="bg-figure">`, tilhørende SVG-fil i `site/assets/img/`, `fetchpriority="high"` samt per-side OG WebP (`site/assets/og/<slug>.webp`).
  - Alle 8 omdirigeringer i `REDIRECTS` (`/om-kaffeguiden/` m.fl.) er skrevet.
  - Alle krævede rodfiler (`index.html`, `404.html`, `sitemap.xml`, `robots.txt`, `ads.txt`, `assets/style.css`, `assets/figures.css`, `assets/brygguiden-og.webp`) findes, og `ads.txt` indeholder `pub-` (med advarsel ved placeholder).

## Live HTTP-verifikation (read-only)

- Brug `curl -sSI` mod `https://brygguiden.dk/`, `/sitemap_index.xml`, `/robots.txt`, `/ads.txt` og `/om-kaffeguiden/`.
- **Kendt miljøfakta:** Simply.coms WAF kan returnere `HTTP 454` til browser-User-Agents fra datacenter-IP'er, mens `curl` modtager standard `HTTP 200`/`301` (`docs/CACHING.md`).
- **Mutation-regel:** Live WordPress må aldrig ændres af testkørsler; brug altid `--report-only` eller standard tør kørsel.

---

*Testanalyse: 2026-12-10*
