# Deployplan — brygguiden.dk (AdSense & Monetisering)

**Opdateret:** 1. december 2026 · **Roadmap:** [`ROADMAP.md`](ROADMAP.md)

Sitet har 37 guides i sitemap og tillidssiderne live (hentet 1. december 2026). Denne plan dækker de sidste trin for at få **brygguiden.dk** godkendt i Google AdSense og klar til affiliate. Alt nedenfor ligger i repoet og er klar til udrulning; intet er ændret på det levende site herfra (regel 3 i [`AGENTS.md`](../AGENTS.md)).

## Leveret i repoet

| Artefakt | Fil | Punkt |
| --- | --- | --- |
| Child-tema-snippet: forfatter, én dato, Kontakt-link, brand i copyright | [`assets/brygguiden-child-functions.php`](../assets/brygguiden-child-functions.php) | 1.4, 1.5, 1.6 |
| REST-script til brandfix | [`tools/brygguiden_fix.py`](../tools/brygguiden_fix.py) | 1.5 |
| Udrulning af kladder (tør kørsel som standard) | [`tools/brygguiden_push.py`](../tools/brygguiden_push.py) | 4.1, 6.2, 6.3 |
| FAQPage-schema-generator | [`tools/brygguiden_faq_schema.py`](../tools/brygguiden_faq_schema.py) | 4.1, 6.2, 6.3 |
| Kladdeindeks: fil → punkt → slug | [`drafts/INDEX.md`](../drafts/INDEX.md) | 4.1, 6.2, 6.3 |
| 18 genudskrivninger (802–873 ord) — på main, endnu ikke pushet | [`drafts/genudskrivning/`](../drafts/genudskrivning/) | 4.1 |
| 10 nye sider (804–871 ord) — på main | [`drafts/nye-sider/`](../drafts/nye-sider/) | 6.2, 6.3 |
| 20 nye guides, batch 2 (803–1.086 ord) — på main | [`drafts/nye-sider/`](../drafts/nye-sider/) | 6.6 |
| 8 tillids- og struktursider (816–872 ord) — på main | [`drafts/nye-sider/`](../drafts/nye-sider/) | 1.3–1.6, 2.5, 4.2, 4.4, 5.1, 5.5, 6.4 |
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

Erstat til sidst `/kontakt/`-sidens indhold med [`sider/kontakt.md`](sider/kontakt.md) (97 → ca. 480 ord).

**Kontrol:** footeren har `href="https://brygguiden.dk/kontakt/"` og `© Brygguiden`; en guide viser redaktionsnavnet og kun én dato; `grep -c Kaffeguiden` på forsiden giver `0`.

### 2. Design & CLS-sikring (20 min)

Indsæt `assets/brygguiden-adsense.css` (ingen eksterne kald), og sæt `assets/brygguiden-logo.svg` som logo. CSS'en bruger et system-font-stack; vil du have egen skrift, læg `woff2` i `/fonts/` med `@font-face`.

**Kontrol:** PageSpeed mobil på forside og `/kaffekvaern/` er grøn; annoncezoner har fast `min-height` (top 120 px, in-article 310 px, bund 320 px).

### 3. Udrul kladderne (30–60 min)

Alle 56 kladder i repoet er **802–1.086 ord**. Så snart `WP_USER` og `WP_APP_PASSWORD` findes i miljøet, udrulles hele leverancen i denne rækkefølge — først FAQ-schema-værktøjet, så push-scriptet:

```bash
python3 tools/brygguiden_faq_schema.py            # indsætter/opdaterer FAQPage-JSON-LD
python3 tools/brygguiden_push.py                  # tør kørsel: viser mål og ordtal
python3 tools/brygguiden_push.py --apply          # skriver til WordPress
```

De 18 genudskrivninger opdaterer de **eksisterende** sider in-place på deres nuværende slug (se [`drafts/INDEX.md`](../drafts/INDEX.md)); de 38 nye sider (10 fra batch 1, 20 fra batch 2 og 8 tillids- og struktursider) oprettes som **kladde**, så intet udgives uden ejerens ja. Batch 2 er: `americano-vs-filterkaffe` 833, `arabica-vs-robusta` 864, `chemex-brygning` 833, `cortado-og-macchiato` 822, `cupping-derhjemme` 852, `dansk-kaffekultur` 854, `espresso-forhold-og-dosis` 836, `flat-white-latte-cappuccino` 862, `kaffe-i-fryseren` 1086, `kaffegrums-i-haven` 868, `kaffens-vej-fra-boenne-til-kop` 809, `koffeinfri-kaffe` 868, `maelk-til-kaffe` 830, `pre-infusion-og-blooming` 893, `ristretto-espresso-lungo` 838, `single-origin-vs-blend` 877, `smagshjulet-for-kaffe` 803, `supermarkedskaffe-vs-friskristet` 836, `tamping-og-distribution` 943, `vasket-vs-naturlig-kaffe` 825. Tillids- og struktursiderne er: `affiliate-og-reklame` 816, `billedguide-ai` 872, `espressomaskine` 826, `guides-oversigt` 824, `kontakt` 826, `om-brygguiden` 831, `privatliv-og-cookies` 816, `saadan-tester-vi` 817.

**Genudskrevet til 800+ ord i `drafts/genudskrivning/` (18 sider, alle erstatter deres live-slug):** `aeropress` 810, `afkalkning-espressomaskine` 847, `cold-brew` 873, `espresso-smager-surt` 824, `espressokvaern` 815, `filterkaffemaskine` 819, `gave-til-kaffeelsker` 862, `kaffeabonnement` 804, `kaffekvaern-til-filterkaffe` 811, `kaffevaegt` 869, `latte-art` 837, `maelkeskummer` 856, `manuel-eller-fuldautomatisk-espressomaskine` 815, `manuel-kaffekvaern` 840, `mokkakande` 822, `pour-over` 869, `rens-kaffekvaern` 810, `stempelkande` 802. Verificeret i frisk klon 1/12: 56 kladder, 0 problem(er).

### 4. CMP, Search Console & Command Center (30 min)

Verificér TCF v2.2-banner med tydelig »Afvis«; bekræft domænet i Search Console via Site Kit og indsend `sitemap_index.xml`; opret app-kode »Command Center«, forbind sitet og indlæs de 29 søgeord.

**Kontrol:** ingen indekseringsfejl, og forbindelsestesten er grøn.

### 5. Ansøg om AdSense & Affiliate (løbende, ejerens konti)

Indsend sitet til AdSense og læg [`assets/ads.txt`](../assets/ads.txt) i roden med det rigtige publisher-id; ansøg via Partner-Ads og Adtraction; opret godkendte links som `/go/<navn>/` med `rel="sponsored nofollow"`.

## Kontrolstatus 1. december 2026

| Kontrol | Resultat |
| --- | --- |
| 37 sider hentet fra sitemap | ✓ |
| `[[…]]`/`{{…}}`-pladsholdere i live-indhold | ✓ ingen |
| Pladsholdere i kladder | ✓ ingen (kontrolleres af push-scriptet) |
| Kladder under 800 ord | ✓ ingen (mindste: 802, 56 kladder) |
| FAQPage-schema i kladder | ✓ 56 af 56 inline og gyldig JSON |
| 20 nye guides (batch 2) | ✓ alle ≥800 ord, alle med FAQPage-schema |
| 8 tillids- og struktursider | ✓ alle ≥800 ord, alle med FAQPage-schema |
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
| En udrullet side er forkert | Sæt den tilbage til kladde eller gendan revisionen |
| Plugin vælter sitet | Deaktivér eller omdøb plugin-mappen |
