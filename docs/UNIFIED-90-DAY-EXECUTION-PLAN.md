# Fælles eksekveringsplan — Brygguiden.dk

**Version:** 1.1  
**Dato:** 10. december 2026  
**Status:** Tre interaktive værktøjer bygget og verificeret i repoet; live WordPress-udrulning og eksterne konti afventer udførelse og verifikation  
**Kildegrundlag:** Det oprindelige *90-Dages Roadmap — Brygguiden.dk* (uge 1–12), `docs/ROADMAP.md`, `docs/DEPLOY-PLAN.md` og kontrol af det offentlige website 29. november 2026 (samt repo-leverance 10. december 2026).

> Denne fil samler de to eksisterende planer. Den erstatter ikke de oprindelige succeskriterier og markerer ikke opgaver som udført alene, fordi de er beskrevet, kodet eller planlagt. WordPress-ændringer udføres via Command Center/Novamira MCP, ikke i dette dokumentationsrepository. Publicering sker fortsat som kladde, indtil ejeren har godkendt den.

## 1. Målet for 90 dage

Ved afslutningen af uge 12 skal følgende kunne dokumenteres:

1. 20 kommercielle kerneartikler publiceret.
2. Tre interaktive værktøjer i drift og testet på mobil og desktop:
   - Udstyrs-finderen: `/udstyrs-finder/` (`drafts/nye-sider/udstyrs-finder.html` — bygget og testet i repoet, **ikke live på WordPress endnu**)
   - Kaffe-økonomiberegneren: `/kaffe-beregner/` (`drafts/nye-sider/kaffe-beregner.html` — bygget og testet i repoet, **ikke live på WordPress endnu**)
   - Kaffeabonnement-sammenligneren: `/kaffeabonnement-sammenligner/` (`drafts/nye-sider/kaffeabonnement-sammenligner.html` — bygget og testet i repoet, **ikke live på WordPress endnu**)
3. Affiliate-links og kliksporing for de 15 prioriterede produkter.
4. Pinterest-distribution med 20–30 planlagte pins og målbar henvisningstrafik.
5. E-mail capture på værktøjerne.
6. Dokumenteret CRO-resultat, organisk/GEO-status og 90-dages økonomi: klik, konverteringsrate, kommission og RPM.
7. En begrundet Go/No-Go-beslutning.

**Kill-switch fra originalplanen:** Hvis 20 købsguides og Udstyrs-finderen efter 90 dage giver 0 kr. i kommission trods indeksering og trafik, parkeres projektet. Beslutningen skal baseres på rapporter og dokumenteret trafik/indeksering — ikke antagelser.

## 2. Sådan holdes planerne adskilt og synkroniseret

Der findes to komplementære planer med forskellige formål:

- **90-dages forretningsplanen** (dette dokument): uge 1–12, 20 kommercielle artikler, tre værktøjer, Pinterest, e-mail, CRO, GEO og indtægtsbeslutning.
- **Den tekniske repository-roadmap** (`ROADMAP.md`): tekniske/operationelle kontrolpunkter fordelt på fundament, dansk indhold, design/CWV, Command Center, AdSense, indtægt og vækst. Antallet af punkter og hvor mange der er færdige beregnes af `tools/roadmap_status.py` ud fra filens statusmarkeringer og gentages ikke her.

Den tekniske roadmap er en afhængigheds- og driftsliste; den er ikke en erstatning for ugeplanens kommercielle leverancer. Begge skal opdateres, når en leverance er verificeret. En opgave i den ene plan lukker ikke automatisk en tilsvarende opgave i den anden.

### Mapping mellem de to planer

