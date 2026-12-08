# Deployplan — brygguiden.dk (AdSense & Monetisering)

**Opdateret:** 8. december 2026 · **Roadmap:** [`ROADMAP.md`](ROADMAP.md)

Sitet har 37 guides i sitemap og tillidssiderne live (hentet 1. december 2026). Denne plan dækker de sidste trin for at få **brygguiden.dk** godkendt i Google AdSense og klar til affiliate. Alt nedenfor ligger i repoet. Udrulningen blev gennemført 8. december 2026 efter ejerens godkendelse (se trin 3); indtil da var intet ændret på det levende site herfra (regel 3 i [`AGENTS.md`](../AGENTS.md)).

## Leveret i repoet

| Artefakt | Fil | Punkt |
| --- | --- | --- |
| Child-tema-snippet: forfatter, én dato, Kontakt-link, brand i copyright | [`assets/brygguiden-child-functions.php`](../assets/brygguiden-child-functions.php) | 1.4, 1.5, 1.6 |
| REST-script til brandfix | [`tools/brygguiden_fix.py`](../tools/brygguiden_fix.py) | 1.5 |
| Udrulning af kladder (tør kørsel som standard) | [`tools/brygguiden_push.py`](../tools/brygguiden_push.py) | 4.1, 6.2, 6.3 |
| FAQPage-schema-generator | [`tools/brygguiden_faq_schema.py`](../tools/brygguiden_faq_schema.py) | 4.1, 6.2, 6.3 |
| Kladdeindeks: fil → punkt → slug | [`drafts/INDEX.md`](../drafts/INDEX.md) | 4.1, 6.2, 6.3 |
| 18 genudskrivninger (802–873 ord) | [`drafts/genudskrivning/`](../drafts/genudskrivning/) | 4.1 |
| 11 nye sider (804–871 ord) | [`drafts/nye-sider/`](../drafts/nye-sider/) | 6.2, 6.3 |
| 21 nye guides, batch 2 (803–1.086 ord) | [`drafts/nye-sider/`](../drafts/nye-sider/) | 6.6 |
| 7 tillids- og struktursider (816–872 ord) | [`drafts/nye-sider/`](../drafts/nye-sider/) | 1.3–1.6, 2.5, 4.2, 4.4, 5.1, 5.5, 6.4 |
| 8 opsætningssider (804–845 ord) | [`drafts/nye-sider/`](../drafts/nye-sider/) | 3.3–3.5, 4.3, 5.2–5.4, 6.5 |
| AdSense-CSS, logo, ads.txt | [`assets/`](../assets/) | 2.3, 2.4, 5.1 |

## Trin

### 1. Tillid, brand og E-E-A-T (30 min) — først

Indsæt `assets/brygguiden-child-functions.php` i child-temaets `functions.php` (eller Code Snippets → *Kør overalt*). Det giver forfatter **Brygguiden Redaktionen** plus forfatterboks (1.6), én datolinje (1.6), **Kontakt** som femte tillidslink (1.4) og `© Brygguiden` i copyright (1.5).

Kør derefter brandfix-scriptet:

```bash
python3 tools/brygguiden_fix.py          # tør kørsel
```

Skrivning kræver brugernavn og applikationsadgangskode i miljøet (Brugere → Profil); scriptet læser dem kun derfra. Kør samme kommando med `--apply`.

Tør kørsel 30/11: 4 forekomster i 3 sider — `/om-kaffeguiden/` (uddrag), `/saadan-tester-vi/` (indhold), `/affiliate/` (indhold + uddrag). Footeren rettes af snippet'et.

Erstat til sidst `/kontakt/`-sidens indhold med [`drafts/nye-sider/kontakt.html`](../drafts/nye-sider/kontakt.html).

**Kontrol:** footeren har `href="https://brygguiden.dk/kontakt/"` og `© Brygguiden`; en guide viser redaktionsnavnet og kun én dato; `grep -c Kaffeguiden` på forsiden giver `0`.

