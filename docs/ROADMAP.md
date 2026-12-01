# Roadmap — brygguiden.dk (Brygguiden)

**Opdateret:** 1. december 2026 · **Status:** 26 af 39 punkter færdige (67 %) · **Klar til udrulning:** 5 punkter → 31 af 39 (79 %) når de er live · **Næste:** rul kladderne ud med `tools/brygguiden_push.py`

> **Planhierarki:** Den fælles forretnings- og leveranceplan for uge 1–12 ligger i [UNIFIED-90-DAY-EXECUTION-PLAN.md](UNIFIED-90-DAY-EXECUTION-PLAN.md). Dette dokument er den tekniske/operationelle checkliste på 39 punkter. De to planer skal holdes synkroniserede; status må kun ændres med dokumenteret bevis.

Brygguiden.dk er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme. Siden tjener på organisk trafik fra Google via en hybridmodel: Google AdSense som bund på informationsartikler og affiliate-provision fra danske kaffebutikker på købsguides. Udrulning og kontroller står i [`DEPLOY-PLAN.md`](DEPLOY-PLAN.md).

Procenten er antal færdige punkter delt med alle punkter i tabellerne nedenfor. **Kladde**-kolonnen viser, hvilken fil i [`drafts/`](../drafts/) der bærer punktet — hvert indholdspunkt har mindst én.

**Symboler:** ✓ = færdig, leverancen ligger i repoet og er verificeret · ◐ = siden ligger i repoet, men punktet kræver også live-adgang · ☐ = ejerhandling uden for repoet, som ingen kladde kan dække.

## Status pr. fase

| Fase | Færdig | Status |
| --- | --- | --- |
| 0. Fundament | 8 af 8 | Færdig |
| 1. Dansk indhold og oprydning | 6 af 6 | Færdig (kladder i repoet) |
| 2. Design & Core Web Vitals | 5 af 5 | Færdig (CSS, logo og blokke i repoet) |
| 3. Command Center | 2 af 5 | ☐ Kræver applikationsadgangskode |
| 4. AdSense-klargøring & indeksering | 1 af 4 | ◐ 4.2 og 4.4 kræver live-adgang; 4.3 ejer |
| 5. Indtægt (AdSense & Affiliate) | 0 af 5 | ☐ Ejer: konti og ansøgninger |
| 6. Vækst og dag 90 | 4 af 6 | ◐ 6.4 kræver udrulning; 6.5 kræver dag 90 |
| **I alt** | **26 af 39 (67 %)** | 5 ◐ klar → 79 % når udrullet |

## 0. Fundament — færdig

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 0.1 | Domænet brygguiden.dk købt hos Simply.com | ✓ | — |
| 0.2 | WordPress installeret og svarer på https | ✓ | — |
| 0.3 | Grundopsætning og beskrivelse på plads | ✓ | — |
| 0.4 | Sprog `da-DK` og tidszone Europe/Copenhagen | ✓ | — |
| 0.5 | Tema GeneratePress + eget child-tema | ✓ | — |
| 0.6 | Plugins: Rank Math, Complianz, Site Kit, Wordfence, Redirection, Really Simple Security | ✓ | — |
| 0.7 | Dubletterne rankingCoach, iubenda og MonsterInsights er slået fra | ✓ | — |
| 0.8 | Sitemap (`/sitemap_index.xml`) og `robots.txt` svarer | ✓ | — |

## 1. Dansk indhold og oprydning — færdig