| 90-dages leverance | Teknisk roadmap / deployplan | Afhængighed og bevis |
|---|---|---|
| Uge 1: Partner-Ads, Adtraction, top-15 links, GSC, kliktracking, cookie-samtykke | ROADMAP 1.4–1.6, 4.2–4.3, 5.3–5.5; DEPLOY-PLAN trin 1, 4 og 5 | Kontoadgang/godkendelser, fungerende links, samtykke-test, GSC-ejerskab og målte testklik |
| Uge 2: Udstyrs-finder og Kaffe-økonomiberegner live | Command Center 3.3–3.5; design/blokke 2.4–2.5 | **Repo-status (10/12):** Kladder + statisk byg + unit tests grønne. **Afventer live:** WP-udrulning, menulinks og mobil/desktop-test på `brygguiden.dk` |
| Uge 3–4: Artikler 1–10, .bg-brew-box, FAQPage JSON-LD | Indhold 1.1–1.3 og vækst 6.2–6.4 | 10 publicerede URL'er, indholdskontrol, strukturerede data og interne links |
| Uge 5: Abonnement-sammenligner | Design/blokke 2.5 og Command Center 3.5 | **Repo-status (10/12):** Kladde + filtre for ristning, pris/kg og interval bygget og testet i repo. **Afventer live:** WP-udrulning og funktionstest på live-URL |
| Uge 6: Artikler 11–15, X vs. Y | Vækst 6.2 og indhold 4.1 | Fem publicerede sammenligninger med dokumenterede data og affiliate-markering |
| Uge 7: 20–30 Pinterest-pins | Vækst 6.3–6.4 (supplerende distributionsspor) | Publiceringsplan, pin-URL'er og henvisningsdata |
| Uge 8: Artikler 16–20 og e-mail capture | Indhold 1.x, blokke 2.5 og Command Center 3.5 | 20 kommercielle artikler live; formularens tilmelding og samtykke testet |
| Uge 9–10: GSC-baseret CRO | AdSense/indeksering 4.3–4.4 og indtægt 5.x | Baseline, fem prioriterede sider, dokumenterede CTA/placeringseksperimenter og CTR før/efter |
| Uge 11: GEO / AI Overviews og dagspriser i products.json | Vækst 6.1–6.5 | Kildedokumenteret søgeordsanalyse, opdaterede produktdata og synlighedsobservationer |
| Uge 12: 90-dages regnskab og Go/No-Go | Vækst 6.5 og indtægt 5.x | Partner-Ads/Adtraction-rapporter, GSC/GA4, kommission, CTR, konverteringsrate og RPM |

## 3. Status ved konsolidering og opdateringer

Status herunder skelner mellem repo-leverancer (kladder, statisk byg, tests) og verificeret live-drift på `brygguiden.dk`. "Ikke verificeret" betyder, at der ikke foreligger tilstrækkeligt bevis på det levende site.

### Verificeret i repoet (opdateret 10. december 2026)

- Repositoryets tekniske roadmap-fremskridt beregnes ud fra statusmarkeringerne i `docs/ROADMAP.md` (værktøj: `tools/roadmap_status.py`) og gengives ikke her, så de to filer ikke kan modsige hinanden. Dette er repositoryets egen optælling, ikke en samlet procent for 90-dages roadmap'et.
- Den tekniske roadmap angiver fundamentet (fase 0) som færdigt.
- Den tekniske roadmap angiver over 20 danske guides/købsguides som publiceret.
- **Tre interaktive værktøjer bygget i repoet (10. december 2026 — ikke live på WordPress):**
  - `drafts/nye-sider/udstyrs-finder.html` (`/udstyrs-finder/`), `drafts/nye-sider/kaffe-beregner.html` (`/kaffe-beregner/`) og `drafts/nye-sider/kaffeabonnement-sammenligner.html` (`/kaffeabonnement-sammenligner/`) er skrevet som tilgængelige danske HTML/CSS/JS-værktøjer (949–1.013 ord ekskl. `<script>`), udstyret med unikke SVG-figurer, OG WebP-billeder, `FAQPage` JSON-LD og interne links (inkl. fra `/guides-oversigt/`).
  - Bygget og verificeret med `python3 tools/build_site.py --check` (63 statiske sider, 0 fejl), `python3 tools/brygguiden_faq_schema.py --check` og `python3 tools/verify.py` (19/19 unit tests inkl. HTML-tilgængelighed og Node JS-adfærdstest).
  - **Vigtigt forbehold:** Siderne ligger kun i repoet og det statiske byg (`site/`); de er **endnu ikke pushet eller publiceret til live WordPress** (`https://brygguiden.dk`), og `assets/brygguiden-adsense.css` skal synkroniseres til child-temaet, når værktøjerne udrulles.

