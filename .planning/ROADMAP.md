# ROADMAP — brygguiden.dk (GSD)

Skrevet 01-12-2026. Ordnet efter forventet værdi. Hver fase er én afgrænset arbejdspakke med en
definition af færdig, som en anden kan tjekke. Punktnumre henviser til `docs/ROADMAP.md`, som
fortsat er den beregnede status.

## Milepæl M1 — Få kladderne i luften

Repoet har sider til alle roadmap-punkter, men de står som kladder. Det eneste, der står mellem
kladderne og WordPress, er en applikationsadgangskode.

| # | Fase | Mål | Færdig når | Hvem |
| --- | --- | --- | --- | --- |
| 01 | `drive-sync-vaern` | Drive-synkroniseringen kan ikke længere overskrive filer i repoet ubemærket. | En kontrol i `tools/verify.py` (eller CI) fejler, når en Drive-sync-commit ændrer roadmap, deployplan, kladdeindeks, push-guard eller FAQ-schema; synkroniseringens retning er dokumenteret | Agent + ejer (sync-opsætningen) |
| 02 | `wp-forbindelse` | WordPress er forbundet via applikationsadgangskode (3.3). | Forbindelsestesten i Command Center består | Ejer |
| 03 | `udrul-kladder` | Kladderne ligger i WordPress som kladder med korrekt brand og schema. | `tools/brygguiden_push.py` har kørt uden `--publish`; stikprøve i WP-admin; ejeren har godkendt første batch | Agent, derefter ejer |

## Milepæl M2 — Samtykke og måling

| # | Fase | Mål | Færdig når | Hvem |
| --- | --- | --- | --- | --- |
| 04 | `samtykke-og-search-console` | Ét Google-certificeret banner og Search Console med sitemap (4.2, 4.3). | »Afvis« virker i privat vindue uden annoncer/sporing; GSC viser sitemap »Lykkedes« | Ejer |
| 05 | `soegeord-og-flow` | De 29 søgeord og *Indholdsmaskinen* kører i Command Center (3.4, 3.5). | Første måling ligger i CC; testkørsel giver en kladde og ingen udgivelse | Ejer + agent |

## Milepæl M3 — Indtægt

| # | Fase | Mål | Færdig når | Hvem |
| --- | --- | --- | --- | --- |
| 06 | `adsense` | AdSense ansøgt, `ads.txt` i roden, forbundet i CC (5.1, 5.2). | `https://brygguiden.dk/ads.txt` → 200 og AdSense viser »Fundet« | Ejer |
| 07 | `affiliate` | Godkendte affiliatelinks på købsguides (5.3–5.5). | `/go/`-links omdirigerer, mærkning synlig, attributter verificeret i HTML | Ejer, derefter agent |
| 08 | `billeder` | Ét mærket AI-billede pr. side (6.4). | Hver side har billede og mærkning | Agent laver, ejer godkender |

## Milepæl M4 — Dag 90

| # | Fase | Mål | Færdig når |
| --- | --- | --- | --- |
| 09 | `dag-90` | Fortsæt-eller-skift-beslutning på målte tal (6.5). | Beslutningen står i `docs/` med GSC-tal og `/go/`-klik |

## Værdirangering — hvorfor denne rækkefølge (01-12-2026)

| Rang | Punkt | Hvorfor |
| --- | --- | --- |
| 1 | Drive-sync-værn | Syv gendannelses-commits på én dag: uden et værn kan næste sync slette arbejdet i alle andre faser. Det er den eneste fase, en agent kan lukke alene i dag. |
| 2 | WordPress-forbindelse | Blokerer al udrulning; én ejerhandling på få minutter. |
| 3 | Samtykke + GSC | Krav før AdSense og før data kan styre noget. |
