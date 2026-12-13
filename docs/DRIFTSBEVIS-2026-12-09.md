# Historiske driftsbeviser og afstemning — 9. december 2026

**Afstemning:** 13. december 2026. **Kilder:** [PR #7](https://github.com/humle93/brygguiden.dk/pull/7) (head `81a844137464e1dea26629da35ede45c381d3025`) og [PR #8](https://github.com/humle93/brygguiden.dk/pull/8) (head `3171956026e760e21030fc9aaabeb79bbd403dae`). Nedenstående er historiske observationer rapporteret i disse PR'er, ikke en ny live-verifikation. Nyere kode, roadmap og sikkerhedsgates på main har forrang. Ingen WordPress-, konto-, publicerings- eller betalingshandlinger blev udført i denne afstemning.

## Afstemning af de gamle grene

| Emne | Rapporteret 9/12 | Status og næste læsekontrol |
| --- | --- | --- |
| 5.1 ads.txt | Publisher-linje i roden | Repo-paritet allerede løst 10/12. AdSense-status Fundet/Godkendt er ikke bevist af filen. |
| 5.3 Partner-Ads | Tre programmer: Freehand Coffee Club, KitchenOne og Kaffekoncept | Bekræft de aktive programmer i ejerens konto; Adtraction er en separat opgave (5.4). |
| 5.5 Affiliate-links | 30 publicerede ThirstyAffiliates-links (9 + 17 + 4), rel sponsored/nofollow og rapporteret 302 | Kontrollér aktuelle links, destination, reklamemarkering og testklik i autoriseret miljø; ingen automatisk omdirigerings- eller linkændring. |
| 4.2 CMP | Dansk Complianz EU opt-in, Consent Mode v2 denied som standard, WP Consent API og Site Kit-samtykke; Cookiepolitik (EU) | Ingen dokumentation for certificeret TCF-CMP og fungerende Afvis. Afvent ejerens konto og browserbevis; intet køb er godkendt. |
| 4.3 GSC | Site Kit rapporteret forbundet til GSC/GA4 | Bekræft property og sitemapstatus i Search Console. |
| 3.3 Command Center | WordPress havde applikationsadgangskoder | Bekræfter ikke den konkrete Command Center-forbindelse. Gennemfør read-only preflight for brygguiden.dk. |
| 4.4 SEO | Audit af 50 URL'er: 0 kritiske fund, 37 lange titler, 25 lange beskrivelser. 75 forslag til metadata rapporteret håndteret | Historiske tal; genmål uden betalt audit. CWV blev ikke målt. |

Kilder til de gamle SEO-forslag og data: [audit](https://github.com/humle93/brygguiden.dk/blob/81a844137464e1dea26629da35ede45c381d3025/docs/SEO-AUDIT-2026-12-09.md), [SEO-forslag](https://github.com/humle93/brygguiden.dk/blob/81a844137464e1dea26629da35ede45c381d3025/docs/SEO-FORSLAG-2026-12-09.md), [produktdata](https://github.com/humle93/brygguiden.dk/blob/81a844137464e1dea26629da35ede45c381d3025/data/products.json). De er ikke aktuelle priser eller en ny godkendelse af ændringer.

## De tre interaktive værktøjer: risiko for dubletter

PR #7 rapporterer, at udstyrsfinder, kaffeberegner og abonnementssammenligner var publiceret 9/12 fra en ældre implementering i `vaerktoejer/`. Main indeholder tre nyere kladder fra 10/12 i `drafts/nye-sider/` og en anden slug for abonnementssammenligneren. De to observationer kan begge være korrekte, men betyder ikke, at den nyere version er udrullet.

Før Fase 2/3 kan fortsætte:

1. Slå både `udstyrs-finder`, `kaffe-beregner`, `abonnement-sammenligner` (ældre) og `kaffeabonnement-sammenligner` (main) op i WordPress som læsning af sider/indlæg. Registrér præcis slug, type, ID og status; adskil 404 fra manglende adgang.
2. Sammenhold indholdsversion og eksisterende kanonisk URL med de nyere kladder. Ved tvetydighed: blokér import for det pågældende værktøj. Opret ikke en dublet eller ændr eksisterende publiceret indhold.
3. Bevar `drafts/nye-sider/` som nuværende kilde. En eventuel slugmigration, redirect, kladdeopdatering eller publicering er en separat godkendt handling. Kør mobil/desktop-funktionstest, schema- og linkkontrol efter godkendelse.

## Merge-beslutning

Den gamle PR #7 har ud over ads.txt og roadmap også et parallelt sæt værktøjer, historiske priser og metadataforslag. PR #8 er en stacked PR oven på den gamle gren. En direkte merge eller blind konfliktløsning ville kunne genindføre forældede driftsguides, status- og værktøjsantagelser. Overfør derfor de historiske beviser her og i roadmap, ikke den ældre kode eller de statiske priser. Bevar de gamle PR'er og deres commits som kilder, indtil uafklarede funktionelle forskelle er gennemgået.

Roadmap-status og fasegates ændres ikke uden ny dokumentation. De gældende rammer er kladde først, ingen automatisk publicering, AdSense/affiliate og gratis OpenRouter til tekst; ingen nye AI-billeder, MWAPI, webshop eller udgifter.

## GSD Next

- [ ] Gennemfør read-only WordPress/Command Center-preflight med projektdomæne brygguiden.dk og eksisterende godkendt adgang.
- [ ] Match værktøjer og 39 eksisterende pin-aktiver uden upload, publicering eller dubletter; separat match af de historiske 23 køposter.
- [ ] Bekræft de 29 søgeord i Command Center; ingen måling via betalt API.
- [ ] Verificér affiliate og CMP/GSC; indhent særskilt godkendelse før ændringer. Opdatér først statusmarkeringer, når kriterierne i den nuværende GSD-plan er dokumenteret.