### Verificeret eller observeret på live-sitet (29. november 2026)

- Offentlige sidekontroller viste publicerede kommercielle guider og sammenligninger samt affiliate-oplysning på kontrollerede artikler.
- Mindst to kontrollerede `/go/`-links viderestillede til KitchenOne med Partner-Ads-parametre. Det dokumenterer ikke alle top-15 links eller kommissionsregistrering.
- De kontrollerede adresser `/udstyrs-finder/` og `/kaffe-beregner/` returnerede 404 ved kontrollen (og værktøjerne er endnu ikke udrullet til live WordPress pr. 10. december 2026).
- `/ads.txt` returnerede 404 ved kontrollen 29. november (senere rettet live 9. december til `pub-3051998776166018`; repoets `assets/ads.txt` er synkroniseret read-only 10. december 2026).
- Kontakt-siden svarede, men footer/navigation skal kontrolleres særskilt for det krævede link.
- Repositoryet indeholder plan, dokumentation og designmateriale; WordPress-kernen og live-indholdet ligger ikke i dette repository.

### Afventer verifikation

- Partner-Ads- og Adtraction-konti, programgodkendelser og top-15-produktdækning.
- GSC-verifikation, sitemap-indsendelse, indeksering og klikdata.
- Cookie/CMP-kompatibilitet og korrekt afvisningsmulighed.
- Live WordPress-udrulning, CSS-synkronisering, menulinks og live mobil-/desktop-funktionstest af alle tre interaktive værktøjer (`/udstyrs-finder/`, `/kaffe-beregner/`, `/kaffeabonnement-sammenligner/`).
- Præcist antal af de 20 kommercielle artikler, som matcher originalplanens definerede kerneartikler. Generelle guides tæller ikke automatisk med.
- Pinterest-pins, planlægning, e-mail capture og tilmeldinger.
- AdSense-ansøgning/godkendelse, annoncevisninger og RPM.
- GA4, Core Web Vitals og CRO-resultater.
- Faktisk kommission og konverteringsrate.

**Procentregel:** Den tekniske roadmap-procent findes ét sted: beregnet af `tools/roadmap_status.py` ud fra statusmarkeringerne i `docs/ROADMAP.md`. Den gentages og genberegnes ikke her. Opret ikke en samlet 90-dages procent, før hver uge-leverance har en entydig accepttest og dokumenteret status.

## 4. Ugeplan og acceptkriterier

### Fase 1 — Fundament, værktøjer og første salgsklarhed (dag 1–30)

| Uge | Leverance | Acceptkriterium / bevis | Blokeringer |
|---|---|---|---|
| 1 | Verificér Partner-Ads og Adtraction; indsæt links i `products.json`; aktivér GSC, kliktracking og cookie-samtykke | Alle top-15 produkter har aktive sporingslinks; testklik kan genfindes i rapport; GSC og samtykke er verificeret | Partnergodkendelser, kontoadgang, CMP-konfiguration |
| 2 | Publicér Udstyrs-finder og Kaffe-økonomiberegner; tilføj hovedmenu-links (**Status: I gang — bygget i repoet 10/12, ikke live på WP**) | Begge live på mobil/desktop; testcases for input, output, fejl og tomme felter består | WordPress/MCP-udrulning af kladder + `.bg-tool`-CSS til live-site og hovedmenu |
| 3 | Publicér kommercielle artikler 1–5: kværne, fuldautomatiske/semi-automatiske maskiner, Sage-sammenligning og kaffeabonnementer | Fem publicerede URL'er; .bg-brew-box og FAQPage JSON-LD kontrolleret; GSC-inspektion foretaget | Faktakontrol, produktdata, indeksering |
| 4 | Publicér artikler 6–10: maskine med kværn, håndkværn, kapsler vs. bønner, mælkeskummer, vandfilter/afkalkning | 10 kerneartikler live; interne links til værktøjer; første affiliate-klik dokumenteret | Værktøjer, tracking og affiliate-dækning |

