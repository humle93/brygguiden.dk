# Deployplan — brygguiden.dk (Kaffeguiden)

**Opdateret:** 19. november 2026 · **Roadmap:** [`ROADMAP.md`](ROADMAP.md)

Planen tager sitet fra den nuværende tilstand (WordPress kører, men med engelsk skabelonindhold) til en dansk, indekseret side med affiliate-links. Hvert trin har en kontrol, der skal passe, før det næste begynder.

## Tilstand 19. november 2026 (målt udefra)

| Hvad | Nu | Mål |
| --- | --- | --- |
| Hosting | Simply.com (`Server: Simply.com`), https | Uændret |
| Navn og sprog | Kaffeguiden, `da-DK`, Europe/Copenhagen | Uændret |
| Tema | GeneratePress + child-tema `kaffeguiden` | Uændret, styling efter designbriefen |
| Indeksering | **`index, follow`** | `noindex` indtil trin 7 |
| Sider | Home, About, Blog, Resources, FAQ, Contact (engelsk) | Danske sider og 14 kladder |
| Indlæg | 8 engelske skabelonindlæg | Fjernet |
| Plugins | Rank Math, Complianz, Site Kit, Wordfence, Redirection, Really Simple Security, WPForms, WP Mail SMTP, Metricool, AI Engine, Novamira, Steamgears Autopilot | Dubletterne er allerede slået fra |

## Adgang

Arbejdet på sitet sker over MCP, ikke over SSH.

| Vej | Status | Bemærkning |
| --- | --- | --- |
| ChatGPT med Novamira-connectoren | Virker | Den vej ejeren bruger nu |
| claude.ai-connector `https://brygguiden.dk/wp-json/mcp/novamira-oauth` | Ikke oprettet | Tilføjes i claude.ai → Indstillinger → Connectors |
| Novamira CLI fra Claude Code (cloud) | Blokeret | Cloud-miljøet `command-center` har en netværkshemmelighed for brygguiden.dk, der overskriver `Authorization`. Slet den under miljøets Network secrets, så virker `novamira auth login 'https://brygguiden.dk/' --device` |
| SSH + `tools/kaffeguiden_setup.sh` (steamgears-site) | Ikke brugt | Scriptet forventer et tomt WordPress og er kun afprøvet mod et falsk wp-cli |

## Trin

### 1. Stop indeksering (5 min) — først

- Sæt `blog_public` til `0` (Indstillinger → Læsning → »Bed søgemaskiner om ikke at indeksere«).
- **Kontrol:** `curl -s https://brygguiden.dk/ | grep -o '<meta name="robots"[^>]*>'` viser `noindex`.

### 2. Ryd det engelske indhold (15 min)

- Flyt de 8 engelske indlæg og siderne Home, About, Blog, Resources og FAQ til **papirkurven** (ikke permanent).
- Omdøb Contact til »Kontakt« (slug `kontakt`), og skriv teksten på dansk.
- **Kontrol:** `/wp-json/wp/v2/posts` er tom, og `/wp-json/wp/v2/pages` viser kun `kontakt`.

### 3. Grundindstillinger (10 min)

- `siteurl` og `home` = `https://brygguiden.dk`. Permalinks `/%postname%/`. Kommentarer lukket. Datoformat `j. F Y`, mandag som første ugedag.
- **Kontrol:** `/wp-json/` viser `"url":"https://brygguiden.dk"` (ikke `http://`).

### 4. De 15 danske kladder (1-2 timer)

Opret siden **Guides** (slug `guides`, kladde) og de 14 tekstsider som **kladder** med slug, overordnet side og Rank Math-meta fra filerne. Teksterne bruges, som de står: titlen er linje 1, den kursive redaktørnote kommer ikke med, og blokken efter sidste `---` er meta.

Adresserne er `https://raw.githubusercontent.com/humle93/steamgears-site/main/docs/library/` + filnavnet:

| # | Side | Slug | Under | Fil |
| --- | --- | --- | --- | --- |
| 1 | Om Kaffeguiden | om | – | `kaffeguiden-side-om-2026-11-12.md` |
| 2 | Sådan tester vi | saadan-tester-vi | – | `kaffeguiden-side-saadan-tester-vi-2026-11-12.md` |
| 3 | Sådan tjener vi penge | affiliate | – | `kaffeguiden-side-affiliate-2026-11-12.md` |
| 4 | Kaffekværn: sådan vælger du den rigtige | kaffekvaern | – | `kaffeguiden-artikel-kaffekvaern-2026-11-12.md` |
| 5 | Pour over: udstyr, opskrift og de typiske fejl | pour-over | – | `kaffeguiden-artikel-pour-over-2026-11-12.md` |
| 6 | Kaffebønner: sådan finder du de bedste | kaffeboenner | – | `kaffeguiden-artikel-kaffeboenner-2026-11-12.md` |
| 7 | Cold brew: opskrift, forhold og holdbarhed | cold-brew | Guides | `kaffeguiden-artikel-cold-brew-2026-11-12.md` |
| 8 | AeroPress: opskrifter og tips | aeropress | Guides | `kaffeguiden-artikel-aeropress-2026-11-12.md` |
| 9 | Stempelkande: sådan bliver kaffen god | stempelkande | Guides | `kaffeguiden-artikel-stempelkande-2026-11-12.md` |
| 10 | Sådan laver du espresso derhjemme | espresso | Guides | `kaffeguiden-artikel-espresso-2026-11-12.md` |
| 11 | Latte art for begyndere | latte-art | Guides | `kaffeguiden-artikel-latte-art-2026-11-12.md` |
| 12 | Afkalkning af espressomaskine: sådan og hvor tit | afkalkning-espressomaskine | Guides | `kaffeguiden-artikel-afkalkning-2026-11-12.md` |
| 13 | Rens din kaffekværn: sådan og hvor tit | rens-kaffekvaern | Guides | `kaffeguiden-artikel-rens-kaffekvaern-2026-11-12.md` |
| 14 | Mokkakande: sådan bruger du den | mokkakande | Guides | `kaffeguiden-artikel-mokkakande-2026-11-12.md` |

