# Deployplan — brygguiden.dk (AdSense & Monetisering)

**Opdateret:** 10. december 2026 · **Roadmap:** [`ROADMAP.md`](ROADMAP.md) · **GSD-faser og blokeringer:** [`.planning/ROADMAP.md`](../.planning/ROADMAP.md)

Sitet har 74 offentlige URL'er i WordPress-sitemappen: 54 indlæg og 20 sider (målt 9. december 2026). Repoet har nu **63 forbrugerkladder** i `drafts/` (0 stubbe under 800 ord, heraf 3 interaktive værktøjer tilføjet 10. december 2026 som endnu ikke er pushet til WordPress) og **9 interne driftsguides** i [`docs/drift/`](drift/), som er flyttet ud af `drafts/` for at beskytte mod utilsigtet publicering til forbrugersitet. Denne plan dækker de sidste trin for at få **brygguiden.dk** godkendt i Google AdSense og klar til affiliate. Alt nedenfor ligger i repoet. Udrulningen af de første 60 sider blev gennemført 8. december 2026 efter ejerens godkendelse (se trin 3); indtil da var intet ændret på det levende site herfra (regel 3 i [`AGENTS.md`](../AGENTS.md)).

## Leveret i repoet

| Artefakt | Fil | Punkt |
| --- | --- | --- |
| Child-tema-snippet: forfatter, én dato, Kontakt-link, brand i copyright | [`assets/brygguiden-child-functions.php`](../assets/brygguiden-child-functions.php) | 1.4, 1.5, 1.6 |
| REST-script til brandfix | [`tools/brygguiden_fix.py`](../tools/brygguiden_fix.py) | 1.5 |
| Udrulning af kladder (tør kørsel som standard) | [`tools/brygguiden_push.py`](../tools/brygguiden_push.py) | 4.1, 6.2, 6.3 |
| FAQPage-schema-generator | [`tools/brygguiden_faq_schema.py`](../tools/brygguiden_faq_schema.py) | 4.1, 6.2, 6.3 |
| Kladdeindeks: fil → punkt → slug | [`drafts/INDEX.md`](../drafts/INDEX.md) | 4.1, 6.2, 6.3 |
| 18 genudskrivninger (818–901 ord) | [`drafts/genudskrivning/`](../drafts/genudskrivning/) | 4.1 |
| 11 nye sider (818–957 ord) | [`drafts/nye-sider/`](../drafts/nye-sider/) | 6.2, 6.3 |
| 21 nye guides, batch 2 (823–1.116 ord) | [`drafts/nye-sider/`](../drafts/nye-sider/) | 6.6 |
| 3 interaktive værktøjer (949–963 ord ekskl. `<script>`; ikke udrullet til WP) | [`drafts/nye-sider/`](../drafts/nye-sider/) | UNIFIED 1.2 |
| 4 udbyggede guides i `01`–`04`-serien (997–1.047 ord) | [`drafts/`](../drafts/) | 6.3 |
| 6 tillids- og struktursider (829–885 ord) | [`drafts/nye-sider/`](../drafts/nye-sider/) | 1.3–1.6, 2.5, 4.2, 4.4, 5.1, 5.5 |
| 9 interne drifts- og opsætningsguides | [`docs/drift/`](drift/) | 3.3–3.5, 4.3, 5.2–5.4, 6.4, 6.5 |
| AdSense-CSS, logo, OG-billeder, ads.txt | [`assets/`](../assets/) | 2.3, 2.4, 5.1 |
| 63 figurer med `<title>` og unikke alt-/billedtekster + generatorer | [`assets/img/`](../assets/img/), [`tools/make_figures.py`](../tools/make_figures.py), [`tools/add_figures.py`](../tools/add_figures.py) | 2.3, 6.1 |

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

**Kontrol:** PageSpeed mobil på forside og `/kaffekvaern-til-filterkaffe/` er grøn; annoncezoner har fast `min-height` (top 120 px, in-article 310 px, bund 320 px).

### 3. Udrul kladderne (30–60 min)

Repoet har 63 forbrugerkladder: alle **63 sider ligger på 829–1.125 ord** (målt af bygget uden `<script>`) og **0 stubbe** under 800 ord (se [`drafts/UNPUBLISHED.md`](../drafts/UNPUBLISHED.md)). De 9 interne SOP-/opsætningsguides ligger separat i [`docs/drift/`](drift/).

**Udrullet 8. december 2026** gennem Novamira-forbindelsen (OAuth med `full_access`) i stedet for en applikationsadgangskode: 19 manglende sider blev oprettet som kladde og derefter publiceret på ejerens godkendelse, og tre publicerede sider under 800 ord blev opdateret med repoets tekst. 65 kladder blev lagt i WordPress. Målt 9. december 2026 svarer 51 af de tidligere 66 sider 200; de sidste 15 er planlagt af Autopilot og svarer 404. De 3 interaktive værktøjskladder fra 10. december (`/udstyrs-finder/`, `/kaffe-beregner/`, `/kaffeabonnement-sammenligner/`) er endnu ikke udrullet til WordPress.

