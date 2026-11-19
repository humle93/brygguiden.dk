# Roadmap — brygguiden.dk (Kaffeguiden)

**Opdateret:** 19. november 2026 · **Status:** 13 af 38 punkter færdige (34 %) · **Næste:** fase 1 (sitet er på engelsk og kan indekseres)

Brygguiden.dk er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme. Siden tjener på trafik fra Google: først affiliate-provision fra danske kaffebutikker, senere annoncer (AdSense). Hvordan det udrulles, står i [`DEPLOY-PLAN.md`](DEPLOY-PLAN.md).

Procenten er antal færdige punkter delt med alle punkter i tabellerne nedenfor. Et punkt er kun færdigt, når det er målt på det levende site eller kan ses i repoet.

## Status pr. fase

| Fase | Færdig | Status |
| --- | --- | --- |
| 0. Fundament | 8 af 8 | Færdig |
| 1. Dansk indhold og oprydning | 0 af 6 | **Næste — haster** |
| 2. Design | 2 af 5 | I gang |
| 3. Command Center | 2 af 5 | I gang |
| 4. Lancering | 0 af 4 | Venter på fase 1 |
| 5. Indtægt | 0 af 5 | Venter på lancering |
| 6. Vækst og dag 90 | 1 af 5 | Planlagt |
| **I alt** | **13 af 38 (34 %)** | |

## 0. Fundament — færdig

Målt udefra 19. november 2026 (`/wp-json/`, forsiden, `robots.txt`).

| # | Punkt | Status |
| --- | --- | --- |
| 0.1 | Domænet brygguiden.dk købt hos Simply.com | ✓ |
| 0.2 | WordPress installeret og svarer på https | ✓ |
| 0.3 | Navn »Kaffeguiden«, beskrivelse »Find det rigtige kaffegrej« | ✓ |
| 0.4 | Sprog `da-DK` og tidszone Europe/Copenhagen | ✓ |
| 0.5 | Tema GeneratePress + eget child-tema `kaffeguiden` | ✓ |
| 0.6 | Plugins: Rank Math, Complianz, Site Kit, Wordfence, Redirection, Really Simple Security | ✓ |
| 0.7 | Dubletterne rankingCoach, iubenda og MonsterInsights er slået fra | ✓ |
| 0.8 | Sitemap (`/sitemap_index.xml`) og `robots.txt` svarer | ✓ |

## 1. Dansk indhold og oprydning — næste, haster

Sitet er live og indekserbart (`index, follow`), men indholdet er en engelsk skabelon, som ChatGPT lavede: 6 sider (Home, About, Blog, Resources, FAQ, Contact) og 8 indlæg som *»The Ultimate Guide to Choosing Your First Espresso Machine«*. De 14 danske tekster, der er skrevet til siden, er ikke lagt ind.

| # | Punkt | Status |
| --- | --- | --- |
| 1.1 | Slå indeksering fra (`blog_public = 0`), indtil sitet er dansk | ☐ **først** |
| 1.2 | Flyt de 8 engelske indlæg og siderne Home/About/Blog/Resources/FAQ til papirkurven | ☐ |
| 1.3 | Contact → »Kontakt« (`/kontakt/`) på dansk | ☐ |
| 1.4 | Opret siden Guides og de 14 danske kladder fra teksterne (se deployplanen, trin 4) | ☐ |
| 1.5 | Dansk forside, menu og footer | ☐ |
| 1.6 | Applikationsadgangskode »Command Center« til admin-brugeren | ☐ |

## 2. Design

Designbriefen beskriver farver, typografi, skabeloner pr. sidetype og pladser til annoncer og affiliate.

| # | Punkt | Status |
| --- | --- | --- |
| 2.1 | GeneratePress og child-tema installeret | ✓ |
| 2.2 | Dansk sprog på hele sitet (`html lang="da-DK"`) | ✓ |
| 2.3 | Farver, skrift (lokal, ingen Google Fonts) og logo efter briefen | ☐ |
| 2.4 | Genbrugelige blokke: affiliate-linje, produktboks, »Du skal bruge«-boks, FAQ | ☐ |
| 2.5 | Annoncepladser med fast højde (ingen layoutspring, CLS < 0,1) | ☐ |

## 3. Command Center

