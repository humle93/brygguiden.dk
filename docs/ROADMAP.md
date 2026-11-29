# Roadmap — brygguiden.dk (Brygguiden)

**Opdateret:** 29. november 2026 (målt på det levende site) · **Status:** 19 af 38 punkter færdige (50 %) · **Næste:** Kontakt-link i footer, oprydning efter brandnavnet og AdSense-klargøring

Brygguiden.dk er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme. Siden tjener på organisk trafik fra Google via en hybridmodel: Google AdSense som bund på informationsartikler og affiliate-provision fra danske kaffebutikker på købsguides. Udrulning og kontroller står i [`DEPLOY-PLAN.md`](DEPLOY-PLAN.md).

Procenten er antal færdige punkter delt med alle punkter i tabellerne nedenfor. Et punkt er kun færdigt, når det er verificeret på det levende site eller ligger i repoet.

## Målt tilstand 29. november 2026

Målingen er lavet udefra på det offentlige site (HTML, `/wp-json/` og HTTP-status), ikke inde i WordPress.

- **Sitet hedder nu Brygguiden** i sidetitel, sitenavn, menu og forfatterbyline («Redaktionen på Brygguiden»). Rester af «Kaffeguiden»: footeren skriver stadig «© Kaffeguiden 2026», child-temaets mappe hedder `kaffeguiden`, og «Om»-siden har stadig slug `/om-kaffeguiden/`.
- Der er **7 sider og 25 indlæg**, alle med `index, follow`. `/sitemap_index.xml` og `/robots.txt` svarer 200.
- **Guiderne ligger som flade indlæg**, ikke som sider under `/guides/`. Hver guide har sin egen rod-URL (fx `/cold-brew/`), `/guides/` er en almindelig side der linker til dem, og `/guides/<navn>/` svarer 301 til det flade indlæg. Der er altså ingen URL-flytning i gang.
- `/kontakt/` er live (97 ord, e-mail og svartid), men linkes **hverken fra menu eller footer**.
- `/ads.txt` og `/go/` svarer **404** — AdSense- og affiliate-delen er ikke startet.
- Ingen `[[…]]`-pladsholdere i de 32 udgivne sider og indlæg.
- De målte guides er korte: cold brew 443 ord, mokkakande 406, espresso 565, kaffekværn 657.

## Status pr. fase

| Fase | Færdig | Status |
| --- | --- | --- |
| 0. Fundament | 8 af 8 | Færdig |
| 1. Dansk indhold og oprydning | 4 af 6 | **Næste — før AdSense** |
| 2. Design & Core Web Vitals | 3 af 5 | I gang |
| 3. Command Center | 2 af 5 | I gang |
| 4. AdSense-klargøring & indeksering | 0 af 4 | Venter på fase 1–2 |
| 5. Indtægt (AdSense & Affiliate) | 0 af 5 | Venter på fase 4 |
| 6. Vækst og dag 90 | 2 af 5 | Planlagt |
| **I alt** | **19 af 38 (50 %)** | |

## 0. Fundament — færdig

| # | Punkt | Status |
| --- | --- | --- |
| 0.1 | Domænet brygguiden.dk købt hos Simply.com | ✓ |
| 0.2 | WordPress installeret og svarer på https | ✓ |
| 0.3 | Grundopsætning og beskrivelse på plads | ✓ — sitenavn «Brygguiden», beskrivelse «Find det rigtige kaffegrej» |
| 0.4 | Sprog `da-DK` og tidszone Europe/Copenhagen | ✓ |
| 0.5 | Tema GeneratePress + eget child-tema | ✓ |
| 0.6 | Plugins: Rank Math, Complianz, Site Kit, Wordfence, Redirection, Really Simple Security | ✓ |
| 0.7 | Dubletterne rankingCoach, iubenda og MonsterInsights er slået fra | ✓ |
| 0.8 | Sitemap (`/sitemap_index.xml`) og `robots.txt` svarer | ✓ — begge 200 (29. nov.) |

## 1. Dansk indhold og oprydning — næste

Sitet har 25 danske guides/købsguides og de vigtigste tillidssider live, men mangler de sidste rettelser før AdSense-ansøgning.

| # | Punkt | Status |
| --- | --- | --- |
| 1.1 | Engelsk skabelonindhold erstattet med dansk indhold | ✓ |
| 1.2 | Over 20 danske guides og købsguides udgivet | ✓ — 25 indlæg (29. nov.) |
| 1.3 | Tillidssider: Om, Sådan tester vi, Affiliate, Privatliv og cookies i footer | ✓ |
| 1.4 | Dedikeret »Kontakt«-side (`/kontakt/`) med e-mail/formular + link i footer | ☐ **først** — siden er live (29. nov., 97 ord, e-mail + svartid), men linkes hverken fra menu eller footer; udkast i [`docs/sider/kontakt.md`](sider/kontakt.md) |
| 1.5 | Ensret brandnavn fra »Kaffeguiden« til »Brygguiden« i logo, titler, menu og footer | ☐ — titel, sitenavn, menu og forfatter siger Brygguiden; footeren skriver stadig «© Kaffeguiden 2026» |
| 1.6 | Skift forfatter fra »Humle91« til »Brygguiden Redaktionen« + ret dobbelt datoformat | ✓ — byline er «Redaktionen på Brygguiden», og datoen vises som ét «Opdateret:»-felt; forfatterarkivet ligger stadig på `/author/humle91/` |

