# Roadmap — brygguiden.dk (Brygguiden)

**Opdateret:** 1. december 2026 · **Status:** 17 af 39 punkter færdige (44 %) · **Klar til udrulning:** 9 punkter → 26 af 39 (67 %) når de er live · **Næste:** rul kladderne ud med `tools/brygguiden_push.py`

Brygguiden.dk er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme. Siden tjener på organisk trafik fra Google via en hybridmodel: Google AdSense som bund på informationsartikler og affiliate-provision fra danske kaffebutikker på købsguides. Udrulning og kontroller står i [`DEPLOY-PLAN.md`](DEPLOY-PLAN.md).

Procenten er antal færdige punkter delt med alle punkter i tabellerne nedenfor. Et punkt er kun færdigt, når det er verificeret på det levende site eller ligger i repoet.

**Symboler:** ✓ = færdig · ◐ = hele leverancen ligger i repoet og er klar til udrulning, men er ikke på det levende site endnu (tælles ikke som færdig) · ☐ = mangler.

## Status pr. fase

| Fase | Færdig | Status |
| --- | --- | --- |
| 0. Fundament | 8 af 8 | Færdig |
| 1. Dansk indhold og oprydning | 3 af 6 | ◐ Klar til udrulning (1.4–1.6) |
| 2. Design & Core Web Vitals | 3 af 5 | ◐ Klar til udrulning (2.4–2.5) |
| 3. Command Center | 2 af 5 | ☐ Kræver applikationsadgangskode |
| 4. AdSense-klargøring & indeksering | 0 af 4 | ◐ 4.1 klar til udrulning (18 af 18); 4.2–4.4 kræver ejer |
| 5. Indtægt (AdSense & Affiliate) | 0 af 5 | ☐ Ejer: konti og ansøgninger |
| 6. Vækst og dag 90 | 1 af 6 | ◐ 6.2, 6.3 og 6.6 klar; 6.5 kræver dag 90 |
| **I alt** | **17 af 39 (44 %)** | 9 ◐ klar → 67 % når udrullet |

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

## 1. Dansk indhold og oprydning — klar til udrulning

Sitet har over 20 danske guides og de vigtigste tillidssider live, men mangler de sidste rettelser før AdSense-ansøgning. Rettelserne ligger klar i repoet.

| # | Punkt | Status |
| --- | --- | --- |
| 1.1 | Engelsk skabelonindhold erstattet med dansk indhold | ✓ |
| 1.2 | Over 20 danske guides og købsguides udgivet | ✓ |
| 1.3 | Tillidssider: Om, Sådan tester vi, Affiliate, Privatliv og cookies i footer | ✓ |
| 1.4 | Dedikeret »Kontakt«-side (`/kontakt/`) med e-mail/formular + link i footer | ◐ Indhold i [`sider/kontakt.md`](sider/kontakt.md), footer-link i snippet |
| 1.5 | Ensret brandnavn fra »Kaffeguiden« til »Brygguiden« i logo, titler, menu og footer | ◐ [`tools/brygguiden_fix.py`](../tools/brygguiden_fix.py) + footer i snippet |
| 1.6 | Skift forfatter fra »Humle91« til »Brygguiden Redaktionen« + ret dobbelt datoformat | ◐ [`assets/brygguiden-child-functions.php`](../assets/brygguiden-child-functions.php) |

## 2. Design & Core Web Vitals

| # | Punkt | Status |
| --- | --- | --- |
| 2.1 | GeneratePress og child-tema installeret | ✓ |
| 2.2 | Dansk sprog på hele sitet (`html lang="da-DK"`) | ✓ |
| 2.3 | AdSense-optimeret CSS med faste annoncehøjder (CLS < 0,1) skrevet | ✓ |
| 2.4 | CSS rullet ud i child-temaet + lokal skrift og Brygguiden-logo | ◐ CSS + `assets/brygguiden-logo.svg` klar |
| 2.5 | Genbrugelige blokke: affiliate-linje, produktboks, »Du skal bruge«-boks, FAQ | ◐ [`drafts/reusable-blocks.html`](../drafts/reusable-blocks.html) |

