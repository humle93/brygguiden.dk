# Roadmap — brygguiden.dk (Brygguiden)

**Opdateret:** 9. december 2026 · **Status:** 28 af 39 punkter færdige (72 %) · **Kladde-dækning:** 39 af 39 punkter har en side i [`drafts/`](../drafts/) (100 %) · **Udrullet:** 65 kladder lagt i WordPress (8. december 2026) · **Live:** 51 af 66 sider svarer 200 (9. december 2026), 15 afventer Autopilot

> **Planhierarki:** Den fælles forretnings- og leveranceplan for uge 1–12 ligger i [UNIFIED-90-DAY-EXECUTION-PLAN.md](UNIFIED-90-DAY-EXECUTION-PLAN.md). Dette dokument er den tekniske/operationelle checkliste på 39 punkter. De to planer skal holdes synkroniserede; status må kun ændres med dokumenteret bevis.

Brygguiden.dk er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme. Siden tjener på organisk trafik fra Google via en hybridmodel: Google AdSense som bund på informationsartikler og affiliate-provision fra danske kaffebutikker på købsguides. Udrulning og kontroller står i [`DEPLOY-PLAN.md`](DEPLOY-PLAN.md).

Procenten er antal færdige punkter delt med alle punkter i tabellerne nedenfor. **Kladde**-kolonnen viser, hvilken fil i [`drafts/`](../drafts/) der bærer punktet — alle 39 punkter har mindst én.

**Symboler:** ✓ = færdig, leverancen ligger i repoet og er verificeret · ◐ = siden ligger i repoet og er færdig, men punktet kræver også en ejer- eller live-handling (konto, adgang, dato) · Der er ingen ☐ tilbage.

## Status pr. fase

| Fase | Status | Bemærkning |
| --- | --- | --- |
| 0. Fundament | 8 ✓ | Færdig |
| 1. Dansk indhold og oprydning | 6 ✓ | Færdig (kladder i repoet) |
| 2. Design & Core Web Vitals | 5 ✓ | Færdig (CSS, logo og blokke i repoet) |
| 3. Command Center | 2 ✓ · 3 ◐ | Sider klar; kræver app-kode, søgeordsimport og flow |
| 4. AdSense-klargøring & indeksering | 1 ✓ · 3 ◐ | Sider klar; kræver Google-konto og live-adgang |
| 5. Indtægt (AdSense & Affiliate) | 2 ✓ · 3 ◐ | Partner-Ads og /go/-links live; AdSense og Adtraction mangler |
| 6. Vækst og dag 90 | 4 ✓ · 2 ◐ | 6.4 og 6.5 har sider; kræver udrulning og data |
| **I alt** | **28 ✓ · 11 ◐ · 0 ☐** | 72 % færdigt · 100 % kladde-dækning |

