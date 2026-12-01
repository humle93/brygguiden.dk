# Roadmap — brygguiden.dk (Brygguiden)

**Opdateret:** 1. december 2026 · **Status:** 21 af 40 punkter færdige (53 %) · **Klar til udrulning:** 5 punkter → 26 af 40 (65 %) når de er live · **Næste:** rul de 18 genudskrevne guides ud (4.1), sæt CMP op (4.2) og indsend sitemap i Search Console (4.3)

Brygguiden.dk er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme. Siden tjener på organisk trafik fra Google via en hybridmodel: Google AdSense som bund på informationsartikler og affiliate-provision fra danske kaffebutikker på købsguides. Udrulning og kontroller står i [`DEPLOY-PLAN.md`](DEPLOY-PLAN.md).

> **Planhierarki:** Den fælles forretnings- og leveranceplan for uge 1–12 ligger i [UNIFIED-90-DAY-EXECUTION-PLAN.md](UNIFIED-90-DAY-EXECUTION-PLAN.md). Dette dokument er den tekniske/operationelle checkliste på 40 punkter. De to planer skal holdes synkroniserede; status må kun ændres med dokumenteret bevis.

Procenten er antal færdige punkter delt med alle punkter i tabellerne nedenfor. Et punkt er kun færdigt, når det er verificeret på det levende site eller ligger i repoet.

**Symboler:** ✓ = færdig · ◐ = hele leverancen ligger i repoet og er klar til udrulning, men er ikke på det levende site endnu (tælles ikke som færdig) · ☐ = mangler.

## Status pr. fase

| Fase | Færdig | Status |
| --- | --- | --- |
| 0. Fundament | 8 af 8 | Færdig |
| 1. Dansk indhold og oprydning | 6 af 6 | Færdig |
| 2. Design & Core Web Vitals | 4 af 6 | ◐ 2.5 klar til udrulning; 2.6 mangler |
| 3. Command Center | 2 af 5 | ☐ Kræver applikationsadgangskode |
| 4. AdSense-klargøring & indeksering | 0 af 4 | ◐ 4.1 klar til udrulning (18 af 18); 4.2–4.4 kræver ejer |
| 5. Indtægt (AdSense & Affiliate) | 0 af 5 | ☐ Ejer: konti og ansøgninger |
| 6. Vækst og dag 90 | 1 af 6 | ◐ 6.2, 6.3 og 6.6 klar; 6.5 kræver dag 90 |
| **I alt** | **21 af 40 (53 %)** | 5 ◐ klar → 65 % når udrullet |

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

Dansk indhold, tillidssider, brandnavn og forfatter er på plads og efterprøvet i den leverede HTML på det levende site. Hver kontrol står i [verifikationsloggen](#verifikationslog).

| # | Punkt | Status |
| --- | --- | --- |
| 1.1 | Engelsk skabelonindhold erstattet med dansk indhold | ✓ |
| 1.2 | Over 20 danske guides og købsguides udgivet | ✓ |
| 1.3 | Tillidssider: Om, Sådan tester vi, Affiliate, Privatliv og cookies i footer | ✓ |
| 1.4 | Dedikeret »Kontakt«-side (`/kontakt/`) med e-mail/formular + link i footer | ✓ 1. dec. 2026 — `/kontakt/` svarer 200 med `kontakt@brygguiden.dk`, svartid 1–2 hverdage og link til privatlivspolitikken; »Kontakt« står i footeren |
| 1.5 | Ensret brandnavn fra »Kaffeguiden« til »Brygguiden« i logo, titler, menu og footer | ✓ 1. dec. 2026 — sidetitel »Brygguiden – find det rigtige kaffegrej«, schema skriver `"name":"Brygguiden"`, headerlogoet er `brygguiden-logo.svg`, og footeren slutter med »© Brygguiden 2026« |
| 1.6 | Skift forfatter fra »Humle91« til »Brygguiden Redaktionen« + ret dobbelt datoformat | ✓ 1. dec. 2026 — `/author/redaktionen/` svarer 200 med »Redaktionen på Brygguiden« og bio (den gamle `/author/humle91/` 301'er dertil); indlæggene viser ét datoformat: »Opdateret: 30. november 2026« |

## 2. Design & Core Web Vitals

| # | Punkt | Status |
| --- | --- | --- |
| 2.1 | GeneratePress og child-tema installeret | ✓ |
| 2.2 | Dansk sprog på hele sitet (`html lang="da-DK"`) | ✓ |
| 2.3 | AdSense-optimeret CSS med faste annoncehøjder (CLS < 0,1) skrevet | ✓ |
| 2.4 | AdSense-optimeret CSS live på sitet (faste annoncehøjder, tabeldesign og `ins.adsbygoogle`-regler) | ✓ 1. dec. 2026 — 2.590 tegn inline i `wp-custom-css`-blokken, målt i forsidens HTML |
| 2.5 | Genbrugelige blokke: affiliate-linje, produktboks, »Du skal bruge«-boks, FAQ | ◐ [`drafts/reusable-blocks.html`](../drafts/reusable-blocks.html) |
| 2.6 | Lokal skrift i child-temaet i stedet for systemfont-stak | ☐ Sitet bruger i dag `-apple-system, system-ui, …`; der serveres ingen `@font-face` eller `.woff2` |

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

## Verifikationslog

Hvert ✓ ovenfor er efterprøvet med HTTP mod det levende site, ikke antaget ud fra repoet. Loggen føres med dato, så et punkt kan genses senere.

| Dato | Kontrol | Resultat |
| --- | --- | --- |
| 1. dec. 2026 | `GET /` | 200 · footer: »Om · Sådan tester vi · Affiliate · Privatliv og cookies · Kontakt · © Brygguiden 2026« |
| 1. dec. 2026 | `GET /` (head og schema) | Sidetitel »Brygguiden – find det rigtige kaffegrej« · `"name":"Brygguiden"` (2 forekomster) · headerlogo `brygguiden-logo.svg` |
| 1. dec. 2026 | `GET /` (Ekstra CSS) | 2.590 tegn inline i `<style id="wp-custom-css">`, inkl. `ins.adsbygoogle` og tabelregler |
| 1. dec. 2026 | `GET /kontakt/` | 200 · `kontakt@brygguiden.dk`, svartid 1–2 hverdage, link til `/privatlivspolitik/` |
| 1. dec. 2026 | `GET /author/redaktionen/` | 200 · »Redaktionen på Brygguiden« + bio · `/author/humle91/` → 301 hertil |
| 1. dec. 2026 | `GET /mokkakande/` | 200 · ét datoformat: »Opdateret: 30. november 2026« |
| 1. dec. 2026 | `GET /sitemap_index.xml` | 200 · lister både `post-sitemap.xml` og `page-sitemap.xml` |
| 30. nov. 2026 | `GET /sitemap_index.xml` og `/post-sitemap.xml` | 200 efter `pt_post_sitemap` blev slået til og Rank Maths sitemap-cache ryddet |

Ikke verificeret endnu: `ads.txt` svarer stadig 404, og der er ingen `ca-pub-…` eller AdSense-script på siderne. 4.4's PageSpeed-måling mangler, og 4.3 er ikke indsendt.