## 3. Command Center

| # | Punkt | Status |
| --- | --- | --- |
| 3.1 | Projektet findes i Command Center (`deploy/projects.seed.json`) | ✓ |
| 3.2 | 7 opgaver til brygguiden i Command Centers Todo (`deploy/todos.seed.json`) | ✓ |
| 3.3 | WordPress forbundet via applikationsadgangskode under Moduler → Forbindelser | ☐ Ejer + app-kode |
| 3.4 | De 29 søgeord lagt ind og første måling taget | ☐ Ejer |
| 3.5 | Flowet *Indholdsmaskinen* sat op (laver kun kladder) | ☐ Ejer |

## 4. AdSense-klargøring & indeksering

| # | Punkt | Status |
| --- | --- | --- |
| 4.1 | Udbyg 5–8 korte guides til 800–1.200 ord med tabeller, fejlfinding og FAQ | ◐ Alle 18 korte guides omskrevet til 800+ ord i `drafts/genudskrivning/` og verificeret i frisk klon (0 problem(er)). Ligger klar til push, ikke udrullet |
| 4.2 | Google-certificeret samtykkebanner (CMP / TCF v2.2) med »Afvis« verificeret | ☐ Kræver live-adgang |
| 4.3 | Site Kit forbundet, Search Console bekræftet og sitemap indsendt | ☐ Ejer: Google-konto |
| 4.4 | Kontrol: ingen `[[…]]`-pladsholdere og PageSpeed mobil uden røde CWV | ☐ Pladsholdere: 0 fund; CWV mangler |

## 5. Indtægt (AdSense & Affiliate) — ejerens konti

| # | Punkt | Status |
| --- | --- | --- |
| 5.1 | Ansøg om Google AdSense + `ads.txt` i roden | ☐ Skabelon klar; mangler id + ansøgning |
| 5.2 | AdSense forbundet i Command Center (Sites & AdSense) | ☐ Ejer |
| 5.3 | Konto hos Partner-Ads og ansøgning til kaffebutikkernes programmer | ☐ Ejer |
| 5.4 | Konto hos Adtraction (evt. Awin og Daisycon) | ☐ Ejer |
| 5.5 | Godkendte links i ThirstyAffiliates som `/go/<navn>/` | ☐ Ejer + live-adgang |

## 6. Vækst og dag 90

| # | Punkt | Status |
| --- | --- | --- |
| 6.1 | Søgeordskort for de første 20 sider (OpenSEO) | ✓ |
| 6.2 | De 6 manglende kerne-/sammenligningssider: Espressomaskine, Kaffevægt + 4 sammenligninger | ◐ 4 nye sider på main i [`drafts/nye-sider/`](../drafts/nye-sider/); de to øvrige er live |
| 6.3 | 10 høj-trafik danske SEO-artikler (dosering, formaling, sur/bitter, afkalkning, vandtemperatur m.fl.) | ◐ 10 kladder på main: 4 ældre + 6 nye |
| 6.4 | AI-billeder pr. side efter billedguiden, mærket »Illustration (AI)« | ☐ Kræver udrulning |
| 6.5 | **Dag 90-beslutning:** fortsæt og skalér, eller skift niche | ☐ Ejer: kræver 90 dages data |
| 6.6 | 20 nye guides i batch 2: opbevaring, tampning, mælkekaffe, oprindelse, forarbejdning og kaffekultur | ◐ 20 kladder på main i [`drafts/nye-sider/`](../drafts/nye-sider/) (803–1.086 ord, alle med FAQPage-schema) |

## Regler for indholdet

1. **Dansk.** Intet oversættes til engelsk; en engelsk udgave er et særskilt projekt med eget domæne.
2. **Ingen opdigtede tests, priser eller specifikationer.** Udstyrssiderne er *købsguides*.
3. **Affiliate-mærkning** øverst på sider med links (markedsføringsloven).
4. **Kladder først.** Intet udgives uden ejerens ja.