`[[AFFILIATE: …]]`- og `[[LINK: …]]`-felter bliver stående som synlig tekst, til de kan udfyldes.

- **Kontrol:** 15 kladder, ingen udgivet, 8 under `/guides/`, og alle 14 tekstsider har `rank_math_title`, `rank_math_description` og `rank_math_focus_keyword`.

### 5. Forside, menu, footer og design (2-4 timer)

- Statisk forside »Find det rigtige kaffegrej« med indgange til Kaffekværn, Pour over, Kaffebønner og Guides.
- Hovedmenu: Kaffekværn · Pour over · Kaffebønner · Guides · Om. Footer: Om · Sådan tester vi · Affiliate · Privatliv og cookies · Kontakt.
- Farver, skrift og genbrugelige blokke efter designbriefen: lys eg og hvid, kaffebrun accent, lokal skrift, affiliate-linje, produktboks og annoncepladser med fast højde.
- **Kontrol:** forsiden og én kladde ser rigtige ud på mobil og desktop i forhåndsvisning. Ingen links giver 404.

### 6. Command Center (20 min)

1. Lav en applikationsadgangskode »Command Center« til admin-brugeren (Brugere → Profil).
2. I Command Center: vælg projektet **Kaffeguiden**, Moduler → Forbindelser: `https://brygguiden.dk`, brugeren og adgangskoden. Tryk *Test*.
3. Keywords: indsæt de 29 søgeord fra planens §2, og tryk *Tjek positioner* (kræver `SERPAPI_KEY`).
4. Flows: skabelonen *Indholdsmaskinen*. Den laver kun kladder.
- **Kontrol:** forbindelsestesten er grøn, og Keywords viser 29 søgeord med en første måling.

### 7. Lancering (30 min) — kun med ejerens ja

1. Ingen `[[…]]`-pladsholdere på de sider, der udgives.
2. Cookiebanneret vises, og »Afvis« virker. PageSpeed Insights på mobil for forsiden og `/kaffekvaern/` uden røde Core Web Vitals.
3. Udgiv i rækkefølgen: Om, Sådan tester vi, Affiliate, privatlivspolitik, Kontakt, de 8 guides og til sidst søjlerne.
4. Slå indeksering til (`blog_public = 1`), forbind Site Kit, bekræft sitet i Search Console, og send `sitemap_index.xml`.
- **Kontrol:** `meta robots` viser `index, follow`, og Search Console har modtaget sitemappet.

### 8. Indtægt (løbende)

- **Nu:** konti hos Partner-Ads og Adtraction (evt. Awin og Daisycon). Ansøg til kaffebutikkernes programmer, når trin 7 er gjort.
- **Godkendte links:** ThirstyAffiliates `/go/<navn>/` med `sponsored nofollow`, og Reklamelink-mærkning ved linket. Erstat `[[AFFILIATE: …]]`.
- **AdSense:** ved ca. 10-15 udgivne sider og lidt trafik. `ads.txt` i roden. Forbind i Command Center under Sites & AdSense.

## Rollback

| Hvis | Gør |
| --- | --- |
| Noget forkert er udgivet | Sæt siden tilbage til kladde. Google fjerner den ved næste besøg |
| Engelske sider skal tilbage | Gendan dem fra papirkurven (de slettes ikke permanent i trin 2) |
| Et plugin vælter sitet | Slå det fra under Plugins (eller omdøb mappen via Simplys filhåndtering) |
| Indeksering slået til for tidligt | Sæt `blog_public = 0`, og fjern URL'erne i Search Console → Fjernelser |

## Hvem gør hvad

| Trin | Ejer | ChatGPT/Claude via MCP |
| --- | --- | --- |
| 1-5 | Godkender | Udfører og rapporterer |
| 6 | Opretter adgangskoden og indsætter den i Command Center | Kan oprette adgangskoden |
| 7 | Siger ja til udgivelse og forbinder Google | Udfører kontrollen og udgivelsen |
| 8 | Opretter konti og ansøger | Indsætter godkendte links |
