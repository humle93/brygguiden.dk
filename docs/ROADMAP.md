# Roadmap — brygguiden.dk (Brygguiden)

**Opdateret:** 30. november 2026 · **Status:** 17 af 38 punkter færdige (45 %) · **Klar til udrulning:** 5 punkter (1.4, 1.5, 1.6, 2.4, 2.5) → 22 af 38 (58 %) når de er live · **Næste:** rul snippet, brandfix og Kontakt-side ud

Brygguiden.dk er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme. Siden tjener på organisk trafik fra Google via en hybridmodel: Google AdSense som bund på informationsartikler og affiliate-provision fra danske kaffebutikker på købsguides. Udrulning og kontroller står i [`DEPLOY-PLAN.md`](DEPLOY-PLAN.md).

Procenten er antal færdige punkter delt med alle punkter i tabellerne nedenfor. Et punkt er kun færdigt, når det er verificeret på det levende site eller ligger i repoet.

**Symboler:** ✓ = færdig · ◐ = hele leverancen ligger i repoet og er klar til udrulning, men er ikke på det levende site endnu (tælles ikke som færdig) · ☐ = mangler. Udrulningsrækkefølgen og kontrollerne står i [`DEPLOY-PLAN.md`](DEPLOY-PLAN.md).

## Status pr. fase

| Fase | Færdig | Status |
| --- | --- | --- |
| 0. Fundament | 8 af 8 | Færdig |
| 1. Dansk indhold og oprydning | 3 af 6 | ◐ Klar til udrulning (1.4–1.6) |
| 2. Design & Core Web Vitals | 3 af 5 | ◐ Klar til udrulning (2.4–2.5) |
| 3. Command Center | 2 af 5 | I gang |
| 4. AdSense-klargøring & indeksering | 0 af 4 | Venter på fase 1–2 |
| 5. Indtægt (AdSense & Affiliate) | 0 af 5 | Venter på fase 4 |
| 6. Vækst og dag 90 | 1 af 5 | Planlagt |
| **I alt** | **17 af 38 (45 %)** | 5 ◐ klar til udrulning → 58 % |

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

Sitet har over 20 danske guides/købsguides og de vigtigste tillidssider live, men mangler de sidste rettelser før AdSense-ansøgning. Rettelserne ligger nu klar i repoet.

| # | Punkt | Status |
| --- | --- | --- |
| 1.1 | Engelsk skabelonindhold erstattet med dansk indhold | ✓ |
| 1.2 | Over 20 danske guides og købsguides udgivet | ✓ |
| 1.3 | Tillidssider: Om, Sådan tester vi, Affiliate, Privatliv og cookies i footer | ✓ |
| 1.4 | Dedikeret »Kontakt«-side (`/kontakt/`) med e-mail/formular + link i footer | ◐ Indhold i [`sider/kontakt.md`](sider/kontakt.md), footer-link i child-tema-snippet |
| 1.5 | Ensret brandnavn fra »Kaffeguiden« til »Brygguiden« i logo, titler, menu og footer | ◐ [`tools/brygguiden_fix.py`](../tools/brygguiden_fix.py) + footer i snippet (logo: `assets/brygguiden-logo.svg`) |
| 1.6 | Skift forfatter fra »Humle91« til »Brygguiden Redaktionen« + ret dobbelt datoformat | ◐ `assets/brygguiden-child-functions.php` |

## 2. Design & Core Web Vitals

| # | Punkt | Status |
| --- | --- | --- |
| 2.1 | GeneratePress og child-tema installeret | ✓ |
| 2.2 | Dansk sprog på hele sitet (`html lang="da-DK"`) | ✓ |
| 2.3 | AdSense-optimeret CSS med faste annoncehøjder (CLS < 0,1) skrevet (`assets/brygguiden-adsense.css`) | ✓ |
| 2.4 | CSS rullet ud i child-temaet + lokal skrift og Brygguiden-logo | ◐ CSS + `assets/brygguiden-logo.svg` klar; mangler udrulning |
| 2.5 | Genbrugelige blokke: affiliate-linje, produktboks, »Du skal bruge«-boks, FAQ | ◐ [`drafts/reusable-blocks.html`](../drafts/reusable-blocks.html) (8 blokke) |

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
| 4.1 | Udbyg 5–8 korte guides (bl.a. `/mokkakande/` på ~350–400 ord) til 800–1.200 ord med tabeller, fejlfinding og FAQ | ☐ |
| 4.2 | Google-certificeret samtykkebanner (CMP / TCF v2.2) med »Afvis« verificeret | ☐ |
| 4.3 | Site Kit forbundet, Search Console bekræftet og `sitemap_index.xml` indsendt | ☐ |
| 4.4 | Kontrol: ingen `[[…]]`-pladsholdere og PageSpeed mobil uden røde Core Web Vitals | ◐ Pladsholder-kontrollen er kørt 30/11 (0 fund); Core Web Vitals mangler måling |

## 5. Indtægt (AdSense & Affiliate)

| # | Punkt | Status |
| --- | --- | --- |
| 5.1 | Ansøg om Google AdSense + `ads.txt` i roden | ◐ [`assets/ads.txt`](../assets/ads.txt) klar; mangler publisher-id og upload |
| 5.2 | AdSense forbundet i Command Center (Sites & AdSense) | ☐ |
| 5.3 | Konto hos Partner-Ads og ansøgning til kaffebutikkernes programmer | ☐ |
| 5.4 | Konto hos Adtraction (evt. Awin og Daisycon) | ☐ |
| 5.5 | Godkendte links i ThirstyAffiliates som `/go/<navn>/`, `sponsored nofollow` og Reklamelink-mærkning | ☐ |

## 6. Vækst og dag 90

| # | Punkt | Status |
| --- | --- | --- |
| 6.1 | Søgeordskort for de første 20 sider (OpenSEO) | ✓ |
| 6.2 | De 6 manglende kerne-/sammenligningssider: Espressomaskine, Kaffevægt + 4 sammenligninger | ☐ |
| 6.3 | 10 høj-trafik danske SEO-artikler (dosering, formaling, sur/bitter kaffe, afkalkning, vandtemperatur m.fl.) | ☐ |
| 6.4 | AI-billeder pr. side efter billedguiden, mærket »Illustration (AI)« | ☐ |
| 6.5 | **Dag 90-beslutning:** fortsæt og skalér, eller skift niche. Krav: placering 4–30 på mindst 10 søgeord og de første klik på `/go/` | ☐ |

## Regler for indholdet

1. **Dansk.** Intet oversættes til engelsk; en engelsk udgave er et særskilt projekt med eget domæne.
2. **Ingen opdigtede tests, priser eller specifikationer.** Udstyrssiderne er *købsguides*.
3. **Affiliate-mærkning** øverst på sider med links (markedsføringsloven).
4. **Kladder først.** Intet udgives uden ejerens ja.