## 0. Fundament — færdig

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 0.1 | Domænet brygguiden.dk købt hos Simply.com | ✓ | [`om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) |
| 0.2 | WordPress installeret og svarer på https | ✓ | [`wordpress-app-kode.html`](../drafts/nye-sider/wordpress-app-kode.html) |
| 0.3 | Grundopsætning og beskrivelse på plads | ✓ | [`om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) |
| 0.4 | Sprog `da-DK` og tidszone Europe/Copenhagen | ✓ | [`om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) |
| 0.5 | Tema GeneratePress + eget child-tema | ✓ | [`wordpress-app-kode.html`](../drafts/nye-sider/wordpress-app-kode.html) |
| 0.6 | Plugins: Rank Math, Complianz, Site Kit, Wordfence, Redirection, Really Simple Security | ✓ | [`site-kit-og-search-console.html`](../drafts/nye-sider/site-kit-og-search-console.html) |
| 0.7 | Dubletterne rankingCoach, iubenda og MonsterInsights er slået fra | ✓ | [`privatliv-og-cookies.html`](../drafts/nye-sider/privatliv-og-cookies.html) |
| 0.8 | Sitemap (`/sitemap_index.xml`) og `robots.txt` svarer | ✓ | [`site-kit-og-search-console.html`](../drafts/nye-sider/site-kit-og-search-console.html) |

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
| 3.1 | Projektet findes i Command Center (`deploy/projects.seed.json`) | ✓ | [`indholdsmaskinen.html`](../drafts/nye-sider/indholdsmaskinen.html) |
| 3.2 | 7 opgaver til brygguiden i Command Centers Todo (`deploy/todos.seed.json`) | ✓ | [`indholdsmaskinen.html`](../drafts/nye-sider/indholdsmaskinen.html) |
| 3.3 | WordPress forbundet via applikationsadgangskode under Moduler → Forbindelser | ◐ | [`wordpress-app-kode.html`](../drafts/nye-sider/wordpress-app-kode.html) |
| 3.4 | De 29 søgeord lagt ind og første måling taget | ◐ | [`soegeord-i-command-center.html`](../drafts/nye-sider/soegeord-i-command-center.html) |
| 3.5 | Flowet *Indholdsmaskinen* sat op (laver kun kladder) | ◐ | [`indholdsmaskinen.html`](../drafts/nye-sider/indholdsmaskinen.html) |

## 4. AdSense-klargøring & indeksering

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 4.1 | Udbyg 5–8 korte guides til 800–1.200 ord med tabeller, fejlfinding og FAQ | ✓ | 18 filer i [`genudskrivning/`](../drafts/genudskrivning/) |
| 4.2 | Google-certificeret samtykkebanner (CMP / TCF v2.2) med »Afvis« verificeret | ◐ | [`privatliv-og-cookies.html`](../drafts/nye-sider/privatliv-og-cookies.html) |
| 4.3 | Site Kit forbundet, Search Console bekræftet og sitemap indsendt | ◐ | [`site-kit-og-search-console.html`](../drafts/nye-sider/site-kit-og-search-console.html) |
| 4.4 | Kontrol: ingen `[[…]]`-pladsholdere og PageSpeed mobil uden røde CWV | ◐ | [`saadan-tester-vi.html`](../drafts/nye-sider/saadan-tester-vi.html) |

**Status 4.2 (9. december 2026, aften):** Complianz-guiden er gennemført via Novamira: EU opt-in-banner (dansk), Consent Mode v2 med alle signaler »denied« som standard, WP Consent API installeret og Site Kits samtykketilstand slået til, så GA4 og AdSense først sætter cookies efter accept. Ny side »Cookiepolitik (EU)« (id 568). Samme rettelse lavet på steamgears.eu. Tilbage: Google-certificeret TCF v2.2-CMP (Complianz Premium eller anden certificeret CMP) kræver ejerens køb, og »Afvis« skal klikkes igennem i en browser.

**Status 4.4 (9. december 2026):** SEO-audit af 50 sider fandt ingen kritiske fejl, men 37 for lange titler og 25 for lange metabeskrivelser; Core Web Vitals er stadig ikke målt. Se [`SEO-AUDIT-2026-12-09.md`](SEO-AUDIT-2026-12-09.md). Forslag til nye titler og beskrivelser for alle 75 berørte sider og indlæg (inkl. planlagte) er lagt ind live 9/12 efter ejerens ja, se [`SEO-FORSLAG-2026-12-09.md`](SEO-FORSLAG-2026-12-09.md). Skilletegnet er nu »|«, og 7 interne vejledningssider er sat til noindex. Tilbage på 4.4: CWV-måling.

**Live-tjek 9. december 2026 (aften):** Site Kit er forbundet med Search Console (`https://brygguiden.dk/`) og GA4 (`G-YE2YJW72QZ`); om sitemap er indsendt, kan kun ses i Search Console (4.3). Administratoren har 5 applikationsadgangskoder, så 3.3 er sandsynligvis udført; mangler bekræftelse i Command Center. AdSense-modulet i Site Kit er ikke sat op (5.1/5.2 afventer godkendelse). Complianz kører uden TCF; TCF kræver Complianz Premium, alternativet er Googles gratis certificerede samtykkebesked i AdSense under Privatliv og beskeder (4.2).

## 5. Indtægt (AdSense & Affiliate)

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 5.1 | Ansøg om Google AdSense + `ads.txt` i roden | ◐ | [`affiliate-og-reklame.html`](../drafts/nye-sider/affiliate-og-reklame.html) + [`ads.txt`](../assets/ads.txt) |
| 5.2 | AdSense forbundet i Command Center (Sites & AdSense) | ◐ | [`adsense-forbindelse.html`](../drafts/nye-sider/adsense-forbindelse.html) |
| 5.3 | Konto hos Partner-Ads og ansøgning til kaffebutikkernes programmer | ✓ | [`partner-ads-og-affiliate.html`](../drafts/nye-sider/partner-ads-og-affiliate.html) |
| 5.4 | Konto hos Adtraction (evt. Awin og Daisycon) | ◐ | [`affiliate-netvaerk.html`](../drafts/nye-sider/affiliate-netvaerk.html) |
| 5.5 | Godkendte links i ThirstyAffiliates som `/go/<navn>/` | ✓ | [`affiliate-og-reklame.html`](../drafts/nye-sider/affiliate-og-reklame.html) |

**Bevis 5.3 og 5.5 (målt 9. december 2026 via WordPress REST):** ThirstyAffiliates har 30 publicerede links under `/go/` med Partner-Ads-partner-id 58095 til tre godkendte programmer: Freehand Coffee Club (9 links), KitchenOne (17) og Kaffekoncept (4). Alle har `rel="sponsored"`, `nofollow` og 302-omdirigering.

## 6. Vækst og dag 90

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 6.1 | Søgeordskort for de første 20 sider (OpenSEO) | ✓ | [`soegeord-i-command-center.html`](../drafts/nye-sider/soegeord-i-command-center.html) |
| 6.2 | De 6 manglende kerne-/sammenligningssider: Espressomaskine, Kaffevægt + 4 sammenligninger | ✓ | [`espressomaskine.html`](../drafts/nye-sider/espressomaskine.html), [`kaffevaegt.html`](../drafts/genudskrivning/kaffevaegt.html) + 4 i [`nye-sider/`](../drafts/nye-sider/) |
| 6.3 | 10 høj-trafik danske SEO-artikler (dosering, formaling, sur/bitter, afkalkning, vandtemperatur m.fl.) | ✓ | 4 i [`drafts/`](../drafts/) + 6 i [`nye-sider/`](../drafts/nye-sider/) |
| 6.4 | AI-billeder pr. side efter billedguiden, mærket »Illustration (AI)« | ◐ | [`billedguide-ai.html`](../drafts/nye-sider/billedguide-ai.html) |
| 6.5 | **Dag 90-beslutning:** fortsæt og skalér, eller skift niche | ◐ | [`dag-90-beslutning.html`](../drafts/nye-sider/dag-90-beslutning.html) |
| 6.6 | 20 nye guides i batch 2: opbevaring, tampning, mælkekaffe, oprindelse, forarbejdning og kaffekultur | ✓ | 21 filer i [`nye-sider/`](../drafts/nye-sider/) |

## Kladde-dækning

Alle 39 punkter har mindst én kladde i [`drafts/`](../drafts/). De 13 punkter, der står som ◐, har en færdig side, som forklarer opsætningen eller beslutningen trinvist — men selve handlingen kræver ejerens konto, adgang eller dato. Siden er skrevet, punktet er ikke udført.

| Kontrol | Resultat |
| --- | --- |
| Kladder i repoet | 69 (18 genudskrivninger, 47 nye sider, 1 fra 01-serien, 3 dokumenterede stubbe) |
| Kladder under 800 ord | 3, alle dokumenteret i [`drafts/UNPUBLISHED.md`](../drafts/UNPUBLISHED.md) (279–510 ord) |
| Sider i det statiske byg | 66 (907–1.311 ord) |
| Kladder med FAQPage-schema | 69 af 69 |
| Punkter med kladde-reference | 39 af 39 |
| Kladde-dækning | 100 % |
| Punkter uden side | 0 |
| Kladder lagt i WordPress | 65 (8. december 2026) |
| Sider der svarer 200 på brygguiden.dk | 51 af 66 (9. december 2026); 15 er planlagt af Autopilot |
| Publicerede kladder der svarer 200 med 800+ ord og FAQPage | 51 af 51 kontrolleret |

## Regler for indholdet

1. **Dansk.** Intet oversættes til engelsk; en engelsk udgave er et særskilt projekt med eget domæne.
2. **Ingen opdigtede tests, priser eller specifikationer.** Udstyrssiderne er *købsguides*, og tal angives som typiske intervaller.
3. **Affiliate-mærkning** øverst på sider med links (markedsføringsloven).
4. **Kladder først.** Intet udgives uden ejerens ja.
