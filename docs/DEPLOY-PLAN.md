# Deployplan — brygguiden.dk (AdSense & Monetisering)

**Opdateret:** 30. november 2026 · **Roadmap:** [`ROADMAP.md`](ROADMAP.md)

Sitet har allerede over 20 danske guides og de fleste tillidssider live. Denne plan dækker de sidste tekniske og indholdsmæssige trin for at få **brygguiden.dk** godkendt i Google AdSense og klar til affiliate-omsætning.

## Adgang

| Vej | Status | Bemærkning |
| --- | --- | --- |
| ChatGPT med Novamira-connectoren | Virker | Primær MCP-vej |
| claude.ai-connector `https://brygguiden.dk/wp-json/mcp/novamira-oauth` | Klar til opsætning | Tilføjes i claude.ai → Indstillinger → Connectors |
| Novamira CLI (OAuth, enhedskode) | Virker | Brugt til udrulningen 30. nov. 2026 |
| Command Center (WordPress REST API) | Mangler app-kode | Kræver applikationsadgangskode under Brugere → Profil |

## Udrullet 30. november 2026

Backup før ændringerne: database-dump `/var/www/brygguiden.dk/backup-2026-11-30-pre-roadmap.sql` (uden for webroden) og `wp-content/themes/kaffeguiden/backup/functions-20261130.php` + `style-20261130.css`.

| Trin | Resultat |
| --- | --- |
| 1. Tillid, brand og E-E-A-T | Færdig: Kontakt-side (576 ord) + footer-link, »© Brygguiden«, logo, én dato, forfatterboks, `/author/redaktionen/` |
| 2. Design & CLS-sikring | Færdig: komponent- og annonce-CSS i child-temaet ([`assets/child-theme/`](../assets/child-theme/)) + ydelsespakke (se nedenfor) |
| 3. Udbyg de korteste guides | Færdig: 18 genudskrivninger live (802–873 ord). Links til upublicerede sider vises som tekst, til målsiden udgives |
| Nye sider (6.2/6.3) | Færdig: 11 artikler (ID 341–351) udgivet efter ejerens ja; alle 44 sitemap-URL'er svarer 200 |
| 4. CMP, Search Console | Mangler: Complianz-guide/TCF, sitemap i Search Console |
| 5. AdSense & affiliate | Mangler: AdSense-konto i Site Kit er ikke sat op, så `ads.txt` kan ikke udfyldes endnu |

### Ydelsespakke (30. nov. 2026)

Backup: `themes/kaffeguiden/backup/functions-20261130-pre-ydelse.php` og `/var/www/brygguiden.dk/htaccess-20261130-pre-ydelse.bak`.

| Ændring | Hvor |
| --- | --- |
| Site Kit-modulet »Sign in with Google« slået fra (blokerede 1,2–1,7 s) | Site Kit-moduler |
| Emoji-scripts og jQuery Migrate fjernet; jQuery, ThirstyAffiliates og menu-JS indlæses med `defer` | `functions.php` afsnit 14 |
| TranslatePress-sprogskifterens CSS/JS fjernet (sitet har kun dansk) | `functions.php` afsnit 14 |
| Logo uden lazy-load, `fetchpriority="high"`, `width`/`height`; logobredde 300 px | `functions.php` + GeneratePress |
| Browsercache 1 år for CSS/JS/billeder (før 10 min) | `.htaccess`, blok »Brygguiden browsercache« |
| Linkfarve `#9a5428` (5,7:1, før 4,0:1) og læsbart aktivt menupunkt | Ekstra CSS + GeneratePress-farver |
| Rank Math: ubrugte moduler (WooCommerce, BuddyPress, bbPress, ACF, Web Stories) slået fra; standard-delingsbillede 1200×630 og organisationslogo | Rank Math |
| Maks. 10 revisioner pr. indlæg; udløbne transients ryddet | `functions.php` / database |

Lighthouse 12 mobil (lab): forside 41 → 97, LCP 5,5 → 1,7 s; artikler 76 → 95–99, CLS 0,18 → 0.

Bemærk: Redirection-pluginets databasetabeller findes ikke (opsætningsguiden er ikke kørt); 301 for forfatter-URL'en ligger derfor i child-temaets `functions.php`.

## Trin mod AdSense-godkendelse

### 1. Tillid, brand og E-E-A-T (30 min) — først
- Opret en dedikeret **Kontakt**-side (`/kontakt/`) med e-mailadresse eller WPForms-kontaktformular, og tilføj link i footeren ved siden af *Om*, *Sådan tester vi*, *Affiliate* og *Privatliv og cookies*.
- Ret alle forekomster af »Kaffeguiden« til **Brygguiden** i WordPress-indstillinger, logo, sidetitler, menu og footer.
- Skift forfatternavn fra `Humle91` til **Brygguiden Redaktionen** (eller rigtigt navn) og tilføj en kort forfatterboks.
- Ret dobbelt dato-visning i temaet, så der kun vises ét tydeligt format (f.eks. `Opdateret: 29. november 2026`).
- **Kontrol:** Footeren har alle 5 tillidslinks, og en tilfældig guide viser korrekt forfatter, én dato og brandnavnet *Brygguiden*.

### 2. Design & CLS-sikring (20 min)
- Indsæt `assets/brygguiden-adsense.css` i GeneratePress child-temaet (eller Tilpas → Ekstra CSS).
- Tjek at annoncezoner har fast `min-height` og tydelig `ANNONCE`-mærkning, så CLS forbliver under 0,1.
- **Kontrol:** PageSpeed Insights på mobil for forsiden og `/kaffekvaern/` viser grønne Core Web Vitals.

### 3. Udbyg de korteste guides (1–2 timer)
- Løft de 5–8 korteste guides (bl.a. `/mokkakande/` på ca. 350–400 ord) til **800–1.200 ord** med bryggeforhold-tabel, fejlfindingstabel, FAQ-sektion og 3–5 interne links.
- Sørg for, at ingen udgivne sider indeholder `[[…]]`-pladsholdere.
- **Kontrol:** Alle hovedguides er over 800 ord uden pladsholdere eller døde links.

### 4. CMP, Search Console & Command Center (30 min)
- Verificér at samtykkebanneret (Complianz eller Googles eget CMP) er TCF v2.2-kompatibelt med tydelig »Afvis«-knap.
- Bekræft `brygguiden.dk` i Google Search Console via Site Kit og indsend `sitemap_index.xml`.
- Opret applikationsadgangskode »Command Center«, forbind sitet under *Moduler → Forbindelser*, og indlæs de 29 søgeord.
- **Kontrol:** Search Console viser indekserede sider uden fejl, og forbindelsestesten i Command Center er grøn.

### 5. Ansøg om AdSense & Affiliate (løbende)
- Indsend `brygguiden.dk` til Google AdSense og læg `ads.txt` i roden.
- Ansøg om relevante danske kaffeprogrammer via Partner-Ads og Adtraction.
- Opret godkendte links i ThirstyAffiliates som `/go/<navn>/` med `rel="sponsored nofollow"` og tydelig Reklamelink-mærkning.

## Rollback

| Hvis | Gør |
| --- | --- |
| CSS bryder layoutet | Fjern indholdet fra Ekstra CSS / child-temaet og ryd cache |
| En opdateret side har fejl | Sæt tilbage til kladde eller gendan revision i WordPress |
| Et plugin vælter sitet | Deaktivér under Plugins eller omdøb plugin-mappen via Simplys filhåndtering |