### 2. Design & CLS-sikring (20 min)

Indsæt `assets/brygguiden-adsense.css` (ingen eksterne kald), og sæt `assets/brygguiden-logo.svg` som logo. CSS'en bruger et system-font-stack; vil du have egen skrift, læg `woff2` i `/fonts/` med `@font-face`.

**Kontrol:** PageSpeed mobil på forside og `/kaffekvaern/` er grøn; annoncezoner har fast `min-height` (top 120 px, in-article 310 px, bund 320 px).

### 3. Udrul kladderne (30–60 min)

Alle 65 kladder i repoet er **802–1.086 ord**.

**Udrullet 8. december 2026** gennem Novamira-forbindelsen (OAuth med `full_access`) i stedet for en applikationsadgangskode: 19 manglende sider blev oprettet som kladde og derefter publiceret på ejerens godkendelse, og tre publicerede sider under 800 ord blev opdateret med repoets tekst. Alle 65 kladder findes nu i WordPress; 50 er offentlige, 15 er planlagt af Autopilot.

Den automatiske vej nedenfor kan stadig bruges, når `WP_USER` og `WP_APP_PASSWORD` findes i miljøet — først FAQ-schema-værktøjet, så push-scriptet:

```bash
python3 tools/brygguiden_faq_schema.py            # indsætter/opdaterer FAQPage-JSON-LD
python3 tools/brygguiden_push.py                  # tør kørsel: viser mål og ordtal
python3 tools/brygguiden_push.py --apply          # skriver til WordPress
```

De 18 genudskrivninger opdaterer de **eksisterende** sider in-place på deres nuværende slug (se [`drafts/INDEX.md`](../drafts/INDEX.md)); de 47 nye sider (11 fra batch 1, 21 fra batch 2, 7 tillids- og struktursider og 8 opsætningssider) oprettes som **kladde**, så intet udgives uden ejerens ja.

Opsætningssiderne er: `wordpress-app-kode` 845, `soegeord-i-command-center` 804, `indholdsmaskinen` 804, `site-kit-og-search-console` 828, `adsense-forbindelse` 827, `partner-ads-og-affiliate` 815, `affiliate-netvaerk` 819, `dag-90-beslutning` 832. De beskriver opsætningen trinvist, men udfører den ikke — selve handlingen kræver ejerens konto og adgang.

### 4. CMP, Search Console & Command Center (30 min)

Verificér TCF v2.2-banner med tydelig »Afvis«; bekræft domænet i Search Console via Site Kit og indsend `sitemap_index.xml`; opret app-kode »Command Center«, forbind sitet og indlæs de 29 søgeord. Trinvise sider: [`privatliv-og-cookies`](../drafts/nye-sider/privatliv-og-cookies.html), [`site-kit-og-search-console`](../drafts/nye-sider/site-kit-og-search-console.html), [`wordpress-app-kode`](../drafts/nye-sider/wordpress-app-kode.html).

**Kontrol:** ingen indekseringsfejl, og forbindelsestesten er grøn.

### 5. Ansøg om AdSense & Affiliate (løbende, ejerens konti)

Indsend sitet til AdSense og læg [`assets/ads.txt`](../assets/ads.txt) i roden med det rigtige publisher-id; ansøg via Partner-Ads og Adtraction; opret godkendte links som `/go/<navn>/` med `rel="sponsored nofollow"`. Trinvis: [`affiliate-og-reklame`](../drafts/nye-sider/affiliate-og-reklame.html), [`partner-ads-og-affiliate`](../drafts/nye-sider/partner-ads-og-affiliate.html), [`affiliate-netvaerk`](../drafts/nye-sider/affiliate-netvaerk.html), [`adsense-forbindelse`](../drafts/nye-sider/adsense-forbindelse.html).

## Kontrolstatus 8. december 2026