Den automatiske vej nedenfor kan stadig bruges, når `WP_USER` og `WP_APP_PASSWORD` findes i miljøet — først FAQ-schema-værktøjet, så push-scriptet (som automatisk stripper eventuelle `ca-pub-XXXX`, omskriver `/assets/img/` til `/wp-content/uploads/brygguiden/img/` og sender Rank Math meta):

```bash
python3 tools/brygguiden_faq_schema.py            # indsætter/opdaterer FAQPage-JSON-LD
python3 tools/brygguiden_push.py                  # tør kørsel: viser mål og ordtal
python3 tools/brygguiden_push.py --apply          # skriver til WordPress
```

De 18 genudskrivninger opdaterer de **eksisterende** sider in-place på deres nuværende slug (se [`drafts/INDEX.md`](../drafts/INDEX.md)); de øvrige 45 sider (41 i `nye-sider/` inkl. de 3 interaktive værktøjer og 4 i `01`–`04`-serien) oprettes/opdateres som **kladde**, så intet udgives uden ejerens ja.

Driftsguidesne i `docs/drift/` er: `wordpress-app-kode`, `soegeord-i-command-center`, `indholdsmaskinen`, `site-kit-og-search-console`, `adsense-forbindelse`, `partner-ads-og-affiliate`, `affiliate-netvaerk`, `billedguide-ai` og `dag-90-beslutning`. De beskriver opsætningen trinvist internt og skal ikke publiceres på forbrugersitet.

### 4. CMP, Search Console & Command Center (30 min)

Verificér TCF v2.2-banner med tydelig »Afvis«; bekræft domænet i Search Console via Site Kit og indsend `sitemap_index.xml`; opret app-kode »Command Center«, forbind sitet og indlæs de 29 søgeord. Trinvise guides: [`privatliv-og-cookies`](../drafts/nye-sider/privatliv-og-cookies.html), [`site-kit-og-search-console`](drift/site-kit-og-search-console.html), [`wordpress-app-kode`](drift/wordpress-app-kode.html).

**Kontrol:** ingen indekseringsfejl, og forbindelsestesten er grøn.

