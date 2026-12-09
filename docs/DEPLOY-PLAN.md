# Deployplan — brygguiden.dk (AdSense & Monetisering)

**Opdateret:** 9. december 2026 · **Roadmap:** [`ROADMAP.md`](ROADMAP.md)

Sitet har 74 offentlige URL'er i WordPress-sitemappen: 54 indlæg og 20 sider (målt 9. december 2026). Repoet har 66 sider og 3 dokumenterede stubbe, som bevidst ikke publiceres. Denne plan dækker de sidste trin for at få **brygguiden.dk** godkendt i Google AdSense og klar til affiliate. Alt nedenfor ligger i repoet. Udrulningen blev gennemført 8. december 2026 efter ejerens godkendelse (se trin 3); indtil da var intet ændret på det levende site herfra (regel 3 i [`AGENTS.md`](../AGENTS.md)).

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
| 69 figurer, én pr. artikel + generatorer | [`assets/img/`](../assets/img/), [`tools/make_figures.py`](../tools/make_figures.py), [`tools/add_figures.py`](../tools/add_figures.py) | 2.3, 6.1 |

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

Repoet har 69 kladder: 66 sider på **907–1.311 ord** (målt af bygget) og 3 stubbe på 279–510 ord, som bevidst ikke publiceres (se [`drafts/UNPUBLISHED.md`](../drafts/UNPUBLISHED.md)).

**Udrullet 8. december 2026** gennem Novamira-forbindelsen (OAuth med `full_access`) i stedet for en applikationsadgangskode: 19 manglende sider blev oprettet som kladde og derefter publiceret på ejerens godkendelse, og tre publicerede sider under 800 ord blev opdateret med repoets tekst. 65 kladder blev lagt i WordPress. Målt 9. december 2026 svarer 51 af de 66 sider 200; de sidste 15 er planlagt af Autopilot og svarer 404.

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

Indsend sitet til AdSense; det levende site har allerede publisher-id'et i roden, og repoets [`assets/ads.txt`](../assets/ads.txt) er rettet til samme id. Ansøg via Partner-Ads og Adtraction; opret godkendte links som `/go/<navn>/` med `rel="sponsored nofollow"`. Trinvis: [`affiliate-og-reklame`](../drafts/nye-sider/affiliate-og-reklame.html), [`partner-ads-og-affiliate`](../drafts/nye-sider/partner-ads-og-affiliate.html), [`affiliate-netvaerk`](../drafts/nye-sider/affiliate-netvaerk.html), [`adsense-forbindelse`](../drafts/nye-sider/adsense-forbindelse.html).

## Kontrolstatus (opdateret 9. december 2026)