| Kontrol | Resultat |
| --- | --- |
| Kladder i repoet | ✓ 65 (18 genudskrivninger, 47 nye sider) |
| Kladder under 800 ord | ✓ ingen (mindste: 802) |
| FAQPage-schema i kladder | ✓ 65 af 65 inline og gyldig JSON |
| Kladder udrullet til WordPress | ✓ 65 af 65 (50 publiceret, 15 planlagt) |
| Offentlige kladder kontrolleret over HTTP | ✓ 50 af 50 svarer 200 med 800+ ord, FAQPage og kladdens indhold |
| Publicerede sider under 800 ord | ✓ rettet: espressomaskine 667→826, kontakt 573→826, saadan-tester-vi 384→817 |
| `[[…]]`/`{{…}}`-pladsholdere i live-indhold | ✓ ingen |
| Gammelt brandnavn i synlig tekst | ✓ 0 forekomster (kun child-temaets mappenavn og gamle URL'er) |
| Kontakt-link i footer | ✓ findes |
| Nye siders robots-meta | ✓ `index, follow` + korrekt canonical |
| Illustrationer på alle sider | ✓ 19 SVG-figurer i `assets/img/`, alle 66 sider får en figur med dansk alt-tekst |
| XML-sitemap i repoet | ✓ `site/sitemap.xml` med alle 66 sider plus forside, `lastmod` 2026-12-08 |
| XML-sitemap på WordPress | ✗ afventer godkendelse af cachekaldet — se »Sitemap-diagnose« nedenfor |
| `ads.txt` | ✓ bygges med til `site/ads.txt`; kun publisher-id mangler (se nedenfor) |
| 301 fra `/om-kaffeguiden/` | ✓ i repoet (omdirigeringsside + `wp-plugin/brygguiden-redirects.php`); live 301 afventer mu-plugin |
| Core Web Vitals | Ikke målt — delt PageSpeed-kvote opbrugt |

### Sitemap-diagnose 8. december 2026

**Symptom:** `post-sitemap.xml` indeholder 48 URL'er og `page-sitemap.xml` 7, selv om Rank Math selv opgør 54 indlæg + 20 sider = 74 publicerede. De 19 nye URL'er mangler, og `/espressomaskine/` viser `lastmod` 2026-11-20T09:33Z, selv om siden blev opdateret 2026-12-08T15:35Z.

**Udelukket med bevis:**

- **Ikke side-cache.** `POST /post-sitemap.xml` og GET med cache-busting giver præcis samme 48 URL'er, og W3TC-footeren viser forespørgslens eget tidsstempel.
- **Ikke en fil.** `wp-content/uploads/rank-math/` er tom, der ligger ingen `*sitemap*`-filer i webroden eller i W3TC's side-cache, og databasen har ingen sitemap-tabeller (`SHOW TABLES LIKE '%sitemap%'` er tom).
- **Ikke en option.** `SELECT option_name … LIKE '%sitemap%'` giver kun `rank-math-options-sitemap`; `get_option('rank_math_sitemap_cache')` er `false`.
- **Ikke per-siden-metadata.** Nye sider har tom `rank_math_robots` og `rank_math_advanced_robots` som de sider der er med, og `exclude_posts` er tom; indlæg og sider er slået til i sitemap-indstillingerne.
- **Ikke `lastmod`-reglen.** `lastmod` følger `post_modified_gmt` (id 341 viser 02-12 14:09Z; id 226's `post_modified_gmt` er 08-12 15:35:57Z, men XML'en viser 20-11 09:33Z). Generatoren læser altså et ældre snapshot end databasen.
- **Ikke Redis-fejlen længere.** Objektcachen svarer korrekt ved roundtrip, efter ejeren ryddede Novamira-køen.

**Tilbage:** fordi objektcachen er slået til, gemmer WordPress transients i Redis og ikke i `wp_options` — så Rank Maths egen sitemap-cache er usynlig i databasen og er den eneste tilbageværende kilde til det gamle snapshot.

**Rettelsen:** ét PHP-kald der kalder `\RankMath\Sitemap\Cache::invalidate_storage()`, sletter `_transient_*sitemap*`/`*rank_math*`, flusher objektcachen og W3TC, og derefter genopfriskes sitemappen. Kaldet ligger klar i Novamira-køen som `ee3470ac155f25816626be0e615fe6b5` og afventer **ejerens godkendelse** på <https://brygguiden.dk/wp-admin/admin.php?page=novamira-ai-activity&request=ee3470ac155f25816626be0e615fe6b5>; bagefter verificeres de 19 URL'er og `lastmod` fra den offentlige URL.

**Sitet er sundt imens:** forside, `/kaffe-i-fryseren/`, `/om-brygguiden/`, `/kontakt/` og `/espressomaskine/` svarer 200, og ingen sides titel, indhold, slug eller status er ændret.

## Illustrationer, sitemap, ads.txt og 301 (8. december 2026)

**Illustrationer.** Alle sider får en figur øverst: 19 SVG-emner ligger i `assets/img/`
(likestregs-illustrationer i sidens farver, 0,6–1,0 KB hver), og `drafts/figures.json`
kobler hver slug til det emne, der passer til artiklen. `tools/sitegen/figures.py` har
dansk alt-tekst og billedtekst pr. emne, og `tools/build_site.py` indsætter
`<figure class="bg-figure">` med `loading="lazy"` og kopierer filerne med i `site/`.
Bygget fejler, hvis en side mangler figur, hvis alt-teksten mangler, eller hvis
figurfilen ikke blev kopieret.

**Sitemap.** Repoets sitemap genereres af `tools/sitegen/render.py` og indeholder
forsiden plus alle 66 sider med `lastmod` 2026-12-08. WordPress-sitemappen er stadig
den gamle snapshottede udgave; se »Sitemap-diagnose« ovenfor.

**ads.txt.** `assets/ads.txt` kopieres uændret til `site/ads.txt` ved hvert byg.
Filen er korrekt sat op på nær én værdi: erstat `pub-XXXXXXXXXXXXXXXX` med
publisher-id'et fra Google AdSense (Konto → Kontooplysninger). Det er den eneste
ændring, der mangler, og linjen skal se sådan ud:

```
google.com, pub-<dit-id>, DIRECT, f08c47fec0942fa0
```

**301 fra `/om-kaffeguiden/`.** Det statiske site kan ikke udstede en rigtig 301, så
`render.py` skriver en omdirigeringsside på `/om-kaffeguiden/` med `noindex` og
`meta refresh` til `/om-brygguiden/`, og `build_site.py` kontrollerer, at den peger
rigtigt. Den ægte 301 hører til på WordPress: `wp-plugin/brygguiden-redirects.php`
er klar som mu-plugin og sender `/om-kaffeguiden/` videre med `wp_safe_redirect( …, 301 )`.
Installationen kræver skriveadgang til `wp-content/mu-plugins/`, som går gennem
Novamira-godkendelsen.

## Rollback

| Hvis | Gør |
| --- | --- |
| CSS bryder layoutet | Fjern CSS'en, ryd cache |
| Snippet giver fatal error | Kommentér blokken ud via Simplys filhåndtering |
| Brandfix ramte forkert | Gendan revisionen i WordPress |
| En udrullet side er forkert | Sæt den tilbage til kladde eller gendan revisionen |
| Plugin vælter sitet | Deaktivér eller omdøb plugin-mappen |

## 02-12-2026
- Autopilot post 294 "opbevaring-af-kaffeboenner" (was scheduled for 12-12-2026) is back in draft at the owner's request. It duplicates the published post 342 "kaffeboenner-opbevaring". 16 scheduled Autopilot posts remain.