Livekontrollen 15/12 bekræftede [det annoncerede Rank Math-sitemap](https://brygguiden.dk/sitemap_index.xml), 63 af 63 SVG-filer og en gammel sitemap-URL med viderestilling. Se [livekontrollen i roadmappet](ROADMAP.md#søgesynlighed-og-livekontrol--15-december-2026) før næste Search Console-kontrol.

### 5. Ansøg om AdSense & Affiliate (løbende, ejerens konti)

Indsend sitet til AdSense; både det levende site og repoets [`assets/ads.txt`](../assets/ads.txt) har nu den verificerede linje med publisher-id `pub-3051998776166018` (synkroniseret read-only 10. december 2026), mens status `Fundet`/Godkendt i Google AdSense stadig afventer ejerens bekræftelse. Ansøg via Partner-Ads og Adtraction; opret godkendte links som `/go/<navn>/` med `rel="sponsored nofollow"`. Trinvis: [`affiliate-og-reklame`](../drafts/nye-sider/affiliate-og-reklame.html), [`partner-ads-og-affiliate`](drift/partner-ads-og-affiliate.html), [`affiliate-netvaerk`](drift/affiliate-netvaerk.html), [`adsense-forbindelse`](drift/adsense-forbindelse.html).

## Kontrolstatus (opdateret 10. december 2026)

| Kontrol | Resultat |
| --- | --- |
| Forbrugerkladder i repoet | ✓ 63 (18 genudskrivninger, 41 nye sider inkl. 3 interaktive værktøjer, 4 fra `01`–`04`-serien) |
| Interne driftsguides i `docs/drift/` | ✓ 9 (adskilt fra `drafts/` for AdSense-beskyttelse) |
| Kladder under 800 ord | ✓ 0; alle 63 sider er 829–1.125 ord (uden `<script>`) |
| FAQPage-schema i kladder | ✓ 63 af 63 inline og gyldig JSON |
| Interne links og orphans i kladder | ✓ 0 ødelagte interne links, 0 orphans, alle har >= 2 udgående interne links |
| Kladder lagt i WordPress | ✓ 65 (8. december 2026; de 3 interaktive værktøjer fra 10. dec. afventer fortsat udrulning) |
| Sider der svarer 200 på brygguiden.dk | ✓ 51 af 66 (9. december 2026); 15 er planlagt af Autopilot og svarer 404 |
| Offentlige kladder kontrolleret over HTTP | ✓ 51 af 51 svarer 200 med 800+ ord, FAQPage og kladdens indhold |
| Statisk byg og verifikation | ✓ 63 sider, 0 problemer; `verify.py` 7 af 7 kontroller (inkl. 31 unit tests og `php -l`) |
| Publicerede sider under 800 ord | ✓ rettet: espressomaskine 667→826, kontakt 573→826, saadan-tester-vi 384→817 |
| `[[…]]`/`{{…}}`-pladsholdere i live-indhold | ✓ ingen (og `[[BUTIK]]` fjernet fra child-tema) |
| Gammelt brandnavn i synlig tekst | ✓ 0 forekomster (kun child-temaets mappenavn og gamle URL'er) |
| Kontakt-link i footer | ✓ findes |
| Nye siders robots-meta og OG/JSON-LD | ✓ `index, follow`, OG/Twitter meta + `Article` og `BreadcrumbList` JSON-LD |
| Illustrationer på alle sider | ✓ 63 figurer (`assets/img/<slug>.svg` med `<title>`), unik alt-/billedtekst pr. artikel, `fetchpriority="high"` på hero-figur |
| Open Graph-billeder | ✓ `assets/brygguiden-og.webp` + pr-side `assets/og/<slug>.webp` (`1200×630`) |
| XML-sitemap i repoet | ✓ `site/sitemap.xml` med alle 63 sider plus forside |
| XML-sitemap på WordPress | ✓ rettet 8/12: 54 indlæg + 20 sider = 74 URL'er, alle offentlige med, `lastmod` 2026-12-08 |
| `ads.txt` | ✓ live 9/12 & repo synkroniseret 10/12 (`pub-3051998776166018`, 0 advarsler); AdSense UI-status `Fundet`/Godkendt afventer fortsat ejer |
| 301 fra gamle slugs | ✓ live: `/om-kaffeguiden/` → `/om-brygguiden/`; `render.REDIRECTS` og `wp-plugin/brygguiden-redirects.php` dækker nu alle 8 gamle slugs + `/guides/<slug>/` |
| Core Web Vitals | Ikke målt — delt PageSpeed-kvote opbrugt |

### Målt status 10. december 2026

- **Repo:** 63 forbrugerkladder (0 stubbe, inkl. 3 interaktive værktøjer i `drafts/nye-sider/`) samt 9 interne driftsguides i `docs/drift/`. Alle 63 forbrugerkladder har FAQPage-schema, unik figur med `<title>` og unik alt-/billedtekst, samt trimmet meta description (<= 155 tegn).
- **Statisk byg:** `python3 tools/build_site.py --check` skriver 63 sider med OG-billeder, `Article` + `BreadcrumbList` JSON-LD og melder 0 problemer (inkl. 0 `ads.txt`-advarsler). `python3 tools/verify.py` består 7 af 7 kontroller (inkl. 31 unit/integrationstests og `php -l`).
- **Live på brygguiden.dk:** 51 sider svarer 200 (målt 9. december 2026). 15 svarer 404, fordi Autopilot stadig har dem planlagt: `americano-vs-filterkaffe`, `arabica-vs-robusta`, `cupping-derhjemme`, `dansk-kaffekultur`, `espresso-forhold-og-dosis`, `kaffegrums-i-haven`, `kaffens-vej-fra-boenne-til-kop`, `koffeinfri-kaffe`, `pre-infusion-og-blooming`, `ristretto-espresso-lungo`, `single-origin-vs-blend`, `smagshjulet-for-kaffe`, `supermarkedskaffe-vs-friskristet`, `tamping-og-distribution`, `vasket-vs-naturlig-kaffe`. De 3 nye værktøjskladder (`/udstyrs-finder/`, `/kaffe-beregner/`, `/kaffeabonnement-sammenligner/`) er endnu ikke pushet til WordPress.
- **Canonical:** de 15 sider peger på deres egen brygguiden.dk-URL, som endnu ikke findes. Fejlen forsvinder, når siderne publiceres i WordPress; det kræver ejerens godkendelse.
- **Tidligere stubbe (`02`–`04`):** `kaffens-formaling` (1.066 ord), `hvorfor-smager-kaffe-sur-eller-bitter` (1.042 ord) og `afkalkning-af-kaffemaskine` (1.032 ord) er nu fulde guides over 1.000 ord uden dummy AdSense-tags og indgår i det statiske byg (klar til udrulning til WordPress).
- **`ads.txt`:** både det levende site (`https://brygguiden.dk/ads.txt`) og repoets `assets/ads.txt` svarer med `google.com, pub-3051998776166018, DIRECT, f08c47fec0942fa0` (synkroniseret read-only 10. december 2026 og dækket af `tools/tests/test_ads_txt.py`).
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
uden Rank Math (opdateret med alle 8 gamle slugs + `/guides/<slug>/`) — Novamira afviser
PHP-filskrivning uden for sin sandbox (`403 php_sandbox_required`), så den kan ikke
installeres den vej.

**Ingen side ændret:** forside, `/kaffe-i-fryseren/`, `/om-brygguiden/`, `/kontakt/`,
`/espressomaskine/` og `/pour-over/` svarer 200 med uændrede titler.

## Illustrationer, sitemap, ads.txt og 301 (opdateret 10. december 2026)

**Illustrationer.** Hver artikel har sin egen figur, og markup'en står i selve
kladdefilen: alle 63 forbrugerkladder indeholder `<figure class="bg-figure">` med sti til sin
egen fil, unik dansk alt-tekst, `width`/`height`, `fetchpriority="high"` og en unik billedtekst.
`tools/make_figures.py` genererer de 63 filer `assets/img/<slug>.svg` (med `<title>`) ud fra emnet i
`drafts/figures.json`; hver fil får artiklens egen nuance af emnets farve plus et
detaljesymbol valgt ud fra slugens nøgleord (tid, varme, vægt, bønne, dråbe, blad,
boble, gnist), så ingen to artikler deler billede. `tools/sitegen/figures.py` læser de unikke tekster fra `drafts/figures.json`.

`tools/add_figures.py` indsætter (eller opdaterer med `--update`) figuren i en kladde der mangler den (idempotent), så
en ny artikel kan få sin figur med én kommando. Bygget (`tools/sitegen/render.py`)
indsætter kun en figur, hvis kladden ikke selv har en, omskriver `/assets/img/…` til
relativ sti og kopierer filerne med i `site/`. Bygget fejler, hvis en side mangler
figur, hvis alt-teksten mangler eller ikke er unik, eller hvis figurfilen ikke blev kopieret.

**Ved udrulning til WordPress.** Kladden indeholder figurstien `/assets/img/<slug>.svg`,
som er den sti `site/` serverer. WordPress skal derfor have de 63 filer lagt i
`/wp-content/uploads/brygguiden/img/` og `tools/brygguiden_push.py` omskriver automatisk stien til
`/wp-content/uploads/brygguiden/img/<slug>.svg`, før kladderne gemmes.

**Sitemap.** Repoets sitemap genereres af `tools/sitegen/render.py` og indeholder
forsiden plus alle 63 sider med `lastmod` 2026-12-10. WordPress-sitemappen blev rettet
8/12 og viser de offentlige URL'er; se »Sitemap: årsag og rettelse« ovenfor.

**ads.txt.** Det levende site svarer 200 på https://brygguiden.dk/ads.txt med ejerens publisher-id (`pub-3051998776166018`), og repoets `assets/ads.txt` blev synkroniseret read-only den 10. december 2026 (dækket af `tools/tests/test_ads_txt.py`), så `site/ads.txt` og GitHub Pages matcher live-sitet uden pladsholdere:

```
google.com, pub-3051998776166018, DIRECT, f08c47fec0942fa0
```

**301 fra gamle adresser.** Det statiske site kan ikke udstede en rigtig 301, så
`render.py` skriver omdirigeringssider (bl.a. `/om-kaffeguiden/`, `/affiliate/`, `/kaffekvaern/`, `/espresso/`) med `noindex` og
`meta refresh` til de kanoniske slugs, og `build_site.py` kontrollerer, at de peger
rigtigt. På WordPress er 301-reglerne samlet i `wp-plugin/brygguiden-redirects.php` som reserve for Rank Math.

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

## Sikker publicering af det statiske GitHub Pages-spejl

Push til `main` og pull requests skal kun bygge og validere. GitHub Pages publiceres kun ved et bevidst, manuelt workflow-kald på `main` med input `confirm` sat til `PUBLISH` (Actions → Byg og publicér det statiske site → Run workflow). Kontrollér den valgte commit og godkend indholdet først. Dette er ikke en godkendelse af WordPress-publicering; WordPress har sin egen draft-first-gate. Kør aldrig workflow-dispatch som automatisk opfølgning på en merge.

## 2026-12-18 – Brand-rettelse affiliate-linje (afventer udrulning)
- `bg_fix_affiliate_bar_brand()` i `assets/brygguiden-child-functions.php` retter "Kaffeguiden kan modtage provision" → "Brygguiden ...".
- Status: kode skrevet, `php -l` OK. IKKE udrullet/verificeret. Kræver ejer-godkendelse og udrulning via Command Center.
- Mangler: sociale URLs (`kaffeguiden.dk`) afventer bekræftede handles; menuen er uløst (antal punkter står i docs/ROADMAP.md).
