# Deployplan — brygguiden.dk (AdSense & Monetisering)

**Opdateret:** 30. november 2026 · **Roadmap:** [`ROADMAP.md`](ROADMAP.md)

Sitet har 32 indekserbare sider og de fleste tillidssider live. Denne plan dækker de sidste trin for at få **brygguiden.dk** godkendt i Google AdSense og klar til affiliate. Alle artefakter ligger i repoet og er klar til udrulning; intet er ændret på det levende site herfra (regel 3 i [`AGENTS.md`](../AGENTS.md)).

## Leveret i repoet

| Artefakt | Fil | Punkt |
| --- | --- | --- |
| Child-tema-snippet: forfatter, én dato, Kontakt-link i footer, brand i copyright | [`assets/brygguiden-child-functions.php`](../assets/brygguiden-child-functions.php) | 1.4, 1.5, 1.6 |
| REST-script til brandfix (tør kørsel som standard) | [`tools/brygguiden_fix.py`](../tools/brygguiden_fix.py) | 1.5 |
| Kontakt-sidens indhold og feltværdier | [`sider/kontakt.md`](sider/kontakt.md) | 1.4 |
| AdSense-CSS med faste annoncehøjder (0 CLS) | [`assets/brygguiden-adsense.css`](../assets/brygguiden-adsense.css) | 2.3, 2.4 |
| Logo (SVG) | [`assets/brygguiden-logo.svg`](../assets/brygguiden-logo.svg) | 2.4 |
| 8 genbrugelige blokke | [`drafts/reusable-blocks.html`](../drafts/reusable-blocks.html) | 2.5 |
| ads.txt-skabelon | [`assets/ads.txt`](../assets/ads.txt) | 5.1 |

## Adgang

| Vej | Status |
| --- | --- |
| ChatGPT med Novamira-connectoren | Virker (primær MCP-vej) |
| claude.ai-connector `brygguiden.dk/wp-json/mcp/novamira-oauth` | Klar til opsætning |
| Command Center via WordPress REST | Mangler app-kode |
| `tools/brygguiden_fix.py` | Kan læse; skrivning kræver app-kode |

## Trin

### 1. Tillid, brand og E-E-A-T (30 min) — først

Indsæt `assets/brygguiden-child-functions.php` i child-temaets `functions.php` (eller Code Snippets → *Kør overalt*). Det giver forfatter **Brygguiden Redaktionen** plus forfatterboks (1.6), én datolinje (1.6), **Kontakt** som femte tillidslink i footeren (1.4) og `© Brygguiden` i copyright (1.5).

Kør derefter brandfix-scriptet:

```bash
python3 tools/brygguiden_fix.py          # tør kørsel
```

Skrivning kræver to miljøvariabler: brugernavn og applikationsadgangskode fra Brugere → Profil. Scriptet læser dem kun fra miljøet; intet hemmeligt ligger i repoet. Kør derefter samme kommando med `--apply`.

Tør kørsel 30/11: 4 forekomster i 3 sider — `/om-kaffeguiden/` (uddrag), `/saadan-tester-vi/` (indhold), `/affiliate/` (indhold + uddrag). Footeren rettes af snippet'et, ikke af scriptet.

Erstat til sidst `/kontakt/`-sidens indhold med [`sider/kontakt.md`](sider/kontakt.md) (97 → ca. 480 ord), sæt forfatter til *Brygguiden Redaktionen*, luk kommentarer.

**Kontrol:** footeren har `href="https://brygguiden.dk/kontakt/"` og `© Brygguiden`; en guide viser redaktionsnavnet og kun én dato; `grep -c Kaffeguiden` på forsiden giver `0`.

### 2. Design & CLS-sikring (20 min)

Indsæt `assets/brygguiden-adsense.css` (ingen eksterne kald), og sæt `assets/brygguiden-logo.svg` som logo. CSS'en bruger et system-font-stack; vil du have egen skrift, læg `woff2` i `/fonts/` med `@font-face` — ikke Google Fonts.

**Kontrol:** PageSpeed mobil på forside og `/kaffekvaern/` er grøn; annoncezoner har fast `min-height` (top 120 px, in-article 310 px, bund 320 px).

### 3. Udbyg de korteste guides (1–2 timer)

18 af 32 sider er under 500 ord. Løft de korteste til **800–1.200 ord** med forholdstabel, fejlfindings-tabel, FAQ og 3–5 interne links. Korteste pr. 30/11: `kaffekvaern-til-filterkaffe` 331 · `kaffeabonnement` 346 · `rens-kaffekvaern` 372 · `manuel-eller-fuldautomatisk-espressomaskine` 380 · `espressokvaern` 391 · `aeropress` 392 · `mokkakande` 413 · `stempelkande` 415. Grundteksterne bor i [`steamgears-site/docs/library`](https://github.com/humle93/steamgears-site/tree/main/docs/library) (`kaffeguiden-artikel-*`), jf. regel 2.

**Kontrol:** hovedguides over 800 ord uden pladsholdere.

### 4. CMP, Search Console & Command Center (30 min)

Verificér TCF v2.2-banner med tydelig »Afvis«; bekræft domænet i Search Console via Site Kit og indsend `sitemap_index.xml`; opret app-kode »Command Center«, forbind sitet under *Moduler → Forbindelser* og indlæs de 29 søgeord.

**Kontrol:** ingen indekseringsfejl, og forbindelsestesten er grøn.

### 5. Ansøg om AdSense & Affiliate (løbende)

Indsend sitet til AdSense og læg [`assets/ads.txt`](../assets/ads.txt) i roden med det rigtige publisher-id; ansøg via Partner-Ads og Adtraction; opret godkendte links som `/go/<navn>/` med `rel="sponsored nofollow"` og Reklamelink-mærkning.

## Kontrolstatus 30. november 2026

| Kontrol | Resultat |
| --- | --- |
| 32 sider hentet fra sitemap | ✓ |
| `[[…]]`/`{{…}}`-pladsholdere | ✓ ingen |
| Tomme `href="#"` | ✓ ingen |
| AdSense client-id i udgivet indhold | ✓ ingen |
| Gammelt brandnavn i brødtekst | ✗ 3 sider |
| Gammelt brandnavn i footer | ✗ alle sider |
| Kontakt-link i footer | ✗ mangler |
| Core Web Vitals | Ikke målt — delt PageSpeed-kvote opbrugt |

## Rollback

| Hvis | Gør |
| --- | --- |
| CSS bryder layoutet | Fjern CSS'en, ryd cache |
| Snippet giver fatal error | Kommentér blokken ud via Simplys filhåndtering |
| Brandfix ramte forkert | Gendan revisionen i WordPress |
| Plugin vælter sitet | Deaktivér eller omdøb plugin-mappen |