**Fase 1-gate:** Fortsæt først, når de to værktøjer kan bruges på live-sitet, 10 kerneartikler er publiceret, og måling af affiliate-klik er testet. Hvis en gate ikke består, registreres blocker og ejerbeslutning; den må ikke markeres grøn.

### Fase 2 — Trafikmotor og skalering (dag 31–60)

| Uge | Leverance | Acceptkriterium / bevis | Blokeringer |
|---|---|---|---|
| 5 | Byg og deploy Kaffeabonnement-sammenligneren (**Status: I gang — bygget i repoet 10/12, ikke live på WP**) | Filtre for ristningsgrad, pris pr. kg og leveringsinterval fungerer; alle tre værktøjer live på mobil/desktop | WordPress-udrulning af `/kaffeabonnement-sammenligner/` og live funktionstest |
| 6 | Publicér artikler 11–15: fem købsintente X vs. Y-dueller mellem populære maskiner/kværne | 15 kerneartikler publiceret og kvalitetstjekket | Sammenlignelige specifikationer og kildegrundlag |
| 7 | Opret og planlæg 20–30 Pinterest-pins | Pin-liste med destinations-URL, planlagt/publiceret status og første henvisningsmåling | Pinterest-adgang, kreativt materiale og tracking |
| 8 | Publicér artikler 16–20; tilføj simpel mail capture på værktøjerne | 20 kerneartikler live; tilmelding, samtykke og bekræftelsesflow testet | E-mail-platform, privatlivstekst og formularintegration |

**Fase 2-gate:** Alle tre værktøjer og 20 kerneartikler skal være live. Pinterest-planen skal kunne efterprøves, og e-mail capture skal gennemføre en testtilmelding.

### Fase 3 — Data, CRO og Go/No-Go (dag 61–90)

| Uge | Leverance | Acceptkriterium / bevis | Blokeringer |
|---|---|---|---|
| 9–10 | Find de fem sider med flest visninger/klik i GSC; flyt tabeller og købsknapper højere op; test CTA'er | Baseline og ændringer dokumenteret; udgående affiliate-CTR målt før/efter | Tilstrækkelige GSC- og klikdata |
| 11 | GEO-optimering mod søgninger, der udløser AI Overviews; skærp .bg-brew-box; opdatér dagspriser i `products.json` | Ændringer med kildegrundlag; produktpriser og dato for kontrol registreret; synlighed observeret | Pålidelige priser og søgeords-/SERP-data |
| 12 | Opgør affiliate-klik, konverteringsrate, kommission og RPM; træf beslutning | Regneark/rapport med datakilder, periode og beregninger; Go/No-Go-beslutning begrundet | Partnernetværksrapporter, GSC/GA4 og indtægtsdata |

**Go/No-Go:** Skalér med næste 20 artikler og risteri-aftaler, hvis data understøtter det. Parkér projektet, hvis kill-switch-kriteriet fra originalplanen er opfyldt. Hvis data er utilstrækkelige, er resultatet "forlæng måleperioden" — ikke et opdigtet Go.

## 5. Tværgående tekniske afhængigheder

Rækkefølgen nedenfor er vigtig; den forhindrer, at trafik og indhold bygges oven på et uafprøvet fundament.

