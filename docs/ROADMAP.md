# Roadmap — brygguiden.dk (Brygguiden)

**Opdateret:** 10. december 2026 · **Status:** 26 af 39 punkter færdige (67 %) · **Kladde-dækning:** 39 af 39 punkter har en side i [`drafts/`](../drafts/) eller [`docs/drift/`](drift/) (100 %) · **Udrullet:** 65 kladder lagt i WordPress (8. december 2026) · **Live:** 51 af 66 sider svarer 200 (9. december 2026), 15 afventer Autopilot

> **Planhierarki:** Den fælles forretnings- og leveranceplan for uge 1–12 ligger i [UNIFIED-90-DAY-EXECUTION-PLAN.md](UNIFIED-90-DAY-EXECUTION-PLAN.md). Dette dokument er den tekniske/operationelle checkliste på 39 punkter. De to planer skal holdes synkroniserede; status må kun ændres med dokumenteret bevis.

Brygguiden.dk er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme. Siden tjener på organisk trafik fra Google via en hybridmodel: Google AdSense som bund på informationsartikler og affiliate-provision fra danske kaffebutikker på købsguides. Udrulning og kontroller står i [`DEPLOY-PLAN.md`](DEPLOY-PLAN.md).

Procenten er antal færdige punkter delt med alle punkter i tabellerne nedenfor. **Kladde**-kolonnen viser, hvilken fil i [`drafts/`](../drafts/) eller [`docs/drift/`](drift/) der bærer punktet — alle 39 punkter har mindst én.

**Symboler:** ✓ = færdig, leverancen ligger i repoet og er verificeret · ◐ = siden ligger i repoet og er færdig, men punktet kræver også en ejer- eller live-handling (konto, adgang, dato) · Der er ingen ☐ tilbage.

## Status pr. fase

| Fase | Status | Bemærkning |
| --- | --- | --- |
| 0. Fundament | 8 ✓ | Færdig |
| 1. Dansk indhold og oprydning | 6 ✓ | Færdig (kladder i repoet) |
| 2. Design & Core Web Vitals | 5 ✓ | Færdig (CSS, logo og blokke i repoet) |
| 3. Command Center | 2 ✓ · 3 ◐ | Driftsguides klar i `docs/drift/`; kræver app-kode, søgeordsimport og flow |
| 4. AdSense-klargøring & indeksering | 1 ✓ · 3 ◐ | Sider klar; kræver Google-konto og live-adgang |
| 5. Indtægt (AdSense & Affiliate) | 0 ✓ · 5 ◐ | Alle fem har sider; kræver konti og ansøgninger |
| 6. Vækst og dag 90 | 4 ✓ · 2 ◐ | 6.4 og 6.5 har driftsguides i `docs/drift/`; kræver udrulning og data |
| **I alt** | **26 ✓ · 13 ◐ · 0 ☐** | 67 % færdigt · 100 % kladde-dækning |

## 0. Fundament — færdig

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 0.1 | Domænet brygguiden.dk købt hos Simply.com | ✓ | [`om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) |
| 0.2 | WordPress installeret og svarer på https | ✓ | [`wordpress-app-kode.html`](drift/wordpress-app-kode.html) |
| 0.3 | Grundopsætning og beskrivelse på plads | ✓ | [`om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) |
| 0.4 | Sprog `da-DK` og tidszone Europe/Copenhagen | ✓ | [`om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) |
| 0.5 | Tema GeneratePress + eget child-tema | ✓ | [`wordpress-app-kode.html`](drift/wordpress-app-kode.html) |
| 0.6 | Plugins: Rank Math, Complianz, Site Kit, Wordfence, Redirection, Really Simple Security | ✓ | [`site-kit-og-search-console.html`](drift/site-kit-og-search-console.html) |
| 0.7 | Dubletterne rankingCoach, iubenda og MonsterInsights er slået fra | ✓ | [`privatliv-og-cookies.html`](../drafts/nye-sider/privatliv-og-cookies.html) |
| 0.8 | Sitemap (`/sitemap_index.xml`) og `robots.txt` svarer | ✓ | [`site-kit-og-search-console.html`](drift/site-kit-og-search-console.html) |

## 1. Dansk indhold og oprydning — færdig

Sitet har over 20 danske guides og de vigtigste tillidssider live. Tillidssiderne er også skrevet som kladder, så de kan udrulles og rettes uden at gå via WordPress-editoren.

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 1.1 | Engelsk skabelonindhold erstattet med dansk indhold | ✓ | [`om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) |
| 1.2 | Over 20 danske guides og købsguides udgivet | ✓ | [`guides-oversigt.html`](../drafts/nye-sider/guides-oversigt.html) |
| 1.3 | Tillidssider: Om, Sådan tester vi, Affiliate, Privatliv og cookies i footer | ✓ | [`saadan-tester-vi.html`](../drafts/nye-sider/saadan-tester-vi.html) |
| 1.4 | Dedikeret »Kontakt«-side (`/kontakt/`) med e-mail/formular + link i footer | ✓ | [`kontakt.html`](../drafts/nye-sider/kontakt.html) |
| 1.5 | Ensret brandnavn fra »Kaffeguiden« til »Brygguiden« i logo, titler, menu og footer | ✓ | [`om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) + [`brygguiden_fix.py`](../tools/brygguiden_fix.py) |
| 1.6 | Skift forfatter fra »Humle91« til »Brygguiden Redaktionen« + ret dobbelt datoformat | ✓ | [`om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) + [`brygguiden-child-functions.php`](../assets/brygguiden-child-functions.php) |

