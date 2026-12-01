# REQUIREMENTS — brygguiden.dk

Nummereret, så planer og verifikation kan pege på dem. Status: open / met / dropped.
Punktnumre (fx 3.3) henviser til `docs/ROADMAP.md`.

## Fundament

- REQ-1 Sitet svarer på https med dansk sprog, child-tema og korrekt brand. **met** (roadmap fase 0–2)
- REQ-2 Sitemap og `robots.txt` svarer. **met** — `/sitemap_index.xml` → 200 (01-12-2026)
- REQ-3 Kontakt- og tillidssider er live og linket i footeren. **met** — `/kontakt/` → 200 (01-12-2026)

## Indhold

- REQ-4 Alle kladder i `drafts/` er rullet ud til WordPress som kladder og godkendt af ejeren før udgivelse. **open** — kræver WordPress-forbindelsen (3.3)
- REQ-5 Hver hovedguide har FAQPage-schema, 3–5 interne links og mindst 800 ord. **met i repoet** (kontrolleret af `tools/verify.py`); live ikke målt
- REQ-6 Hver side har et billede mærket »Illustration (AI)« (6.4). **open, ejerens ja**

## Drift og datasikkerhed

- REQ-7 Google Drive-synkroniseringen må ikke overskrive repoets indhold. **open** — 01-12-2026 krævede syv »Gendan … efter Drive-syncen«-commits (roadmap, deployplan, kladdeindeks, push-guard og tre FAQ-schemaer)
- REQ-8 Det statiske spejl på GitHub Pages konkurrerer ikke med brygguiden.dk i søgning. **met** — forsiden bærer `canonical` til `https://brygguiden.dk/` (01-12-2026); de øvrige sider er ikke stikprøvet

## Måling og samtykke

- REQ-9 Google-certificeret CMP (TCF v2.2) med virkende »Afvis« og kun ét banner (4.2). **open, ejer**
- REQ-10 Search Console bekræftet og sitemap indsendt (4.3). **open, ejer**

## Indtægt

- REQ-11 AdSense-ansøgning sendt og `ads.txt` i roden (5.1). **open** — `https://brygguiden.dk/ads.txt` → 404 (01-12-2026)
- REQ-12 AdSense forbundet i Command Center (5.2). **open**
- REQ-13 Mindst ét affiliateprogram godkendt (Partner-Ads / Adtraction) og links som `/go/<navn>/` med `sponsored nofollow` og Reklamelink-mærkning (5.3–5.5). **open, ejer**

## Beslutning

- REQ-14 Dag 90-beslutning taget på data: placering 4–30 på mindst ti søgeord og første klik på `/go/` (6.5). **open**
