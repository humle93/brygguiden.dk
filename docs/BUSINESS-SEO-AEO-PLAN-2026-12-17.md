# Brygguiden.dk — forretning, keywords og AEO

**Dato:** 17/12 2026 · **Sprog:** dansk · **Model:** affiliate + AdSense · **Publicering:** draft-first.

## Forretningsplan

Brygguiden hjælper danske hjemmebryggere med udstyr, brygmetoder og beregnere. Indtægten skal komme fra affiliate-links på købsguides og AdSense på nyttige informationssider. Der er intet lager eller egen webshop. Affiliate-links skal være verificerede, mærket synligt over folden og bruge `rel="sponsored noopener noreferrer"`; ingen uprøvede varer kaldes bedst i test.

Det aktuelle repository indeholder 63 forbrugerkladder og tre værktøjer; planstatus siger, at værktøjerne er bygget lokalt, men endnu ikke verificeret live. Livekontrollen 15/12 fandt 91 sitemap-URL'er, alle 200, og en redirect/canonical-afvigelse for `/om-kaffeguiden/`. 21 af 29 nøgleord er importeret i Command Center, men målingerne står tomme; GSC er ikke forbundet. WordPress-forbindelsen svarede 401 den 15/12. Se [`ROADMAP.md`](ROADMAP.md) og [`UNIFIED-90-DAY-EXECUTION-PLAN.md`](UNIFIED-90-DAY-EXECUTION-PLAN.md).

**Næste milepæle:** (1) få WordPress/MCP-forbindelse og GSC målt, (2) afklar fem søgeords-URL'er med 404 og de tre sider uden præcist match, (3) udrul beregnere efter backup og mobil/desktop-test, (4) verificér affiliate-programmer, destinationslinks og tracking, (5) vurder AdSense efter samtykke- og indholdsgates. Publicér ikke kladder automatisk.

**Økonomi:** ingen omsætning eller konverteringsrate er bekræftet i denne plan. Rapportér månedligt sessioner, købsguidevisninger, affiliate-udgående klik, godkendte salg, kommission, annoncevisninger og RPM. Indtægtsformel: `affiliate clicks × bekræftet conversion rate × gennemsnitlig kommission + annoncevisninger / 1000 × faktisk RPM`. Udfyld kun med netværks-/GA4-tal.

## Keyword-kort og indholdsprioritet

Den kanoniske seed er [`deploy/keywords-29.json`](../deploy/keywords-29.json). Den rummer kommercielle og informative intentioner; `volume_tier` er en grov prioritering, ikke en dokumenteret månedlig volumen. Seneste dokumenterede måling 15/12: 21 af 29 importerede, men endnu ingen rangeringsdata.

| Klynge | Primær side fra seed | Intention | Redaktionel opgave |
|---|---|---|---|
| Espressomaskine | `/espressomaskine/` | Kommerciel | Sammenlign behov, kværn, workflow og dokumenterede specifikationer |
| Kaffemaskine med kværn | `/kaffemaskine-med-kvaern/` | Kommerciel | Afklar hvem integreret kværn passer til; tydelig sammenligning |
| Kaffekværn | `/espressokvaern/`, `/kaffekvaern-til-filterkaffe/`, `/manuel-kaffekvaern/` | Kommerciel | Hold espresso/filter/manuelt adskilt; intern linkning mellem valgene |
| Brygmetoder | `/pour-over/`, `/stempelkande/`, `/aeropress/`, `/mokkakande/`, `/cold-brew/` | Informativ | Opskrifter med gram, vand, tid og udbytte; kun tal testet eller kildebelagt |
| Sammenligninger | `/sage-barista-express-vs-delonghi-dedica/`, `/stempelkande-vs-pour-over/` | Kommerciel/informativ | Brug datostemplede specifikationer og klar forskel i brugerbehov |
| Værktøjer | Kaffe-beregner, udstyrs-finder, abonnement-sammenligner | Hjælpeværktøj | Forklar input, beregning, begrænsninger og næste relevante guide |

## AEO-brief

- Første 2–3 sætninger besvarer præcist sidens danske hovedspørgsmål; fortsæt med begrundelse, valgkriterier og begrænsninger.
- Købsguides viser affiliate-oplysningen før første kommercielle link. Skeln tydeligt mellem producentdata, redaktionel vurdering og reel egen test.
- Beregnere forklarer formlen og enhederne synligt, så svaret kan efterprøves.
- Tilføj FAQ kun hvor den besvarer forskellige reelle spørgsmål. FAQPage-markup er ikke et krav for AEO og skal følge Googles aktuelle regler.
- Brug forfatteren **Kaffeguiden Redaktionen**; påstande om test skal have dokumenteret testlog og egne fotos.

## Måling og gates

Mål hver måned: GSC query→page, clicks, impressions, CTR, position; Command Center rank-tracking; affiliate udgående klik og netværksrapporter; consent-sikker GA4; AdSense RPM når godkendt. Sammenlign først efter en fuld afklaret periode. Stop/ændr ikke URL'er for lavt volumen alene.

**Kilder:** `docs/ROADMAP.md` livekontrol 15/12; `deploy/keywords-29.json`; `docs/UNIFIED-90-DAY-EXECUTION-PLAN.md`; Google Search Central [AI guidance](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide).

## 90-dages beslutning

- **Dag 0–30:** få GSC/Command Center-måling, ret query→URL-afvigelser og kontroller WP/MCP-adgang; mål værktøjerne live før de tæller som forretningsaktiv.
- **Dag 31–60:** gennemgå de eksisterende købsguides med synlighed, verificér netværk/redirects og mål affiliate-klik. Ingen nye produkter eller priser uden kilder.
- **Dag 61–90:** opgør kommission, affiliate-clicks og annonce-RPM. Brug kun den oprindelige kill switch — 0 kr. efter 20 kerneguides + Udstyrs-finder trods indeksering og trafik — når begge forudsætninger er dokumenteret. Ellers fortsæt målingen eller hold.
