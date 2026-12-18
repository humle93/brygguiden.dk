# AGENTS.md — Brygguiden.dk (Kaffeguiden) 100 % Færdiggørelsesplan for Codex CLI

**Opdateret:** 16. december 2026  
**Domæne & Brand:** `https://brygguiden.dk` (Brand: **Kaffeguiden** · Sprog: `da-DK`)  
**GitHub Repo:** `humle93/brygguiden.dk`  
**Kanonisk Google Drive-mappe:** `gd:website/01_brygguiden.dk/`  
**Hosting & CLI:** Simply.com (WordPress 7.2 / PHP 8.5) · Novamira CLI / WP-CLI · Command Center (`humle93/command-center`)

---

## 1. UFRAVIGELIGE REGLER (GUARDRAILS)

1. **100 % Passiv Indkomst:** Kun Affiliate (Partner-ads + Adtraction via `/go/<slug>/`, HTTP 307, `rel="sponsored noopener noreferrer"`, `target="_blank"`) + Google AdSense. **INGEN WooCommerce**, ingen webshop, ingen fysisk produktion.
2. **Ingen OpenRouter-routing i selve Codex CLI:** Codex CLI kører via din direkte profil-skifter (Gmail/Hotmail). Hvis WordPress- eller Command Center-scripts kalder en ekstern LLM, må de **kun** bruge OpenRouter `:free` — **ALDRIG MWAPI** (`ai-engine` / `[mwai_*]` skal være deaktiveret/renset).
3. **Forfatter- & Brugernavns-hygiejne:** Brug **ALDRIG** det gamle private brugernavn som forfatter, WP-bruger eller i HTML/JSON-LD. Brug altid **Kaffeguiden Redaktionen** offentligt og `cc_admin` / `cpaleadsis@gmail.com` teknisk.
4. **Slet aldrig historik:** Slet aldrig eksisterende filer, `.env` eller databaser. Arkivér altid tidligere konfigurationer med tidsstempel i `.archive_configs/`.
5. **Draft-First & Fredning af Novamira:** Alle nye artikler/posts oprettes eller opdateres med `post_status = draft` (kun de 3 juridiske sider og de interaktive beregnere må være `publish`). **Rør eller deaktivér ALDRIG `novamira`-pluginnet.**
6. **Redaktionel Ærlighed (Dansk Markedsføringslov):**
   - Kald altid kommercielle udstyrssider for **Købsguides** baseret på verificerbare specifikationer (aldrig opdigtede laboratorietests eller udokumenteret *"bedst i test"*).
   - Denne faste affiliate-oplysning skal stå synligt **over folden** på alle kommercielle sider og købsguides:
     > *"Siden indeholder affiliate-links. Køber du via dem, får vi en lille provision. Det koster ikke dig noget ekstra."*

---

## 2. TRIN-FOR-TRIN OPGAVEPLAN FOR CODEX (5 FASER TIL 100 % FÆRDIGT SITE)

### Fase 1: Read-Only Live & Repo Audit
- Tjek om `~/brygguiden.dk` (git repo), lokal WP-sti (`$WP_PATH`), `wp` (WP-CLI) eller `novamira` CLI er tilgængelig i miljøet.
- Kør live HTTP-tjek mod `https://brygguiden.dk/`, `/kontakt/`, `/kaffe-beregner/`, `/udstyrs-finder/`, `/kaffeabonnementer/`, `/llms.txt`, `/sitemap_index.xml` og `/.well-known/security.txt`.

### Fase 2: Teknisk Fundament, MU-Plugin & Permalinks
- Installér `cc-universal-100pct-finisher.php` i `wp-content/mu-plugins/` (sikkerhedsheaders, 301 væk fra gamle `/shop/`-stier, `/go/` `rel="sponsored"`, Zero-CLS `.bg-brew-box` & tabel-CSS).
- Deaktivér `woocommerce` og `ai-engine` hvis aktive (**rør ALDRIG `novamira`**).
- Skriv `llms.txt` til webroot (`/llms.txt`) og opret `/.well-known/security.txt` med `kontakt@brygguiden.dk`.
- Sikr permalink-struktur `/%postname%/` og at Rank Math XML-sitemap (`/sitemap_index.xml`) svarer `200 OK`.

### Fase 3: Synkronisering af de 18 `/go/` Pretty Links
- Kør `apply_partner_ids.py` hvis `PARTNERADS_ID` er sat i miljøet.
- Synkronisér alle 18 rækker fra `pretty_links_verified_01_brygguiden.csv` ind i Pretty Links-tabellen (`wp_prli_links`) med `redirect_type = 307`, `nofollow = 1`, `sponsored = 1`.
- Test mindst 3 `/go/`-slugs (`/go/timemore-c3/`, `/go/kaffevaegt-timer/`, `/go/elkedel-svanehals/`) med `curl -I` og verificér `HTTP 307`.

### Fase 4: Idempotent Import af Kladder & Micro-Tool (Uden Dubletter)
- Tjek eksisterende slugs i WordPress før import, så der ikke oprettes dubletter.
- Importér de manglende købsguides fra `01_brygguiden_launch_pack.zip` samt de 10 SEO/GEO/AEO artikler fra `01_brygguiden_10_seo_geo_aeo_drafts.xml` — **alle artikler SKAL stå som `draft`**.
- Sikr at `interactive_micro_tool_brygguiden.html` er indlejret på `/pour-over-ratio-beregner-modul/`, og at kladderne linker internt til `/kaffe-beregner/` og `/udstyrs-finder/`.

### Fase 5: Kvalitets- & Compliance-QA + Aflevering til Henning
1. **0 forekomster** af det gamle forbudte brugernavn, `AFFILIATE_URL_`, `[mwai_` eller *"bedst i test"*.
2. **100 % dækning** på Rank Math `title` (≤ 58 tegn), `description` (≤ 155 tegn), `.bg-brew-box` øverst, gyldig `FAQPage` JSON-LD og affiliate-oplysning over folden.
3. Flush cache og udskriv den korte **4-punkts Ejer-Tjekliste** til Henning (Partner-ads/Adtraction ID'er, GSC sitemap, gennemlæsning + klik **Publicér** med Hub nr. 1 først, samt planlægning af de 5 `@kaffeguiden.dk` SoMe-opslag).


## Codex: autonom live-køreplan (tilføjet 17/12/2026)

**Start med `docs/CODEX-KOEREPLAN.md` (kort, kørbar rækkefølge), og læs og følg `docs/CODEX-ROADMAP-LIVE.md`** (batches, live-kørselsmodel med snapshot/måling/rollback, publiceringsgate og hårde grænser). Baggrund og målinger: `docs/CODEX-ROADMAP-4-SITES.md`.

- Dette repo → site `brygguiden.dk` → Novamira-server `novamira_brygguiden` i `~/.codex/config.toml`. Brug KUN den; ingen krydssite-skrivning.
- Mål før/efter hver batch: `python3 tools/live_baseline.py brygguiden.dk --out docs/baselines/<batch>`, `python3 tools/quality_gate.py brygguiden.dk`, `node tools/consent_check.js brygguiden.dk /`.
- Rollback-filer i `docs/rollback/<batch>/`; checkpoints i `docs/CHECKPOINT.md`.
- Eksisterende regler i denne fil gælder fortsat og går forud ved konflikt.
