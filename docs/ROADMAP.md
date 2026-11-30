# Roadmap — brygguiden.dk (Brygguiden)

**Opdateret:** 30. november 2026 · **Status:** 26 af 38 punkter færdige (68 %) · **Næste:** Samtykkebanner (TCF v2.2), Search Console-sitemap og AdSense-ansøgning

Brygguiden.dk er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme. Siden tjener på organisk trafik fra Google via en hybridmodel: Google AdSense som bund på informationsartikler og affiliate-provision fra danske kaffebutikker på købsguides. Udrulning og kontroller står i [`DEPLOY-PLAN.md`](DEPLOY-PLAN.md).

Procenten er antal færdige punkter delt med alle punkter i tabellerne nedenfor. Et punkt er kun færdigt, når det er verificeret på det levende site eller ligger i repoet.

## Status pr. fase

| Fase | Færdig | Status |
| --- | --- | --- |
| 0. Fundament | 8 af 8 | Færdig |
| 1. Dansk indhold og oprydning | 6 af 6 | Færdig |
| 2. Design & Core Web Vitals | 5 af 5 | Færdig |
| 3. Command Center | 2 af 5 | I gang |
| 4. AdSense-klargøring & indeksering | 2 af 4 | **Næste** |
| 5. Indtægt (AdSense & Affiliate) | 0 af 5 | Venter på fase 4 |
| 6. Vækst og dag 90 | 3 af 5 | I gang |
| **I alt** | **26 af 38 (68 %)** | |

## 0. Fundament — færdig

| # | Punkt | Status |
| --- | --- | --- |
| 0.1 | Domænet brygguiden.dk købt hos Simply.com | ✓ |
| 0.2 | WordPress installeret og svarer på https | ✓ |
| 0.3 | Grundopsætning og beskrivelse på plads | ✓ |
| 0.4 | Sprog `da-DK` og tidszone Europe/Copenhagen | ✓ |
| 0.5 | Tema GeneratePress + eget child-tema | ✓ |
| 0.6 | Plugins: Rank Math, Complianz, Site Kit, Wordfence, Redirection, Really Simple Security | ✓ |
| 0.7 | Dubletterne rankingCoach, iubenda og MonsterInsights er slået fra | ✓ |
| 0.8 | Sitemap (`/sitemap_index.xml`) og `robots.txt` svarer | ✓ |

## 1. Dansk indhold og oprydning — færdig

Alle punkter verificeret på det levende site 30. november 2026 (via Novamira).

| # | Punkt | Status |
| --- | --- | --- |
| 1.1 | Engelsk skabelonindhold erstattet med dansk indhold | ✓ |
| 1.2 | Over 20 danske guides og købsguides udgivet | ✓ |
| 1.3 | Tillidssider: Om, Sådan tester vi, Affiliate, Privatliv og cookies i footer | ✓ |
| 1.4 | Dedikeret »Kontakt«-side (`/kontakt/`) med e-mail/formular + link i footer | ✓ 576 ord fra [`sider/kontakt.md`](sider/kontakt.md), Kontakt er 5. link i footeren |
| 1.5 | Ensret brandnavn fra »Kaffeguiden« til »Brygguiden« i logo, titler, menu og footer | ✓ SVG-logo i headeren, »© Brygguiden 2026«, temanavn, tekst og Rank Math-beskrivelser. Slug `/om-kaffeguiden/` og temamappen `kaffeguiden` er bevaret med vilje |
| 1.6 | Skift forfatter fra »Humle91« til »Brygguiden Redaktionen« + ret dobbelt datoformat | ✓ »Redaktionen på Brygguiden«, `/author/redaktionen/` (301 fra `/author/humle91/`), én dato »Opdateret: …« og forfatterboks |

## 2. Design & Core Web Vitals

