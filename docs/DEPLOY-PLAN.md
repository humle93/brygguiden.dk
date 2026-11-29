# Deployplan — brygguiden.dk (AdSense & Monetisering)

**Opdateret:** 29. november 2026 (målt på det levende site) · **Roadmap:** [`ROADMAP.md`](ROADMAP.md)

Sitet har allerede 25 danske guides og de fleste tillidssider live. Denne plan dækker de sidste tekniske og indholdsmæssige trin for at få **brygguiden.dk** godkendt i Google AdSense og klar til affiliate-omsætning.

## Tilstand 29. november 2026

Målt udefra på det offentlige site (HTML, `/wp-json/` og HTTP-status).

| Kontrol | Målt | Betydning for planen |
| --- | --- | --- |
| Navn | Titel, sitenavn, menu og forfatterbyline siger Brygguiden; footeren siger «© Kaffeguiden 2026» | Trin 1 er halvt færdigt |
| Sider og indlæg | 7 sider, 25 indlæg | Nok indhold til at ansøge |
| Guide-URL'er | **Flade indlæg** på rod-URL (`/cold-brew/`); `/guides/` er en side der linker til dem; `/guides/<navn>/` giver 301 til det flade indlæg | Guiderne skal udbygges på de eksisterende URL'er — ingen flytning nødvendig |
| Indeksering | `index, follow`; `/sitemap_index.xml` og `/robots.txt` svarer 200 | Trin 4 er delvist dækket |
| Kontakt | `/kontakt/` svarer 200 (97 ord), men linkes hverken fra menu eller footer | Trin 1 mangler footer-linket |
| AdSense/affiliate | `/ads.txt` og `/go/` svarer 404 | Trin 5 er ikke startet |
| Pladsholdere | Ingen `[[…]]` i de 32 udgivne sider og indlæg | Trin 3's pladsholder-kontrol er grøn |

## Adgang

| Vej | Status | Bemærkning |
| --- | --- | --- |
| ChatGPT med Novamira-connectoren | Virker | Primær MCP-vej |
| claude.ai-connector `https://brygguiden.dk/wp-json/mcp/novamira-oauth` | Klar til opsætning | Tilføjes i claude.ai → Indstillinger → Connectors |
| Command Center (WordPress REST API) | Mangler app-kode | Kræver applikationsadgangskode under Brugere → Profil |

## Trin mod AdSense-godkendelse

### 1. Tillid, brand og E-E-A-T (30 min) — delvist færdig
- ✓ **Kontakt-side:** `/kontakt/` er live med e-mail og svartid.
- ☐ **Footer-link:** Kontakt linkes hverken fra menu eller footer. Footeren viser i dag *Om*, *Sådan tester vi*, *Affiliate* og *Privatliv og cookies*.
- ☐ **Brandnavn:** Titel, sitenavn, menu og forfatter siger Brygguiden, men footeren skriver stadig «© Kaffeguiden 2026». Child-temaets mappe (`kaffeguiden`) og «Om»-sidens slug (`/om-kaffeguiden/`) er kosmetiske rester uden betydning for teksten.
- ✓ **Forfatter og dato:** Bylinen er «Redaktionen på Brygguiden», og datoen vises som ét «Opdateret:»-felt via CSS. Forfatterarkivet ligger stadig på `/author/humle91/`.
- **Kontrol:** ☐ Footeren har alle 5 tillidslinks, og en tilfældig guide viser korrekt forfatter, én dato og brandnavnet *Brygguiden*. Forfatter og dato er på plads; footer-link og footerens copyright mangler.

### 2. Design & CLS-sikring (20 min) — delvist færdig
- ✓ 33 KB egen CSS er live i child-temaet med farvevariabler og rettelsen af dobbeltdatoen.
- ☐ Annoncezoner med fast `min-height` og tydelig `ANNONCE`-mærkning findes ikke i den udsendte CSS. Lokal skrift og logo mangler også — headeren er ren tekst.
- ☐ PageSpeed Insights på mobil er ikke målt for forsiden og `/kaffekvaern/`.
- **Kontrol:** ☐ PageSpeed Insights på mobil viser grønne Core Web Vitals.

### 3. Udbyg de korteste guides (1–2 timer) — ikke startet
- ☐ Løft de 5–8 korteste guides til **800–1.200 ord** med bryggeforhold-tabel, fejlfindingstabel, FAQ-sektion og 3–5 interne links. Målte ordtal: cold brew 443, mokkakande 406, espresso 565, kaffekværn 657.
- ✓ Ingen udgivne sider indeholder `[[…]]`-pladsholdere (kontrolleret i alle 32 sider og indlæg).
- Guiderne ligger som flade indlæg. Udbyg dem på de eksisterende URL'er; flyt dem ikke ned under `/guides/`.
- **Kontrol:** ☐ Alle hovedguides er over 800 ord uden pladsholdere eller døde links.

### 4. CMP, Search Console & Command Center (30 min) — ikke verificeret
- ☐ Samtykkebanneret (Complianz eller Googles eget CMP) er ikke gennemklikket; TCF v2.2 og en tydelig »Afvis«-knap er ikke verificeret.
- ☐ Site Kit er aktiv på siderne, og `/sitemap_index.xml` svarer 200, men Search Console-bekræftelse og indsendelse kan ikke ses udefra.
- ☐ Applikationsadgangskode »Command Center« og de 29 søgeord mangler.
- **Kontrol:** ☐ Search Console viser indekserede sider uden fejl, og forbindelsestesten i Command Center er grøn.

### 5. Ansøg om AdSense & Affiliate (løbende) — ikke startet
- ☐ `ads.txt` i roden og ansøgning til Google AdSense. `/ads.txt` svarer 404 i dag.
- ☐ Ansøgning til de danske kaffeprogrammer via Partner-Ads og Adtraction.
- ☐ Godkendte links i ThirstyAffiliates som `/go/<navn>/` med `rel="sponsored nofollow"` og tydelig Reklamelink-mærkning. `/go/` svarer 404 i dag.

## Rollback

| Hvis | Gør |
| --- | --- |
| CSS bryder layoutet | Fjern indholdet fra Ekstra CSS / child-temaet og ryd cache |
| En opdateret side har fejl | Sæt tilbage til kladde eller gendan revision i WordPress |
| Et plugin vælter sitet | Deaktivér under Plugins eller omdøb plugin-mappen via Simplys filhåndtering |
