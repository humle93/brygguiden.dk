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
| XML-sitemap med de nye sider | ✗ årsag fundet, se »Sitemap-diagnose« nedenfor |
| `ads.txt` | ✗ 404 — kræver AdSense publisher-id |
| 301 fra `/om-kaffeguiden/` til `/om-brygguiden/` | ✗ mangler — oprettes i Redirection (ingen evne tilgængelig) |
| Core Web Vitals | Ikke målt — delt PageSpeed-kvote opbrugt |

### Sitemap-diagnose 8. december 2026

**Symptom:** `post-sitemap.xml` indeholder 48 URL'er og `page-sitemap.xml` 7, selv om Rank Math selv opgør 54 indlæg + 20 sider = 74 publicerede. De 19 nye URL'er mangler, og `/espressomaskine/` viser `lastmod` 2026-11-20T09:33Z, selv om siden blev opdateret 2026-12-08T15:35Z.

**Hvad der er udelukket:**

- **Ikke side-cache.** `POST /post-sitemap.xml` og GET med cache-busting giver præcis samme 48 URL'er, og W3TC-footeren viser forespørgslens eget tidsstempel. XML'en bygges altså ved hver forespørgsel.
- **Ikke en fil eller option.** `wp-content/uploads/rank-math/` er tom (`cached_files()` = 0), der ligger ingen `*sitemap*`-filer i webroden eller i W3TC's side-cache, og `SELECT option_name … LIKE '%sitemap%'` giver kun `rank-math-options-sitemap`.
- **Ikke per-siden-metadata.** De nye sider har tom `rank_math_robots` og `rank_math_advanced_robots` — præcis som de sider der er med — og `exclude_posts` er tom.
- **Ikke `lastmod`-reglen.** `lastmod` følger `post_modified` (id 341 viser 02-12 14:09Z for en side ændret 02-12 15:09 lokal tid). At espressomaskine viser 20-11 09:33Z betyder derfor, at generatoren læser et ældre snapshot af indlægget, ikke at den bruger en anden dato.

**Hvad der blokerer rettelsen:** objektcachen er ude af drift. W3TC skriver `wp-content/cache/w3tc-redis-bypass-…` og en 318 KB `w3tc-redis-pending-…` (8. december), og footeren rapporterer »Object Caching 0/117 objects using Redis«. Siden 16:01 UTC svarer **hver** skrive-evne 500 — PHP, WP-CLI, cache-purge, selv en no-op option-gemning og en filskrivning — mens læse-evnerne virker. Novamira har 11 åbne godkendelser (`cutoff 8`, `online:false`), herunder en ældre forespørgsel fra 15:23 der netop vil skifte W3TC's objektcache væk fra Redis, fordi serveren »not answering«.

**Eneste ejerhandling:** åbn <https://brygguiden.dk/wp-admin/admin.php?page=novamira-ai-activity> og afgør de ventende forespørgsler — især den fra 15:23 om Redis-objektcachen. Når skrivning virker igen, tømmes Rank Maths sitemap-cache og sitemappen genopbygges, hvorefter resultatet verificeres fra den offentlige URL.

**Sitet er sundt imens:** forside, `/kaffe-i-fryseren/`, `/om-brygguiden/`, `/kontakt/` og `/espressomaskine/` svarer 200, og ingen sides titel, indhold, slug eller status er ændret.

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