| # | Punkt | Status |
| --- | --- | --- |
| 2.1 | GeneratePress og child-tema installeret | ✓ |
| 2.2 | Dansk sprog på hele sitet (`html lang="da-DK"`) | ✓ |
| 2.3 | AdSense-optimeret CSS med faste annoncehøjder (CLS < 0,1) skrevet (`assets/brygguiden-adsense.css`) | ✓ |
| 2.4 | CSS rullet ud i child-temaet + lokal skrift og Brygguiden-logo | ✓ Komponent- og annonce-CSS (`bg-brew-box`, `bg-ad-*` med fast `min-height`) i child-temaet, systemskrift (ingen eksterne fonte), logo. Kopi i [`assets/child-theme/`](../assets/child-theme/) |
| 2.5 | Genbrugelige blokke: affiliate-linje, produktboks, »Du skal bruge«-boks, FAQ | ✓ Blokmønstre i kategorien Kaffeguiden: affiliate-linje, produktboks, du-skal-bruge, annonceplads og FAQ |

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
| 4.1 | Udbyg 5–8 korte guides (bl.a. `/mokkakande/` på ~350–400 ord) til 800–1.200 ord med tabeller, fejlfinding og FAQ | ✓ Alle 18 genudskrivninger live 30. nov. (802–873 ord, FAQ-schema, Rank Math-felter) |
| 4.2 | Google-certificeret samtykkebanner (CMP / TCF v2.2) med »Afvis« verificeret | ☐ Complianz er aktiv, men guiden er ikke gennemført og TCF er slået fra. Alternativ: Googles eget CMP i AdSense → Privatliv og meddelelser |
| 4.3 | Site Kit forbundet, Search Console bekræftet og `sitemap_index.xml` indsendt | ☐ Site Kit og Search Console-property er forbundet; indsendelse af sitemap mangler at blive bekræftet i Search Console |
| 4.4 | Kontrol: ingen `[[…]]`-pladsholdere og PageSpeed mobil uden røde Core Web Vitals | ✓ Pladsholdere og døde links: 0 (44 sider, 30. nov.). Lighthouse 12 mobil (lab) efter ydelsesrettelser: ydelse 95–99, LCP 1,2–1,8 s, CLS 0, tilgængelighed/SEO/best practices 100 på 6 sider (før: forside 41, LCP 5,5 s). PSI-feltdata mangler (API-kvote opbrugt) |

## 5. Indtægt (AdSense & Affiliate)

| # | Punkt | Status |
| --- | --- | --- |
| 5.1 | Ansøg om Google AdSense + `ads.txt` i roden | ☐ |
| 5.2 | AdSense forbundet i Command Center (Sites & AdSense) | ☐ |
| 5.3 | Konto hos Partner-Ads og ansøgning til kaffebutikkernes programmer | ☐ |
| 5.4 | Konto hos Adtraction (evt. Awin og Daisycon) | ☐ |
| 5.5 | Godkendte links i ThirstyAffiliates som `/go/<navn>/`, `sponsored nofollow` og Reklamelink-mærkning | ☐ |

## 6. Vækst og dag 90

| # | Punkt | Status |
| --- | --- | --- |
| 6.1 | Søgeordskort for de første 20 sider (OpenSEO) | ✓ |
| 6.2 | De 6 manglende kerne-/sammenligningssider: Espressomaskine, Kaffevægt + 4 sammenligninger | ✓ Espressomaskine og Kaffevægt live; sammenligningerne Sage vs. DeLonghi Dedica, Stempelkande vs. pour over, Kapselkaffe vs. hele bønner og Lys vs. mørk ristning udgivet 30. nov. efter ejerens ja |
| 6.3 | 10 høj-trafik danske SEO-artikler (dosering, formaling, sur/bitter kaffe, afkalkning, vandtemperatur m.fl.) | ✓ 10 live: 7 udgivet 30. nov. (dosering, bryggetid/ekstraktion, vandtemperatur, koffein, opbevaring, vandfilter, kaffemaskine med kværn; 787–886 ord) + sur espresso, bitter kaffe og afkalkning |
| 6.4 | AI-billeder pr. side efter billedguiden, mærket »Illustration (AI)« | ☐ |
| 6.5 | **Dag 90-beslutning:** fortsæt og skalér, eller skift niche. Krav: placering 4–30 på mindst 10 søgeord og de første klik på `/go/` | ☐ |

## Regler for indholdet

1. **Dansk.** Intet oversættes til engelsk; en engelsk udgave er et særskilt projekt med eget domæne.
2. **Ingen opdigtede tests, priser eller specifikationer.** Udstyrssiderne er *købsguides*.
3. **Affiliate-mærkning** øverst på sider med links (markedsføringsloven).
4. **Kladder først.** Intet udgives uden ejerens ja.
