# Deployplan — brygguiden.dk (AdSense & Monetisering)

**Opdateret:** 30. november 2026 · **Roadmap:** [`ROADMAP.md`](ROADMAP.md)

Sitet har 32 indekserbare sider og de fleste tillidssider live. Denne plan dækker de sidste trin for at få **brygguiden.dk** godkendt i Google AdSense og klar til affiliate. Alt nedenfor ligger i repoet og er klar til udrulning; intet er ændret på det levende site herfra (regel 3 i [`AGENTS.md`](../AGENTS.md)).

## Leveret i repoet

| Artefakt | Fil | Punkt |
| --- | --- | --- |
| Child-tema-snippet: forfatter, én dato, Kontakt-link, brand i copyright | [`assets/brygguiden-child-functions.php`](../assets/brygguiden-child-functions.php) | 1.4, 1.5, 1.6 |
| REST-script til brandfix | [`tools/brygguiden_fix.py`](../tools/brygguiden_fix.py) | 1.5 |
| Udrulning af kladder (tør kørsel som standard) | [`tools/brygguiden_push.py`](../tools/brygguiden_push.py) | 4.1, 6.2, 6.3 |
| FAQPage-schema-generator | [`tools/brygguiden_faq_schema.py`](../tools/brygguiden_faq_schema.py) | 4.1, 6.2, 6.3 |
| Kladdeindeks: fil → punkt → slug | [`drafts/INDEX.md`](../drafts/INDEX.md) | 4.1, 6.2, 6.3 |
| 8 genudskrivninger (≥800 ord) — endnu ikke pushet | [`drafts/genudskrivning/`](../drafts/genudskrivning/) | 4.1 |
| 10 nye sider (804–871 ord) — på main | [`drafts/nye-sider/`](../drafts/nye-sider/) | 6.2, 6.3 |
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

Alle kladder i repoet er **804–871 ord**. Kør først schema-generatoren, så hver kladde får et FAQPage-schema der matcher dens FAQ-tekst — tre kladder har det ikke inline endnu:

```bash
python3 tools/brygguiden_faq_schema.py   # indsætter/opdaterer FAQPage-JSON-LD
python3 tools/brygguiden_push.py         # tør kørsel: viser mål og ordtal
```

Med adgangskode i miljøet og `--apply` skrives de til WordPress. Nye sider oprettes som **kladde**, så intet udgives uden ejerens ja. Se [`drafts/INDEX.md`](../drafts/INDEX.md) for kortlægningen fil → punkt → slug.

**Omskrevet til ≥800 ord (8 sider), ligger klar lokalt:** `kaffekvaern-til-filterkaffe`, `kaffeabonnement`, `rens-kaffekvaern`, `manuel-eller-fuldautomatisk-espressomaskine`, `espressokvaern`, `aeropress`, `mokkakande`, `stempelkande`. De pushes sammen med næste runde.

**Stadig under 500 ord og ikke omskrevet (10 sider):** `afkalkning-espressomaskine` 416, `kaffevaegt` 430, `maelkeskummer` 439, `filterkaffemaskine` 445, `cold-brew` 450, `gave-til-kaffeelsker` 459, `latte-art` 473, `espresso-smager-surt` 490, `pour-over` 490, `manuel-kaffekvaern` 494. De har allerede 3–5 interne links og egne overskrifter, så de kan genudskrives i samme mønster.

### 4. CMP, Search Console & Command Center (30 min)

Verificér TCF v2.2-banner med tydelig »Afvis«; bekræft domænet i Search Console via Site Kit og indsend `sitemap_index.xml`; opret app-kode »Command Center«, forbind sitet og indlæs de 29 søgeord.

**Kontrol:** ingen indekseringsfejl, og forbindelsestesten er grøn.

### 5. Ansøg om AdSense & Affiliate (løbende, ejerens konti)

Indsend sitet til AdSense og læg [`assets/ads.txt`](../assets/ads.txt) i roden med det rigtige publisher-id; ansøg via Partner-Ads og Adtraction; opret godkendte links som `/go/<navn>/` med `rel="sponsored nofollow"`.

## Kontrolstatus 30. november 2026

| Kontrol | Resultat |
| --- | --- |
| 32 sider hentet fra sitemap | ✓ |
| `[[…]]`/`{{…}}`-pladsholdere i live-indhold | ✓ ingen |
| Pladsholdere i kladder | ✓ ingen (kontrolleres af push-scriptet) |
| Kladder under 800 ord | ✓ ingen (mindste: 804) |
| FAQPage-schema i kladder | ◐ 7 af 10 inline; genereres af `brygguiden_faq_schema.py` |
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