Sitet har over 20 danske guides og de vigtigste tillidssider live. Tillidssiderne er nu også skrevet som kladder, så de kan udrulles og rettes uden at gå via WordPress-editoren.

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 1.1 | Engelsk skabelonindhold erstattet med dansk indhold | ✓ | — |
| 1.2 | Over 20 danske guides og købsguides udgivet | ✓ | — |
| 1.3 | Tillidssider: Om, Sådan tester vi, Affiliate, Privatliv og cookies i footer | ✓ | [`nye-sider/saadan-tester-vi.html`](../drafts/nye-sider/saadan-tester-vi.html) |
| 1.4 | Dedikeret »Kontakt«-side (`/kontakt/`) med e-mail/formular + link i footer | ✓ | [`nye-sider/kontakt.html`](../drafts/nye-sider/kontakt.html) |
| 1.5 | Ensret brandnavn fra »Kaffeguiden« til »Brygguiden« i logo, titler, menu og footer | ✓ | [`nye-sider/om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) + [`brygguiden_fix.py`](../tools/brygguiden_fix.py) |
| 1.6 | Skift forfatter fra »Humle91« til »Brygguiden Redaktionen« + ret dobbelt datoformat | ✓ | [`nye-sider/om-brygguiden.html`](../drafts/nye-sider/om-brygguiden.html) + [`brygguiden-child-functions.php`](../assets/brygguiden-child-functions.php) |

## 2. Design & Core Web Vitals — færdig

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 2.1 | GeneratePress og child-tema installeret | ✓ | — |
| 2.2 | Dansk sprog på hele sitet (`html lang="da-DK"`) | ✓ | — |
| 2.3 | AdSense-optimeret CSS med faste annoncehøjder (CLS < 0,1) skrevet | ✓ | [`assets/brygguiden-adsense.css`](../assets/brygguiden-adsense.css) |
| 2.4 | CSS rullet ud i child-temaet + lokal skrift og Brygguiden-logo | ✓ | [`assets/brygguiden-logo.svg`](../assets/brygguiden-logo.svg) + CSS |
| 2.5 | Genbrugelige blokke: affiliate-linje, produktboks, »Du skal bruge«-boks, FAQ | ✓ | [`reusable-blocks.html`](../drafts/reusable-blocks.html) + [`nye-sider/guides-oversigt.html`](../drafts/nye-sider/guides-oversigt.html) |

## 3. Command Center

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 3.1 | Projektet findes i Command Center (`deploy/projects.seed.json`) | ✓ | — |
| 3.2 | 7 opgaver til brygguiden i Command Centers Todo (`deploy/todos.seed.json`) | ✓ | — |
| 3.3 | WordPress forbundet via applikationsadgangskode under Moduler → Forbindelser | ☐ | — |
| 3.4 | De 29 søgeord lagt ind og første måling taget | ☐ | — |
| 3.5 | Flowet *Indholdsmaskinen* sat op (laver kun kladder) | ☐ | — |

## 4. AdSense-klargøring & indeksering

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 4.1 | Udbyg 5–8 korte guides til 800–1.200 ord med tabeller, fejlfinding og FAQ | ✓ | 18 filer i [`genudskrivning/`](../drafts/genudskrivning/) |
| 4.2 | Google-certificeret samtykkebanner (CMP / TCF v2.2) med »Afvis« verificeret | ◐ | [`nye-sider/privatliv-og-cookies.html`](../drafts/nye-sider/privatliv-og-cookies.html) |
| 4.3 | Site Kit forbundet, Search Console bekræftet og sitemap indsendt | ☐ | — |
| 4.4 | Kontrol: ingen `[[…]]`-pladsholdere og PageSpeed mobil uden røde CWV | ◐ | [`nye-sider/saadan-tester-vi.html`](../drafts/nye-sider/saadan-tester-vi.html) |

## 5. Indtægt (AdSense & Affiliate)

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 5.1 | Ansøg om Google AdSense + `ads.txt` i roden | ◐ | [`nye-sider/affiliate-og-reklame.html`](../drafts/nye-sider/affiliate-og-reklame.html) + [`assets/ads.txt`](../assets/ads.txt) |
| 5.2 | AdSense forbundet i Command Center (Sites & AdSense) | ☐ | — |
| 5.3 | Konto hos Partner-Ads og ansøgning til kaffebutikkernes programmer | ☐ | — |
| 5.4 | Konto hos Adtraction (evt. Awin og Daisycon) | ☐ | — |
| 5.5 | Godkendte links i ThirstyAffiliates som `/go/<navn>/` | ◐ | [`nye-sider/affiliate-og-reklame.html`](../drafts/nye-sider/affiliate-og-reklame.html) |

## 6. Vækst og dag 90

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 6.1 | Søgeordskort for de første 20 sider (OpenSEO) | ✓ | — |
| 6.2 | De 6 manglende kerne-/sammenligningssider: Espressomaskine, Kaffevægt + 4 sammenligninger | ✓ | [`nye-sider/espressomaskine.html`](../drafts/nye-sider/espressomaskine.html), `genudskrivning/kaffevaegt.html` + 4 i [`nye-sider/`](../drafts/nye-sider/) |
| 6.3 | 10 høj-trafik danske SEO-artikler (dosering, formaling, sur/bitter, afkalkning, vandtemperatur m.fl.) | ✓ | 4 i [`drafts/`](../drafts/) + 6 i [`nye-sider/`](../drafts/nye-sider/) |
| 6.4 | AI-billeder pr. side efter billedguiden, mærket »Illustration (AI)« | ◐ | [`nye-sider/billedguide-ai.html`](../drafts/nye-sider/billedguide-ai.html) |
| 6.5 | **Dag 90-beslutning:** fortsæt og skalér, eller skift niche | ☐ | — |
| 6.6 | 20 nye guides i batch 2: opbevaring, tampning, mælkekaffe, oprindelse, forarbejdning og kaffekultur | ✓ | 20 filer i [`nye-sider/`](../drafts/nye-sider/) |

## Kladde-dækning

Alle punkter med indhold har mindst én kladde i [`drafts/`](../drafts/). De 8 punkter, der står som ☐, er ejerhandlinger — applikationsadgangskode, søgeord, indholdsflow, Google-konto, AdSense- og affiliate-konti samt dag 90-beslutningen. Ingen af dem kan dækkes af en side, og de bliver ikke talt som færdige, før de er udført.

| Kontrol | Resultat |
| --- | --- |
| Kladder i repoet | 56 (18 genudskrivninger, 38 nye sider) |
| Kladder under 800 ord | 0 |
| Kladder med FAQPage-schema | 56 |
| Rækker med kladde-reference | 16 af 39 |
| Færdige punkter uden kladde (platform og drift) | 15 |
| Ejerhandlinger uden mulig kladde | 8 |

## Regler for indholdet

1. **Dansk.** Intet oversættes til engelsk; en engelsk udgave er et særskilt projekt med eget domæne.
2. **Ingen opdigtede tests, priser eller specifikationer.** Udstyrssiderne er *købsguides*, og tal angives som typiske intervaller.
3. **Affiliate-mærkning** øverst på sider med links (markedsføringsloven).
4. **Kladder først.** Intet udgives uden ejerens ja.
