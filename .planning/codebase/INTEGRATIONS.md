---
last_mapped_commit: e45dff9a40616bd3b5a9ce4e94d24870961edc3b
last_mapped_at: 2026-12-10
---
# Eksterne Integrationer

**Analysis Date:** 2026-12-10

## API'er og eksterne tjenester

**WordPress REST & Brygguiden Bridge:**
- **WordPress REST API (`/wp-json/wp/v2`)** — Anvendes af `tools/brygguiden_push.py` (opret/opdater alle 60 forbrugerkladder i `pages`/`posts` med `DRAFT_STATUS = "draft"`, stripper AdSense-pladsholdere, omskriver `/assets/img/` → `/wp-content/uploads/brygguiden/img/` og sender Rank Math-meta) samt `tools/brygguiden_fix.py` (brandoprydning).
  - Klient: Python `urllib.request` i `tools/brygguiden_push.py` og `tools/brygguiden_fix.py`.
  - Auth: HTTP Basic Auth med `WP_USER` og `WP_APP_PASSWORD` (tør kørsel er standard; skrivning kræver `--apply`).
- **Brygguiden Bridge (`/wp-json/brygguiden/v1`)** — Custom MU-plugin (`wp-plugin/brygguiden-bridge/`, v0.2.0) til sikker, idempotent eksekvering fra Command Center.
  - Klient: `tools/bridge_client.py` + `tools/job_runner.py`.
  - Endpoints: `POST /jobs`, `GET /jobs/<job_id>`, `GET /audit?limit=20`.
  - Allowlistede handlinger (`class-actions.php`): `check_permissions`, `install_dependencies` (`seo-by-rank-math`, `complianz-gdpr`, `google-site-kit`), `ensure_options`, `write_ads_txt`, `import_draft`, `publish_job`, `report`.

**Command Center (`humle93/command-center`) & Steamgears Autopilot:**
- **Command Center** (FastAPI + SQLite i `humle93/command-center`) — Styrer projektdefinition, opgavekø, søgeordssporing og indholdsplan for `brygguiden.dk`:
  - `command-center/deploy/projects.seed.json`: Domænet `brygguiden.dk` med `language: "da"`, `niche: "kaffe og bryggemetoder"`, `media_style` (lyse skandinaviske køkkenbilleder) og 7 seed-emner.
  - `command-center/deploy/todos.seed.json`: Seedede opgaver knyttet til `brygguiden.dk` (app-kode, affiliate-ansøgninger, reklamemarkering, OpenSEO/Google Trends DK).
  - `command-center/deploy/feed.seed.json`: 36 planlagte emner til `brygguiden.dk` med `keyword`, `kind`, `category`, `priority` og `title`, som fødes videre til Autopilot.
- **Steamgears Autopilot (`v7.115.1` i `humle93/steamgears-site/plugins/steamgears-autopilot/`)** — Kører på det levende WordPress-site; læser dansk site-profil via `SGAP_Site`, undgår dubletter mod eksisterende indlæg via `SGAP_Keywords::existing_post()`, kontrollerer SEO-meta (`set_seo_meta()`) og planlægger indlæg (15 planlagte kladder afventer publicering).
- **Novamira OAuth/MCP:** Bruges til kontrollerede live-ændringer på WordPress (bl.a. udrulningen 8. december 2026 af 65 kladder, `ads.txt` og Rank Math sitemap-cache-invalidering). Direkte PHP-skrivning uden for sandbox afvises (`403 php_sandbox_required`).

**SEO, Samtykke og Monetisering (planlagte/aktive integrationer):**
- **Rank Math SEO & Redirects** — Live XML-sitemap (`https://brygguiden.dk/sitemap_index.xml` med `post-sitemap.xml` og `page-sitemap.xml`), Rank Math 301-regler (regel id 16: `/om-kaffeguiden/` → `/om-brygguiden/`) samt MU-plugin-reserve (`wp-plugin/brygguiden-redirects.php` med 8 eksplicitte stier + `/guides/<slug>/`).
- **Google AdSense & `ads.txt`** — Live `https://brygguiden.dk/ads.txt` svarer HTTP 200 med ejerens publisher-id; `assets/ads.txt` i repoet er stadig skabelon. CSS-klasser (`.bg-ad-slot`, `ins.adsbygoogle`) er forberedt til AdSense.
- **Complianz / Google CMP (TCF v2.2)** — Cookie-samtykke på live-sitet; skift/verifikation til Google-certificeret TCF v2.2 med tydelig »Afvis« afventer verifikation.
- **Google Site Kit & Google Search Console** — Plugin installeret; fuld GSC-forbindelse og sitemap-indsendelse afventer ejer-login.
- **Danske Affiliate-netværk:** Partner-Ads og Adtraction (evt. Awin og Daisycon) via ThirstyAffiliates `/go/<navn>/` med `rel="sponsored nofollow"` (enkelte `/go/`-links observeret mod KitchenOne med Partner-Ads-parametre; fuld top-15-dækning og godkendelser afventer).
- **Social distribution (Pinterest):** Autopilot logger billedmangel på poster uden fremhævet billede (22–27 fejlede opslag observeret i december 2026), blokeret indtil AI-billednøgle opsættes.

