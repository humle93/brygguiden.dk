# Afstemning af ældre PR'er — 2026-12-13

Denne note bevarer historiske observationer fra PR #4, #7 og #8 uden at genindføre gamle kladder, forældede AI-krav eller antage at live-konfigurationen fortsat er uændret. Observationerne nedenfor er rapporteret i PR'erne; de er ikke nye live-målinger.

| Krav | Rapporteret observation | Manglende aktuelt bevis |
| --- | --- | --- |
| 4.2 / COMP-01 | PR #8, 9. december: Complianz EU opt-in, Consent Mode v2 med denied som standard, WP Consent API og Site Kit-samtykke; Cookiepolitik (EU), side-ID 568. | Kontroller certificering, ét banner og faktisk netværksadfærd ved afvisning. Ingen køb uden godkendelse. |
| 4.3 / COMP-02 | PR #4, 2. december: Site Kit rapporteret forbundet til GSC; sitemap returnerede HTTP 200. | GSC's indsendelsesstatus og den valgte property skal verificeres særskilt. |
| 4.4 / COMP-03 | PR #4, 2. december: ingen pladsholdere i 39 publicerede indlæg; mobil Lighthouse (lab) forsiden 94, kaffekvaern 85. Ingen CrUX-feltdata. | Aktuel mobilmåling, faktisk feltdata hvis tilgængelige og fuld live-URL-inventar; lab alene er ikke fuld CWV-verifikation. |
| 5.3 / MON-03 | PR #4 og #7: Partner-Ads, KitchenOne, Freehand og Kaffekoncept rapporteret godkendt. | Aktuel godkendelsesstatus; Adtraction er et separat åbent spor. |
| 5.5 / MON-04 | PR #7, 9. december: 30 publicerede ThirstyAffiliates-links (9 Freehand, 17 KitchenOne, 4 Kaffekoncept), rapporteret sponsored/nofollow. PR #4 rapporterede redirects og reklamemarkering 2. december. | Entydig destination, synlig reklamemarkering og verificeret kliksporing. Undgå kunstige affiliate-klik. |
| 6.6 / publiceringsgate | PR #4 rapporterede 14 planlagte indlæg, ID 380–393, til 18.–31. december. | Kontrollér aktuelle WP-statusser og godkendelsesbeviser read-only. Planlagt publicering må ikke antages godkendt; eventuelle statusændringer kræver eksplicit livegodkendelse. |

## Bevar nyere main

- PR #7 indeholder en separat ældre implementering af tre værktøjer. Main har nu de kanoniske kladder i `drafts/nye-sider/`: udstyrs-finder, kaffe-beregner og kaffeabonnement-sammenligner. Kopiér ikke de gamle `vaerktoejer/`-byg eller produktdata ukritisk; sammenlign funktioner, kilder, priser og links særskilt.
- `assets/ads.txt` er allerede synkroniseret og dækket af main's tests. AdSense UI-status afventer stadig bevis.
- PR #4's krav om nye AI-nøgler er erstattet af den flettede PR #11. Bevar gratis OpenRouter til tekst, eksisterende billeder, ingen MWAPI, draft-first og ingen livepublicering uden godkendelse.
- Ingen checklistemarkeringer ændres på baggrund af denne note. Ingen af de ældre PR'er lukkes eller flettes, før de unikke leverancer er vurderet.

## Kilder

- [PR #4 – historiske affiliate-, CWV- og batchobservationer](https://github.com/humle93/brygguiden.dk/pull/4)
- [PR #7 – historiske affiliate-, SEO- og værktøjsændringer](https://github.com/humle93/brygguiden.dk/pull/7)
- [PR #8 – samtykkeobservationer](https://github.com/humle93/brygguiden.dk/pull/8)
- [PR #11 – gældende AI- og recovery-politik](https://github.com/humle93/brygguiden.dk/pull/11)
- [Main CI 49125036948](https://github.com/humle93/brygguiden.dk/actions/runs/49125036948): 43 tests, 7 hovedkontroller, build success og deploy skipped.