Command Center (`humle93/command-center`) måler søgeord, crawler sitet, laver kladder og følger AdSense. Kaffeguiden står i dets projektliste (`deploy/projects.seed.json`, v7.38+).

| # | Punkt | Status |
| --- | --- | --- |
| 3.1 | Projektet »Kaffeguiden« med domænet brygguiden.dk findes i Command Center | ✓ (via seed-filen) |
| 3.2 | 7 opgaver til brygguiden i Command Centers Todo (`deploy/todos.seed.json`) | ✓ |
| 3.3 | WordPress forbundet under Moduler → Forbindelser (kræver 1.6) | ☐ |
| 3.4 | De 29 søgeord lagt ind og første måling taget | ☐ |
| 3.5 | Flowet *Indholdsmaskinen* sat op (laver kun kladder) | ☐ |

## 4. Lancering

| # | Punkt | Status |
| --- | --- | --- |
| 4.1 | Kontrol: ingen `[[…]]`-pladsholdere, cookiebanner med »Afvis«, PageSpeed mobil uden røde Core Web Vitals | ☐ |
| 4.2 | Udgiv i rækkefølgen Om, Sådan tester vi, Affiliate, privatlivspolitik, Kontakt, guiderne og til sidst søjlerne | ☐ |
| 4.3 | Slå indeksering til igen (`blog_public = 1`) | ☐ |
| 4.4 | Site Kit forbundet, sitet bekræftet i Search Console og sitemappet sendt | ☐ |

## 5. Indtægt

| # | Punkt | Status |
| --- | --- | --- |
| 5.1 | Konto hos Partner-Ads og ansøgning til kaffebutikkernes programmer | ☐ |
| 5.2 | Konto hos Adtraction (evt. Awin og Daisycon) | ☐ |
| 5.3 | Godkendte links i ThirstyAffiliates som `/go/<navn>/`, sponsored + nofollow, Reklamelink-mærkning | ☐ |
| 5.4 | AdSense-ansøgning ved ca. 10-15 udgivne sider og lidt trafik, `ads.txt` i roden | ☐ |
| 5.5 | AdSense forbundet i Command Center (Sites & AdSense) | ☐ |

## 6. Vækst og dag 90

| # | Punkt | Status |
| --- | --- | --- |
| 6.1 | Søgeordskort for de første 20 sider (OpenSEO, 12. november) | ✓ |
| 6.2 | De 6 manglende af de første 20 sider: søjlerne Espressomaskine og Kaffevægt + 4 sammenligninger | ☐ |
| 6.3 | Nyhedsbrev (tilmelding på siden) | ☐ |
| 6.4 | AI-billeder pr. side efter billedguiden, mærket »Illustration (AI)« | ☐ |
| 6.5 | **Dag 90-beslutning:** fortsæt og skalér, eller skift niche. Krav: placering 4-30 på mindst 10 søgeord og de første klik på `/go/` | ☐ |

## Regler for indholdet

1. **Dansk.** Intet oversættes til engelsk; en engelsk udgave er et særskilt projekt med eget domæne.
2. **Ingen opdigtede tests, priser eller specifikationer.** Udstyrssiderne er *købsguides*, fordi ejeren ikke har udstyret selv.
3. **Affiliate-mærkning** øverst på sider med links (markedsføringsloven).
4. **Kladder først.** Intet udgives uden ejerens ja.

## Kilder

- Plan, søgeordskort og de første 20 sider: [`kaffeguiden-plan-2026-11-12.md`](https://github.com/humle93/steamgears-site/blob/main/docs/library/kaffeguiden-plan-2026-11-12.md)
- Hvorfor kaffe: [`affiliate-niche-plan-2026-11-12.md`](https://github.com/humle93/steamgears-site/blob/main/docs/library/affiliate-niche-plan-2026-11-12.md)
- Opsætning med script: [`kaffeguiden-opsaetning-2026-11-12.md`](https://github.com/humle93/steamgears-site/blob/main/docs/library/kaffeguiden-opsaetning-2026-11-12.md)
- Billedguide: [`kaffeguiden-billeder-2026-11-12.md`](https://github.com/humle93/steamgears-site/blob/main/docs/library/kaffeguiden-billeder-2026-11-12.md)