1. **WordPress-adgang:** Novamira/WordPress-forbindelse og Command Center-adgang skal testes. Repository-roadmap punkt 3.3.
2. **Brand og tillid:** Kontakt-side og footerlink, konsekvent Brygguiden-brand, korrekt forfatter og ét datoformat. ROADMAP 1.4–1.6.
3. **Design og genbrug:** CSS deployes og verificeres på live-sitet; genbrugelige blokke til affiliate, produkt, udstyr og FAQ. ROADMAP 2.4–2.5.
4. **Samtykke og måling:** CMP med tydelig Afvis-funktion, GSC/Sitemap og kliksporing før trafik-/CRO-konklusioner. ROADMAP 4.2–4.3.
5. **Affiliate-drift:** Godkendte netværk, aktive destinationer, `sponsored nofollow`, tydelig reklamemarkering og rapporteret testklik. ROADMAP 5.3–5.5.
6. **Indhold og indeksering:** Dansk, faktatjekket indhold; ingen opdigtede tests/priser/specifikationer; kladder først; interne links, FAQ og strukturerede data.
7. **AdSense:** `ads.txt`, ansøgning, annonceopsætning og kontrol af CLS/Core Web Vitals. ROADMAP 4.4 og 5.1–5.2.

## 6. Ugentlig driftsrytme

- **Mandag (30 min):** GSC — nye indekserede sider, klikudvikling og tekniske fejl.
- **Onsdag (15 min):** Partner-Ads/Adtraction — klikrapporter, programstatus og kontrol/opdatering af pris/lager i `products.json`.
- **Fredag (30 min):** Backup af kode og indhold til GitHub og Google Drive; planlæg næste uges pins/artikler.

Hver kontrol skal notere dato, periode, kilde, resultat, eventuelle fejl og næste handling. Manglende adgang markeres som blocker, ikke som gennemført.

## 7. Definition af færdig

En leverance kan kun sættes til **færdig**, når alle relevante kriterier er opfyldt:

- URL eller konkret artefakt er angivet.
- Live-funktion er testet på mobil; desktop testes også for værktøjer.
- Testresultat eller rapport er gemt/linket.
- Afhængigheder og fejl er lukket eller eksplicit accepteret.
- Kladde/publiceringsstatus er tydelig; ingen automatisk publicering.
- Både denne plan og den relevante tekniske roadmap er opdateret.

Brug kun disse statusværdier: `Ikke startet`, `I gang`, `Blokeret`, `Afventer verifikation`, `Færdig`. Status skal have dato og bevis.

## 8. Beslutninger og adgang, der kræves

Følgende er eksterne adgangs-/ejerafhængigheder og må ikke antages:

- Login/godkendelse til Partner-Ads og Adtraction.
- Google Search Console og GA4-adgang.
- Pinterest-konto og eventuel planlægningsintegration.
- Valg af e-mail-platform og godkendelse af formular-/samtykkeflow.
- Godkendelse af WordPress-ændringer og publicering af kladder.
- AdSense-kontoens status og godkendelse.

Ingen af disse afhængigheder må løses ved at opfinde credentials eller markere et eksternt trin som færdigt.

## 9. Relaterede dokumenter

- [Teknisk roadmap](ROADMAP.md)
- [Deployplan for AdSense og monetisering](DEPLOY-PLAN.md)
- [AdSense CSS](../assets/brygguiden-adsense.css)
- [Command Center](https://github.com/humle93/command-center)
- Kildeplan: *90-Dages Roadmap — Brygguiden.dk* (brugerleveret PDF, 2 sider, uge 1–12; ikke i repoet)

---
**Vedligeholdelse:** Opdatér status efter hver ugentlig kontrol. Bevar originalplanens mål og succeskriterier; registrér ændringer som eksplicitte beslutninger i stedet for at overskrive dem stiltiende.
## Strategiopdatering · 17. december 2026

Den tværgående business/SEO/AEO-plan er samlet i [`BUSINESS-SEO-AEO-PLAN-2026-12-17.md`](BUSINESS-SEO-AEO-PLAN-2026-12-17.md). Den afløser ikke ugeplanens acceptkriterier. Seneste verificerede livekontrol og de konkrete ejergates står fortsat i [`ROADMAP.md`](ROADMAP.md); GSC og affiliateindtægt må ikke markeres målt uden kildedata.