| Kontrol | Resultat |
| --- | --- |
| Kladder i repoet | ✓ 69 (18 genudskrivninger, 47 nye sider, 1 fra 01-serien, 3 dokumenterede stubbe) |
| Kladder under 800 ord | ✓ 3, alle dokumenteret i [`drafts/UNPUBLISHED.md`](../drafts/UNPUBLISHED.md) (279–510 ord); de 66 sider er 907–1.311 ord |
| FAQPage-schema i kladder | ✓ 69 af 69 inline og gyldig JSON |
| Kladder lagt i WordPress | ✓ 65 (8. december 2026) |
| Sider der svarer 200 på brygguiden.dk | ✓ 51 af 66 (9. december 2026); 15 er planlagt af Autopilot og svarer 404 |
| Offentlige kladder kontrolleret over HTTP | ✓ 51 af 51 svarer 200 med 800+ ord, FAQPage og kladdens indhold |
| Statisk byg og verifikation | ✓ 66 sider, 0 problemer; `verify.py` 7 af 7 kontroller |
| Publicerede sider under 800 ord | ✓ rettet: espressomaskine 667→826, kontakt 573→826, saadan-tester-vi 384→817 |
| `[[…]]`/`{{…}}`-pladsholdere i live-indhold | ✓ ingen |
| Gammelt brandnavn i synlig tekst | ✓ 0 forekomster (kun child-temaets mappenavn og gamle URL'er) |
| Kontakt-link i footer | ✓ findes |
| Nye siders robots-meta | ✓ `index, follow` + korrekt canonical |
| Illustrationer på alle sider | ✓ 69 figurer (`assets/img/<slug>.svg`, én pr. artikel), markup i alle 69 kladder, alle 66 sider har præcis én figur med dansk alt-tekst |
| XML-sitemap i repoet | ✓ `site/sitemap.xml` med alle 66 sider plus forside, `lastmod` 2026-12-08 |
| XML-sitemap på WordPress | ✓ rettet 8/12: 54 indlæg + 20 sider = 74 URL'er, alle offentlige med, `lastmod` 2026-12-08 |
| `ads.txt` | ✓ live 9/12: svarer 200 med ejerens publisher-id; repoets `assets/ads.txt` er rettet til samme id |
| 301 fra `/om-kaffeguiden/` | ✓ live: `HTTP/2 301` → `https://brygguiden.dk/om-brygguiden/`, verificeret med curl |
| Core Web Vitals | Ikke målt — delt PageSpeed-kvote opbrugt |

### Målt status 9. december 2026

- **Repo:** 69 kladder — 66 sider og 3 dokumenterede stubbe. Alle 69 har FAQPage-schema og præcis én figur.
- **Statisk byg:** `python3 tools/build_site.py --check` skriver 66 sider og melder 0 problemer. `python3 tools/verify.py` består 7 af 7 kontroller.
- **Live på brygguiden.dk:** 51 af de 66 sider svarer 200. 15 svarer 404, fordi Autopilot stadig har dem planlagt: `americano-vs-filterkaffe`, `arabica-vs-robusta`, `cupping-derhjemme`, `dansk-kaffekultur`, `espresso-forhold-og-dosis`, `kaffegrums-i-haven`, `kaffens-vej-fra-boenne-til-kop`, `koffeinfri-kaffe`, `pre-infusion-og-blooming`, `ristretto-espresso-lungo`, `single-origin-vs-blend`, `smagshjulet-for-kaffe`, `supermarkedskaffe-vs-friskristet`, `tamping-og-distribution`, `vasket-vs-naturlig-kaffe`.
- **Canonical:** de 15 sider peger på deres egen brygguiden.dk-URL, som endnu ikke findes. Fejlen forsvinder, når siderne publiceres i WordPress; det kræver ejerens godkendelse.
- **Stubbe:** `kaffens-formaling` (510 ord), `hvorfor-smager-kaffe-sur-eller-bitter` (302) og `afkalkning-af-kaffemaskine` (279) svarer 404 både på brygguiden.dk og på GitHub Pages. De står i [`drafts/UNPUBLISHED.md`](../drafts/UNPUBLISHED.md), og bygget stopper, hvis en kladde under 800 ord ikke er dokumenteret der.
- **`ads.txt`:** det levende site og repoets `assets/ads.txt` har begge ejerens publisher-id (rettet 9. december 2026).
- **301:** `/om-kaffeguiden/` svarer `301` til `/om-brygguiden/` (verificeret med curl 9. december 2026).

### Sitemap: årsag og rettelse (8. december 2026)

**Årsag.** Rank Math gemmer den færdige sitemap-XML som transients. Med objektcache
slået til ligger de i Redis og ikke i `wp_options` — derfor var de usynlige i alle
databaseopslag, og derfor hjalp hverken tømning af sidecache, Rank Maths filcache,
gemte indstillinger eller en ny post-gemning: XML'en blev ganske vist bygget ved hver
forespørgsel, men Rank Math serverede sin egen cachede kopi fra før udrulningen.

**Rettelse (kørt 8/12).** `\RankMath\Sitemap\Cache::invalidate_storage()`, sletning af
de tre `_transient_*sitemap*`/`*rank_math*`-nøgler, `wp_cache_flush()` og
`w3tc_flush_all()`.

**Resultat, målt fra den offentlige XML med cache-busting:** `post-sitemap.xml` 54
URL'er, `page-sitemap.xml` 20 — 74 i alt, hvilket er præcis de offentlige sider.
`/kaffe-i-fryseren/` er med, og de opdaterede sider viser dagens `lastmod`
(2026-12-08T15:55Z og 15:35Z i stedet for 20-11). De 15 kladder der stadig er planlagt, svarer 404 og holdes korrekt ude af
sitemappen; det tal var 18 den 8. december.

**Udelukket undervejs:** sidecache (POST og cache-busting gav samme svar), filer i
webroden og `uploads/rank-math/` (tom), sitemap-tabeller (`SHOW TABLES` tom),
`rank-math-options-sitemap` og per-siden `rank_math_robots` (tomme på de nye sider).

**301.** `/om-kaffeguiden/` omdirigeres nu af en Rank Math-regel (id 16) med
`HTTP/2 301` til `https://brygguiden.dk/om-brygguiden/`; det er verificeret med curl.
`wp-plugin/brygguiden-redirects.php` ligger stadig i repoet som reserve for et site
uden Rank Math — Novamira afviser PHP-filskrivning uden for sin sandbox
(`403 php_sandbox_required`), så den kan ikke installeres den vej.

**Ingen side ændret:** forside, `/kaffe-i-fryseren/`, `/om-brygguiden/`, `/kontakt/`,
`/espressomaskine/` og `/pour-over/` svarer 200 med uændrede titler.

## Illustrationer, sitemap, ads.txt og 301 (8. december 2026)

**Illustrationer.** Hver artikel har sin egen figur, og markup'en står i selve
kladdefilen: alle 69 kladder indeholder `<figure class="bg-figure">` med sti til sin
egen fil, dansk alt-tekst, `width`/`height`, `loading="lazy"` og en billedtekst.
`tools/make_figures.py` genererer de 69 filer `assets/img/<slug>.svg` ud fra emnet i
`drafts/figures.json`; hver fil får artiklens egen nuance af emnets farve plus et
detaljesymbol valgt ud fra slugens nøgleord (tid, varme, vægt, bønne, dråbe, blad,
boble, gnist), så ingen to artikler deler billede. `tools/sitegen/figures.py` har
dansk alt-tekst og billedtekst pr. emne.

`tools/add_figures.py` indsætter figuren i en kladde der mangler den (idempotent), så
en ny artikel kan få sin figur med én kommando. Bygget (`tools/sitegen/render.py`)
indsætter kun en figur, hvis kladden ikke selv har en, omskriver `/assets/img/…` til
relativ sti og kopierer filerne med i `site/`. Bygget fejler, hvis en side mangler
figur, hvis alt-teksten mangler, eller hvis figurfilen ikke blev kopieret. De 19 gamle
delte motiv-filer er fjernet fra `assets/img/` (`aeropress.svg` og `stempelkande.svg`
er beholdt, fordi de også er slugs).

**Ved udrulning til WordPress.** Kladden indeholder figurstien `/assets/img/<slug>.svg`,
som er den sti `site/` serverer. WordPress skal derfor have de 69 filer lagt i
`/wp-content/uploads/brygguiden/img/` og stien omskrevet til
`/wp-content/uploads/brygguiden/img/<slug>.svg`, ellers svarer billederne 404 på det
levende site. `tools/brygguiden_push.py` skal gøre den omskrivning, før kladderne
gemmes.

**Sitemap.** Repoets sitemap genereres af `tools/sitegen/render.py` og indeholder
forsiden plus alle 66 sider med `lastmod` 2026-12-08. WordPress-sitemappen blev rettet
samme dag og viser nu alle 74 offentlige URL'er; se »Sitemap: årsag og rettelse« ovenfor.

**ads.txt.** Det levende site svarer 200 på https://brygguiden.dk/ads.txt med ejerens publisher-id (målt 9. december 2026). Repoets `assets/ads.txt` er rettet til samme id samme dag, så bygget kopierer det rigtige id til `site/ads.txt`, og GitHub Pages viser det samme som det levende site.

**301 fra `/om-kaffeguiden/`.** Det statiske site kan ikke udstede en rigtig 301, så
`render.py` skriver en omdirigeringsside på `/om-kaffeguiden/` med `noindex` og
`meta refresh` til `/om-brygguiden/`, og `build_site.py` kontrollerer, at den peger
rigtigt. På WordPress er den ægte 301 oprettet som Rank Math-regel (id 16);
`wp-plugin/brygguiden-redirects.php` er reserven, hvis Rank Math en dag ikke er der.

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

## Værktøjer (publiceret 9. december 2026)

De tre værktøjer fra 90-dagesplanen blev publiceret 9. december 2026 kl. 07.30 efter ejerens ja. De ligger i hovedmenuen under »Værktøjer« og linkes fra guiderne 252 (kaffeabonnement), 344 (kapsel vs. bønner), 280 (begynder-setup) og 100 (Guides):

| Værktøj | Side-id | Slug |
| --- | --- | --- |
| Udstyrs-finder | 540 | `/udstyrs-finder/` |
| Kaffe-økonomiberegner | 537 | `/kaffe-beregner/` |
| Kaffeabonnement-sammenligner | 539 | `/abonnement-sammenligner/` |

Kilde og byg: [`vaerktoejer/`](../vaerktoejer/README.md) og [`data/products.json`](../data/products.json). Indholdet i WordPress er kontrolleret byte for byte mod `vaerktoejer/build/` (md5), og scriptet ændres ikke af WordPress' indholdsfiltre. Efter publicering er det kontrolleret, at md5 er uændret, og at de renderede scripts er identiske med kilden (ingen `&#038;`). Rank Math-titler er sat (≤60 tegn). E-mail capture (uge 8) er ikke bygget.