## Datalagring og caching

**Kildefiler i git (`brygguiden.dk`):**
- Flade HTML-fragmenter i `drafts/` (60 forbrugerkladder) samt 9 interne driftsvejledninger i `docs/drift/`, JSON-kortlægning (`drafts/figures.json`), SVG-assets (`assets/img/`, 60 filer) og standard-OG WebP (`assets/brygguiden-og.webp`). Ingen database i dette repo.
- Grundtekster til de første 14 sider vedligeholdes i `humle93/steamgears-site/docs/library/kaffeguiden-*`.

**Live WordPress-database & Options:**
- MySQL/MariaDB hos Simply.com.
- Brygguiden Bridge gemmer jobhistorik og karantæne i `wp_options` med `autoload = 'no'`: `bg_bridge_jobs` (maks. 200), `bg_bridge_audit` (maks. 500) og `bg_bridge_pending_<md5(slug)>` (`wp-plugin/brygguiden-bridge/includes/class-store.php`, stager nu både nye, opdaterede og publicerede sider).

**Caching (`docs/CACHING.md`):**
- **Page cache:** W3 Total Cache `2.11.1` (`file_generic` / Disk: Enhanced, lifetime 3600 s). Genererer `_index_*.html` i `wp-content/cache/page_enhanced/brygguiden.dk/` (varm TTFB 0,42–0,61 s).
- **Object cache:** Konfigureret til `redis` mod `localhost:6379`, men bypasses på Simply.com (kræver Pro/Enterprise); W3TC fornyer `w3tc-redis-bypass-*` ved hver request. Planlagt ændring: skift `objectcache.engine` til `file` efter ejerens godkendelse.
- **Rank Math sitemap-cache:** Gemmes som transients (bl.a. via objektcache) og kræver `\RankMath\Sitemap\Cache::invalidate_storage()` + `wp_cache_flush()` + `w3tc_flush_all()` ved større sideudrulninger.

## Autentifikation og sikkerhed

**Brygguiden Bridge (`wp-plugin/brygguiden-bridge/includes/class-auth.php`):**
- To uafhængige lag:
  1. WordPress Application Password (Basic Auth) → bestemmer bruger og capabilities (`edit_posts`, `publish_posts`, `manage_options`, `install_plugins`).
  2. HMAC-SHA256-signatur → `X-BG-Timestamp` (maks. ±300 s skew), `X-BG-Job` (`[a-zA-Z0-9_-]{6,64}`), `X-BG-Signature` (`hmac_sha256(BRIDGE_SECRET, "<ts>\n<raw_body>")`).
  3. Separat godkendelsessignatur ved publicering → `X-BG-Approval` (`hmac_sha256(BRIDGE_SECRET, "approve:<job_id>:<content_hash>")`).
- `BRIDGE_SECRET` ligger i `wp-config.php`, aldrig i databasen eller i git.

**WAF / Netværksobservation:**
- Simply.com WAF returnerer `HTTP 454` til visse browser-User-Agents fra datacenter-IP'er, mens standard `curl`-User-Agent modtager `HTTP 200`/`301` (`docs/CACHING.md`, verificeret 2026-12-10).

## CI/CD og Hosting

- **Static Build & Deploy:** `.github/workflows/site.yml` bygger `site/` med `python3 tools/build_site.py --check` ved hvert push til `main` og deployer til `github-pages` environment.
- **Live Hosting:** Simply.com Apache + HTTP/2 for `https://brygguiden.dk`.

---

*Integrationsanalyse: 2026-12-10*