## 2. Design & Core Web Vitals

| # | Punkt | Status |
| --- | --- | --- |
| 2.1 | GeneratePress og child-tema installeret | ✓ |
| 2.2 | Dansk sprog på hele sitet (`html lang="da-DK"`) | ✓ |
| 2.3 | AdSense-optimeret CSS med faste annoncehøjder (CLS < 0,1) skrevet (`assets/brygguiden-adsense.css`) | ✓ |
| 2.4 | CSS rullet ud i child-temaet + lokal skrift og Brygguiden-logo | ☐ — 33 KB egen CSS er live i child-temaet (farvevariabler og dato-fix), men annoncezoner, lokal skrift og logo mangler; headeren er ren tekst |
| 2.5 | Genbrugelige blokke: affiliate-linje, produktboks, »Du skal bruge«-boks, FAQ | ☐ — affiliate-linjen bruges som blok på indlæggene, de øvrige blokke er ikke set |

## 3. Command Center

| # | Punkt | Status |
| --- | --- | --- |
| 3.1 | Projektet findes i Command Center (`deploy/projects.seed.json`) | ✓ |
| 3.2 | 7 opgaver til brygguiden i Command Centers Todo (`deploy/todos.seed.json`) | ✓ |
| 3.3 | WordPress forbundet via applikationsadgangskode under Moduler → Forbindelser | ☐ |
| 3.4 | De 29 søgeord lagt ind og første måling taget | ☐ |
| 3.5 | Flowet *Indholdsmaskinen* sat op (laver kun kladder) | ☐ |

## 4. AdSense-klargøring & indeksering

| # | Punkt | Status |
| --- | --- | --- |
| 4.1 | Udbyg 5–8 korte guides (bl.a. `/mokkakande/` på ~350–400 ord) til 800–1.200 ord med tabeller, fejlfinding og FAQ | ☐ — målte ordtal: cold brew 443, mokkakande 406, espresso 565, kaffekværn 657 |
| 4.2 | Google-certificeret samtykkebanner (CMP / TCF v2.2) med »Afvis« verificeret | ☐ — ikke gennemklikket |
| 4.3 | Site Kit forbundet, Search Console bekræftet og `sitemap_index.xml` indsendt | ☐ — Site Kit er aktiv på siderne og `/sitemap_index.xml` svarer 200; bekræftelse og indsendelse kan ikke ses udefra |
| 4.4 | Kontrol: ingen `[[…]]`-pladsholdere og PageSpeed mobil uden røde Core Web Vitals | ☐ — ingen `[[…]]`-pladsholdere i de 32 udgivne sider og indlæg er bekræftet; PageSpeed mobil er ikke målt |

## 5. Indtægt (AdSense & Affiliate)

| # | Punkt | Status |
| --- | --- | --- |
| 5.1 | Ansøg om Google AdSense + `ads.txt` i roden | ☐ — `/ads.txt` svarer 404 |
| 5.2 | AdSense forbundet i Command Center (Sites & AdSense) | ☐ |
| 5.3 | Konto hos Partner-Ads og ansøgning til kaffebutikkernes programmer | ☐ |
| 5.4 | Konto hos Adtraction (evt. Awin og Daisycon) | ☐ |
| 5.5 | Godkendte links i ThirstyAffiliates som `/go/<navn>/`, `sponsored nofollow` og Reklamelink-mærkning | ☐ — `/go/` svarer 404 |

## 6. Vækst og dag 90

| # | Punkt | Status |
| --- | --- | --- |
| 6.1 | Søgeordskort for de første 20 sider (OpenSEO) | ✓ |
| 6.2 | De 6 manglende kerne-/sammenligningssider: Espressomaskine, Kaffevægt + 4 sammenligninger | ✓ — espressomaskine, kaffevægt, Sage Barista Express vs. Pro, Wilfa/Bodum/Sage/De'Longhi, manuel vs. fuldautomatisk og kaffekværn til filterkaffe er udgivet |
| 6.3 | 10 høj-trafik danske SEO-artikler (dosering, formaling, sur/bitter kaffe, afkalkning, vandtemperatur m.fl.) | ☐ — sur espresso og afkalkning er dækket, resten mangler |
| 6.4 | AI-billeder pr. side efter billedguiden, mærket »Illustration (AI)« | ☐ |
| 6.5 | **Dag 90-beslutning:** fortsæt og skalér, eller skift niche. Krav: placering 4–30 på mindst 10 søgeord og de første klik på `/go/` | ☐ |

## Regler for indholdet

1. **Dansk.** Intet oversættes til engelsk; en engelsk udgave er et særskilt projekt med eget domæne.
2. **Ingen opdigtede tests, priser eller specifikationer.** Udstyrssiderne er *købsguides*.
3. **Affiliate-mærkning** øverst på sider med links (markedsføringsloven).
4. **Kladder først.** Intet udgives uden ejerens ja.