## 2. Design & Core Web Vitals — færdig

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 2.1 | GeneratePress og child-tema installeret | ✓ | [`brygguiden-adsense.css`](../assets/brygguiden-adsense.css) |
| 2.2 | Dansk sprog på hele sitet (`html lang="da-DK"`) | ✓ | [`om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) |
| 2.3 | AdSense-optimeret CSS med faste annoncehøjder (CLS < 0,1) skrevet | ✓ | [`brygguiden-adsense.css`](../assets/brygguiden-adsense.css) |
| 2.4 | CSS rullet ud i child-temaet + lokal skrift og Brygguiden-logo | ✓ | [`brygguiden-logo.svg`](../assets/brygguiden-logo.svg) + CSS |
| 2.5 | Genbrugelige blokke: affiliate-linje, produktboks, »Du skal bruge«-boks, FAQ | ✓ | [`reusable-blocks.html`](../drafts/reusable-blocks.html) + [`guides-oversigt.html`](../drafts/nye-sider/guides-oversigt.html) |

## 3. Command Center

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 3.1 | Projektet findes i Command Center (`deploy/projects.seed.json`) | ✓ | [`indholdsmaskinen.html`](drift/indholdsmaskinen.html) |
| 3.2 | 7 opgaver til brygguiden i Command Centers Todo (`deploy/todos.seed.json`) | ✓ | [`indholdsmaskinen.html`](drift/indholdsmaskinen.html) |
| 3.3 | WordPress forbundet via applikationsadgangskode under Moduler → Forbindelser | ◐ | [`wordpress-app-kode.html`](drift/wordpress-app-kode.html) |
| 3.4 | De 29 søgeord lagt ind og første måling taget (21 af 29 i det kørende Command Center; første måling udestår) | ◐ | [`soegeord-i-command-center.html`](drift/soegeord-i-command-center.html) + [`keywords-29.json`](../deploy/keywords-29.json) |
| 3.5 | Flowet *Indholdsmaskinen* sat op (laver kun kladder) | ◐ | [`indholdsmaskinen.html`](drift/indholdsmaskinen.html) |

## Command Center · liveimport 15. december 2026

- **03.3:** Produktions-Command Center `7.118.0` svarede HTTP 200 på health-check. Brygguidens gemte WordPress-forbindelse returnerede HTTP 401 ved godkendt identitetsopslag. I samme kontrol bestod SteamGears og PhotonSleep med HTTP 200, og Warpstorm havde ingen WordPress-adgang i Command Center.
- **03.4:** Alle 29 mål-URL'er blev afprøvet. 24 svarede HTTP 200 og stod i det aktive sitemap. 21 havde også selvrefererende canonical og det tildelte søgeord i titel eller brødtekst efter normalisering af tegnsætning. De 21 blev importeret til Brygguidens rangsporing under Sites. SQLite-backuppen bestod `quick_check`. Genlæsning viste 28 rækker inklusive de 7 eksisterende. De 21 nye målinger står tomme. Search Console har ingen aktiv forbindelse eller gemt egenskab for Brygguiden. SerpAPI er ikke konfigureret.
- **03.5:** Brug en fungerende WordPress-applikationsadgangskode til kladdeprøven. De eksisterende lokale Command Center-kladder har ingen dokumenteret WordPress-leverance.

| Udskudt fra import | Årsag |
| --- | --- |
| Arabica vs robusta, afkalkning af kaffemaskine, kaffens formaling, hvorfor smager kaffe sur eller bitter, kaffeabonnement sammenligner | De fem planlagte URL'er svarer HTTP 404 og mangler i sitemap. |
| Rens kaffekværn, udstyrs finder kaffe, kaffe beregner | URL'erne svarer HTTP 200 og står i sitemap. Den eksakte søgefrase blev ikke fundet i titel eller brødtekst efter normalisering af tegnsætning. |

## 4. AdSense-klargøring & indeksering

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 4.1 | Udbyg 5–8 korte guides til 800–1.200 ord med tabeller, fejlfinding og FAQ | ✓ | 18 filer i [`genudskrivning/`](../drafts/genudskrivning/) |
| 4.2 | Google-certificeret samtykkebanner (CMP / TCF v2.2) med »Afvis« verificeret | ◐ | [`privatliv-og-cookies.html`](../drafts/nye-sider/privatliv-og-cookies.html) |
| 4.3 | Site Kit forbundet, Search Console bekræftet og sitemap indsendt | ◐ | [`site-kit-og-search-console.html`](drift/site-kit-og-search-console.html) |
| 4.4 | Kontrol: ingen `[[…]]`-pladsholdere og PageSpeed mobil uden røde CWV | ◐ | [`saadan-tester-vi.html`](../drafts/nye-sider/saadan-tester-vi.html) |

## Søgesynlighed og livekontrol · 15. december 2026

Domænesøgninger med `site:brygguiden.dk` og domænenavn viste ingen sider fra Brygguiden. Status pr. URL afklares med [URL Inspection i Google Search Console](https://support.google.com/webmasters/answer/12482179).

- **Fase 2 · Plan 02-02.** Alle 63 SVG-filer svarede HTTP 200 med `image/svg+xml` på den planlagte WordPress-sti. Det lokale seed bestod for 29 af 29 søgeord. Den efterfølgende livekontrol bekræftede import af 21 søgeord. Kladdeparitet, W3TC og kladdetesten udestår. [Liveimport og afvigelser](#command-center--liveimport-15-december-2026).
- **Fase 3 · Plan 03-01.** [robots.txt](https://brygguiden.dk/robots.txt) annoncerer [sitemap_index.xml](https://brygguiden.dk/sitemap_index.xml). Begge XML-undersitemaps svarede HTTP 200 og listede i alt 91 URL'er (75 indlæg og 16 sider). Alle 91 endte på HTTP 200 uden `noindex`. 90 havde en selvrefererende canonical. `/om-kaffeguiden/` viderestiller til `/om-brygguiden/`.
- **Næste kontrol.** Afstem den gamle URL med WordPress og få sitemappet til kun at liste destinations-URL'en. Bevar viderestillingen for eksisterende links. Bekræft indsendelse af sitemap og inspicér forsiden samt [guiden om ristedato](https://brygguiden.dk/ristedato-kaffe/) i Search Console.

## 5. Indtægt (AdSense & Affiliate)

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 5.1 | Ansøg om Google AdSense + `ads.txt` i roden | ◐ | [`affiliate-og-reklame.html`](../drafts/nye-sider/affiliate-og-reklame.html) + [`ads.txt`](../assets/ads.txt) |
| 5.2 | AdSense forbundet i Command Center (Sites & AdSense) | ◐ | [`adsense-forbindelse.html`](drift/adsense-forbindelse.html) |
| 5.3 | Konto hos Partner-Ads og ansøgning til kaffebutikkernes programmer | ◐ | [`partner-ads-og-affiliate.html`](drift/partner-ads-og-affiliate.html) |
| 5.4 | Konto hos Adtraction (evt. Awin og Daisycon) | ◐ | [`affiliate-netvaerk.html`](drift/affiliate-netvaerk.html) |
| 5.5 | Godkendte links i ThirstyAffiliates som `/go/<navn>/` | ◐ | [`affiliate-og-reklame.html`](../drafts/nye-sider/affiliate-og-reklame.html) |

## 6. Vækst og dag 90

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 6.1 | Søgeordskort for de første 20 sider (OpenSEO) | ✓ | [`soegeord-i-command-center.html`](drift/soegeord-i-command-center.html) |
| 6.2 | De 6 manglende kerne-/sammenligningssider: Espressomaskine, Kaffevægt + 4 sammenligninger | ✓ | [`espressomaskine.html`](../drafts/nye-sider/espressomaskine.html), [`kaffevaegt.html`](../drafts/genudskrivning/kaffevaegt.html) + 4 i [`nye-sider/`](../drafts/nye-sider/) |
| 6.3 | 10 høj-trafik danske SEO-artikler (dosering, formaling, sur/bitter, afkalkning, vandtemperatur m.fl.) | ✓ | 4 i [`drafts/`](../drafts/) + 6 i [`nye-sider/`](../drafts/nye-sider/) |
| 6.4 | Genbrug af eksisterende AI-billeder efter billedguiden, mærket »Illustration (AI)«; verificeret Pinterest-kømatch | ◐ | [`billedguide-ai.html`](drift/billedguide-ai.html) |
| 6.5 | **Dag 90-beslutning:** fortsæt og skalér, eller skift niche | ◐ | [`dag-90-beslutning.html`](drift/dag-90-beslutning.html) |
| 6.6 | 20 nye guides i batch 2: opbevaring, tampning, mælkekaffe, oprindelse, forarbejdning og kaffekultur | ✓ | 21 filer i [`nye-sider/`](../drafts/nye-sider/) |

### Historiske driftsobservationer (2.–9. december 2026)

Se [samlet afstemning af PR #4, #7, #8 og #13](GSD-EVIDENCE-2026-12-13.md). Affiliate-, samtykke-, GSC- og SEO-observationer er bevaret med dato og kilde; de er ikke ny live-verifikation. Kontrollér begge abonnementsslugs og rapporterede planlagte indlæg før eventuel liveændring. Checklistemarkeringerne er uændrede.

## Kladde-dækning

Alle 39 punkter har mindst én reference i [`drafts/`](../drafts/) eller [`docs/drift/`](drift/). De 13 punkter, der står som ◐, har en færdig side eller driftsguide, som forklarer opsætningen eller beslutningen trinvist — men selve handlingen kræver ejerens konto, adgang eller dato. Siden er skrevet, punktet er ikke udført.

| Kontrol | Resultat |
| --- | --- |
| Forbrugerkladder i repoet | 63 (18 genudskrivninger, 41 nye sider inkl. 3 interaktive værktøjer, 4 fra `01`–`04`-serien) |
| Interne drifts-/SOP-guides i `docs/drift/` | 9 (flyttet ud af `drafts/nye-sider/` som AdSense-beskyttelse) |
| Kladder under 800 ord | 0 (alle tidligere stubbe i `02`–`04` er udbygget til 1.022–1.066 ord) |
| Sider i det statiske byg | 63 (829–1.125 ord uden `<script>`) |
| Kladder med FAQPage-schema | 63 af 63 |
| Punkter med kladde-reference | 39 af 39 |
| Kladde-dækning | 100 % |
| Punkter uden side | 0 |
| Kladder lagt i WordPress | 65 (8. december 2026; de 3 interaktive værktøjer fra 10. dec. afventer fortsat udrulning) |
| Command Center søgeordseksport | 29/29 unikke søgeord i [`deploy/keywords-29.json`](../deploy/keywords-29.json) via [`tools/cc_seed_export.py`](../tools/cc_seed_export.py) (1:1 mod byggede slugs, `publish_policy: "draft"`, 0 kannibalisering; live CC-import afventer) |
| Verifikation og unit tests | `tools/verify.py` 7/7 (inkl. 31/31 unit tests i `tools/tests/` og `php -l`) |
| Sider der svarer 200 på brygguiden.dk | 51 af 66 (9. december 2026); 15 er planlagt af Autopilot |
| Publicerede kladder der svarer 200 med 800+ ord og FAQPage | 51 af 51 kontrolleret |

## GSD-faser

Punkterne ovenfor er ordnet i eksekveringsfaser med afhængigheder, ejer-/agent-handling og målte blokeringer i [`.planning/ROADMAP.md`](../.planning/ROADMAP.md). Den fil ejer ingen egne punkter; fremdriften pr. fase beregnes ud fra markeringerne her med `python3 tools/roadmap_status.py --gsd`.

## Regler for indholdet

1. **Dansk.** Intet oversættes til engelsk; en engelsk udgave er et særskilt projekt med eget domæne.
2. **Ingen opdigtede tests, priser eller specifikationer.** Udstyrssiderne er *købsguides*, og tal angives som typiske intervaller.
3. **Affiliate-mærkning** øverst på sider med links (markedsføringsloven).
4. **Kladder først.** Intet udgives uden ejerens ja.
