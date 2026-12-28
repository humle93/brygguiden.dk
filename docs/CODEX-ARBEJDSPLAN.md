# Codex-arbejdsplan v2: Brygguiden.dk + PhotonSleep (photonsleep.com)

**Genmålt:** 17. december 2026 (read-only `curl` mod live + REST uden login + repoernes docs)
**Kilder:** `docs/ROADMAP.md`, `.planning/ROADMAP.md`, `AGENTS.md`, `docs/MANUELLE-HANDLINGER.md`, `docs/LIVE-SYNC-QUEUE.md`, `command-center/CLAUDE.md`.
**Princip:** Det målte live-billede vinder over docs. Hvor de er uenige, er første opgave at rette docs.

---

## A. Genmåling 17. dec. (vigtigste nyt)

### Brygguiden.dk (WP-navn i REST: "Kaffeguiden")
| Målt | Resultat | Docs sagde |
| --- | --- | --- |
| Sitemap (`/sitemap_index.xml`) | 93 URL'er (post + page), **alle 200**, 0 noindex, 0 uden canonical | 91 URL'er (15. dec.) |
| REST | 77 publicerede indlæg, 24 sider; nyeste indlæg 16. dec. 08:00 | "51 af 66 svarer 200"; 15 afventer |
| `/go/`-links | **35 unikke slugs live, alle 307 → Partner-Ads (`partnerid=58095`)**; 76 af 93 sider indeholder `/go/`-links | "0 `/go/`-links", Partner-Ads ikke oprettet |
| `ads.txt` | 200, `pub-3051998776166018` | matcher |
| AdSense-script | Indlæses på forsiden som almindeligt `<script>` (ikke blokeret af Complianz) | AdSense "ikke bekræftet" |
| Samtykke | Complianz-banner findes (`cmplz-*`), men **gtag + AdSense indlæses uden `text/plain`/`data-category`** → mulig indlæsning før samtykke (**skal bevises i browser**) | "CMP/TCF mangler" |
| Plugins (REST-namespaces) | Rank Math, Complianz, Pretty Links, Redirection, Metricool, Site Kit, Really Simple Security, Steamgears Autopilot (`sgap`), Novamira | docs nævner ThirstyAffiliates → **forkert, Pretty Links er live** |
| Interaktive værktøjer | `/kaffe-beregner/` 200, `/udstyrs-finder/` 200, **`/kaffeabonnement-sammenligner/` 404** | "ikke udrullet" |
| 29 søgeord → mål-URL | 24 × 200, **5 × 404**: `arabica-vs-robusta`, `afkalkning-af-kaffemaskine`, `kaffens-formaling`, `hvorfor-smager-kaffe-sur-eller-bitter`, `kaffeabonnement-sammenligner` | samme 5 som 15. dec. (uændret) |
| `llms.txt`, `/kontakt/` | 200 | — |
| Brand | REST-navn "Kaffeguiden"; `docs/ROADMAP.md` 1.5 siger "ensrettet til Brygguiden"; `AGENTS.md` siger brand Kaffeguiden | **Uenighed → afklar** |

### PhotonSleep
| Målt | Resultat | Docs sagde |
| --- | --- | --- |
| Sitemap (`/wp-sitemap.xml`) | 37 URL'er, alle 200, 0 noindex; **4 kategoriarkiver uden canonical** | samme |
| REST | **26 publicerede indlæg** (5.–13. dec.), 7 sider | roadmap "16 live" (forældet) |
| `/go/`-links | **8 slugs i 10 publicerede sider (`/go/amazon-sleep`, `bon-charge`, `eight-sleep`, `higherdose-sauna`, `hooga-panel`, `loop-sleep`, `mito-red-light`, `oura-ring`) — alle returnerer 404, med og uden trailing slash** | "0 `/go/`-links live" |
| Affiliate-plugin | `pretty-links/v1` er aktivt (ikke ThirstyAffiliates som docs siger) | docs: ThirstyAffiliates inaktivt |
| rel-attributter / disclosure | `rel="nofollow sponsored noopener" target="_blank"`; affiliate/medical disclaimer findes | OK |
| Google-tag | Site Kit gtag (`G-ES62DNPMX1`) + **GTM-container `GTM-WQ6Q89CT`** indlæses uden synligt samtykke (ingen Complianz på siden) | GA4 "ikke forbundet" |
| AdSense | Script er tilstede, men markeret `type="text/plain" class="cmplz-script"` (inert uden Complianz) | "zero ad code" (forældet) |
| Impact | 2 ownership-meta-tags i `<head>` | samme |
| `ads.txt` | 200, **samme publisher-ID som Brygguiden** (`pub-3051998776166018`) | — |
| `llms.txt` | 200 | — |

### NYT 17. dec.: AdSense-afvisning på Brygguiden — "Lavt værdiskabende indhold"
Ejeren har modtaget AdSense-mail om low value content. Målt på live (93 URL'er, 77 indlæg):

| Måling | Resultat | Hvorfor det passer til afvisningen |
| --- | --- | --- |
| Ordtal (hovedindhold) | Median 843. **30 af 77 indlæg < 600 ord, heraf 10 < 400**. Tynde sider: 9 under 300, 29 på 300–599 | Mange korte, ensartede sider |
| **Købsguides udgivet 13. dec. (6 stk.)** | **263–363 ord**, fx `elkedel-svanehals-koebsguide` (263), `kaffevaegt-koebsguide` (301), `fuldautomatisk-espressomaskine-koebsguide` (294). Indeholder en specifikationstabel og "Se udvalg"-link, men **ingen konkrete produkter, ingen testgrundlag, ingen erfaring** | Klassisk tyndt affiliate-indhold; repoets egen kvalitetsregel er 800+ ord |
| **Skabelonlinje på 17 sider:** "Vi har ikke testet de enkelte modeller, så vi anbefaler ingen bestemt." | 17 gentagelser | Siger direkte, at siden ikke har egen værdi (købsguide uden anbefaling) |
| Disclosure-boilerplate | 89+39+22 sider bærer samme standardafsnit (kræves, men tæller som gentaget tekst på tynde sider) | Forstærker tyndheds-indtrykket |
| Publiceringsmønster | 11 indlæg 15. nov., 12 den 30. nov., derefter ~1/dag **på 400–500 ord** (1.–11. dec.), 8 + 8 indlæg 13.–14. dec. (Autopilot/CC-flow) | Automatiseret batch-publicering |
| FAQPage-schema | 38 af 93 sider uden (repo siger 63/63) → **repo og live afviger** | Drift |
| Billeder | 19 sider uden `<img>` i hovedindhold | Uden originalt visuelt indhold |
| Duplikater | 0 nær-dubletter (Jaccard ≥ 0,25) — **positivt** | — |
| Repo vs. live | Repo har 64 kladder (median 858 ord); **kun 44 findes live med samme slug; 20 findes ikke live**, inkl. de 5 søgeords-URL'er der giver 404 (`arabica-vs-robusta`, `afkalkning-af-kaffemaskine`, `kaffens-formaling`, `hvorfor-smager-kaffe-sur-eller-bitter`, `kaffeabonnement-sammenligner`) og bl.a. `pre-infusion-og-blooming`, `espresso-forhold-og-dosis`, `single-origin-vs-blend`, `cupping-derhjemme`, `dansk-kaffekultur` | De stærke sider ligger i repoet; live har de svage |
| Utility-sider | `/kontakt/` 86 ord (repo: 847), `/kaffe-beregner/` 274 (repo 1.013), `/udstyrs-finder/` 289 (repo 969), forside 197, `/guides/` 223 | Live-versionerne er ikke repo-versionerne |
| Affiliate-andel | Gns. 1,2 `/go/` pr. side, max ~1 pr. 100 ord → **ikke** for højt, men tynde sider + affiliate vejer tungt | — |

**Antagelse (ikke målt):** AdSense-mailen angiver ikke, hvilke sider. Årsagen er udledt af målingerne ovenfor, ikke af Google. Bekræft i AdSense → Politikcenter, hvilke URL'er/mønstre Google nævner.

### Konsekvenser for prioritering
0. **Brygguiden: "Low value content" er nu P0 for AdSense** → ny fase **B-LV** (nedenfor) kommer før alt andet på Brygguiden. **Indtil den er færdig: pause alt automatisk publicering** (Indholdsmaskinen, Autopilot-flow, kø-opslag), ingen nye tynde indlæg, ansøg ikke igen.
1. **PhotonSleep har 8 døde affiliate-links på 10 live-sider** → P0 (brudt brugeroplevelse + tabt indtjening + dårlig kvalitetssignal).
2. **Begge sites kan indlæse Google-tags før samtykke** (Brygguiden: Complianz findes, men tags er ikke gated; PhotonSleep: intet banner) → P0 compliance (GDPR/ePrivacy), skal bevises med browsertest før udrulning af fix.
3. **Affiliate på Brygguiden er allerede live** → skift fokus fra "opret konti" til "mål klik, kontroller disclosure og kvalitet".
4. Docs er bagud i begge repoer → opdater tal før alt andet (ellers træffes beslutninger på forkert grundlag).

---

## 0. Fælles regler (gælder alle opgaver)

1. **Draft-first.** Intet publiceres, ingen live-ændring uden ejerens (Hennings) ja. Brygguiden: de 3 juridiske sider og de interaktive værktøjer må være `publish`.
2. **Ingen opdigtede fakta.** Ingen opfundne tests, priser, specs, studier, "bedst i test". PhotonSleep: sundhedspåstande kræver peer-reviewed kilde.
3. **Live-skrivning kun via Novamira / Command Center / WP-CLI med autorisation.** Ingen FTP. Rør/deaktivér aldrig `novamira`.
4. **AI:** kun OpenRouter `:free`. Aldrig MWAPI. `ai-engine`/`[mwai_*]` væk.
5. **Ingen secrets i Git/logs/docs.** Partner-Ads-ID'et i `/go/`-redirects er offentligt synligt, men noteres kun i privat note, ikke nyt i repo.
6. **Ingen destruktive handlinger, ingen force-push.** Arkivér før ændring.
7. **Snapshot før live-skrivning** (`get-post` → `rollback/`).
8. **Manglende adgang = dokumenteret blokering**, aldrig "bestået". Gå videre til næste uafhængige opgave.
9. **Docs i samme commit.** Tæller/nævner genberegnes af værktøj (`tools/roadmap_status.py`, `tools/verify.py`).
10. Følg hvert repos commit-/trailer-regel (`AGENTS.md`).

**Rolle-mærker:** **[A]** Codex selv (repo, test, docs, read-only live) · **[A-live]** Codex efter autoriseret Novamira/CC + ejerens ja til den konkrete ændring · **[E]** kun ejeren (konto, OAuth, ansøgning, "Publicér").

---

## 1. Preflight (kør først, begge repoer)

| # | Handling | Rolle | Færdig når |
| --- | --- | --- | --- |
| P-1 | `git status`, branch, remote, åbne PR'er, CI. Bevar andres ændringer | A | Ren status i checkpoint |
| P-2 | Læs `AGENTS.md`, roadmaps, STATE | A | Intern plan |
| P-3 | Baseline-gates: Bryg `python3 -B tools/verify.py`, `python3 -B tools/build_site.py --check`, `python3 -B tools/roadmap_status.py --gsd`; PS `python3 tools/verify.py` | A | Resultat gemt |
| P-4 | Findes `wp`/`novamira`/`$WP_PATH`/Novamira-session? Ellers markér alle [A-live] blokeret | A | Adgangsstatus |
| P-5 | Gentag live-genmåling (sektion A) som script i `tools/` (`live_baseline.py`), skriv rå output til `docs/evidence/live-<dato>.md` | A | Script + rapport committet |
| P-6 | **Afstem docs → målte tal** (se S1.1 / B0.1) | A | Docs viser samme tal som P-5 |

---

## 2. Brygguiden.dk

### Mål
Sitet er indholdsmæssigt og teknisk langt fremme (93 indekserbare URL'er, 35 live affiliate-links). Det der mangler: **målbarhed (GSC/CC), samtykke-bevis, 5 døde mål-sider, 3 værktøjer/1 manglende, kvalitetsstyring af affiliate-laget, og Dag-90-data**.

### Fase B0 — Afstemning (først)
| # | Opgave | Rolle | Acceptkriterium |
| --- | --- | --- | --- |
| B0.1 | Opdatér `docs/ROADMAP.md`, `.planning/ROADMAP.md`, `STATE.md`, `GSD-EVIDENCE` med målte tal (93 URL'er, 77 indlæg/24 sider, 35 `/go/`, ThirstyAffiliates → Pretty Links). Genberegn procent med `roadmap_status.py` | A | Alle docs ens |
| B0.2 | **Afklar brand**: Kaffeguiden vs. Brygguiden (WP-navn, tagline "Find det rigtige kaffegrej", logo, JSON-LD `Organization`, `AGENTS.md`). Foreslå beslutning, ret efter ejerens valg | A + **E** (valg) | Ét brandnavn overalt (grep-rapport = 0 afvigelser) |
| B0.3 | Slet ikke noget: arkivér forældede planafsnit i `docs/archive/` | A | — |

### Fase B-LV — AdSense "Lavt værdiskabende indhold" (P0, før B2–B5)
**Mål:** Ingen tyndt, skabelonagtigt eller automatisk massepubliceret indhold tilbage; hvert indekserbart indlæg giver læseren noget substantielt og ægte. Derefter anmodes om ny gennemgang i AdSense. Ingen løfter om udfald eller tidspunkt — Google afgør.
**Hård regel:** ingen opdigtede tests, anmeldelser eller "vi har testet". Er indhold ikke testet, siges det ærligt, **men** siden skal så have anden reel værdi (sammenligning på verificerbare specs, beslutningshjælp, fejlfinding, tal), ikke et "vi anbefaler ingen".

| # | Opgave | Rolle | Acceptkriterium |
| --- | --- | --- | --- |
| LV.0 | **Frys auto-publicering:** slå Indholdsmaskinen/Autopilot-kø og planlagte indlæg fra (read-only afklaring af hvad der står planlagt: `GET wp/v2/posts?status=future` med login). Ingen nye indlæg før B-LV er færdig | A-live + **E** | 0 planlagte tynde indlæg; CC-flow slået til "kun kladde" |
| LV.1 | **Læs AdSense-mailen/Politikcenter:** noter eksakte formuleringer, evt. URL-eksempler, dato. Gem uddrag (uden ID) i `docs/drift/adsense-afvisning-<dato>.md` | **E** → A | Dokument findes |
| LV.2 | **Indholdsleksikon** (`docs/evidence/content-inventory-<dato>.csv`): alle 93 URL'er med ordtal, billeder, FAQ, `/go/`, publiceringsdato, kilde (repo-kladde / auto-flow / manuel), anbefalet handling | A | 93/93 rækker |
| LV.3 | **Klassificér hver side** efter regler (skriv reglerne i dokumentet): ≥ 900 ord og unik værdi → **behold**; 500–899 → **udbyg**; < 500 og ikke utility → **udskift med repo-kladde, flet ind i stærkere side eller sæt `noindex`/301**; utility/juridisk → behold, men sørg for fuld tekst | A | Handling pr. URL; ejeren godkender listen (**E**) |
| LV.4 | **Udskift de svage live-sider med de stærke repo-kladder** (20 findes ikke live; 44 findes, men flere live-versioner er markant kortere end repo — `kontakt`, `kaffe-beregner`, `udstyrs-finder`, `mokkakande`). Brug `tools/brygguiden_push.py`/CC; kladde → ejerens ja → publicér i små batches (≤ 5/dag) | A-live + **E** | Live ordtal ≥ repo-ordtal −10 % for matchede slugs |
| LV.5 | **De 5 mål-URL'er der giver 404** → udgiv fra repo (`01-hvor-meget-kaffe-pr-kop`, `02-kaffens-formaling`, `03-hvorfor-smager-kaffe-sur-eller-bitter`, `04-afkalkning-af-kaffemaskine`, `arabica-vs-robusta`, `kaffeabonnement-sammenligner` osv.; tjek slug-mapping mod `deploy/keywords-29.json`) | A-live + **E** | 5/5 svarer 200, ≥ 800 ord, i sitemap |
| LV.6 | **De 6 tyndeste købsguides** (13. dec.: `elkedel-svanehals`, `kaffevaegt`, `fuldautomatisk-espressomaskine`, `kaffeabonnement-danmark`, `espressomaskine-begyndere`, `kaffekvaern` + `/kaffe-paa-tur/`) skrives om til 900–1.400 ord: kort konklusion, **konkrete modeller med verificerbare specs fra producent/uafhængig kilde (link)**, sammenligningstabel, "til hvem / ikke til hvem", fejlfinding/vedligehold, FAQ, intern linking. Ingen påstået test. Hvor kilder mangler: skriv ærligt, hvad der er verificeret, og fjern anbefalinger der ikke kan underbygges | A → A-live | ≥ 900 ord, ≥ 3 konkrete produkter pr. guide med kilde, 0 "vi anbefaler ingen bestemt" |
| LV.7 | **Fjern skabelonlinjen** "Vi har ikke testet de enkelte modeller, så vi anbefaler ingen bestemt…" fra de 17 sider (indtil siden har egen substans, ellers erstat med ærlig, konkret metodebeskrivelse) | A-live | 0 forekomster live |
| LV.8 | **De ~16 daglige korte indlæg (400–500 ord, 1.–11. dec.)** (`bitter-kaffe`, `elkedel-med-temperaturstyring`, `billige-opgraderinger-kaffe`, `backflush-og-rens-af-gruppehovedet`, `mikroskum-maelk-espressomaskine`, `espressomaskine-brygger-langsomt`, `hvornaar-skifte-kvaernvaerk`, `fuldautomat-skimmel-bryggeenhed`, `papsmag-kaffe-papirfilter`, `vand-til-kaffe`, `chemex-guide`, `hario-switch` …): afgør én og én: udbyg til 900+ ord med **konkret, korrekt** brugerværdi (fx `chemex-guide`, `hario-switch`), flet to-og-to hvor emner overlapper, eller `noindex` + 301 til stærkeste relaterede side | A → A-live + **E** (godkend) | Ingen indlæg < 600 ord tilbage, medmindre bevidst `noindex` |
| LV.9 | **Opskriftsagtige og "tur"-sider** (`iskaffe-opskrift`, `cold-brew-latte`, `espresso-tonic`, `kaffe-paa-tur`, `forvarm-kaffeudstyr`, `rengoering-*`): enten udvid med mængder, trin, tider, variationer, fejlfinding og egne beregninger — eller merge til 2–3 stærke "opskrifter"-sider | A → A-live | ≥ 700 ord med trin/tabeller, billede |
| LV.10 | **Originalt visuelt** på 19 sider uden billede: brug eksisterende/egne grafikker (SVG-figurer 63/63 findes), mærk "Illustration (AI)" hvor relevant. **Ingen ny billedgenerering via MWAPI** | A-live | 0 sider uden figur/billede |
| LV.11 | **FAQPage/Article-schema** på alle indekserbare indlæg (38 mangler) via `tools/brygguiden_faq_schema.py` → paritet repo/live | A-live | 100 % af indlæg har valid schema (Rich Results-test) |
| LV.12 | **E-E-A-T**: Om-side, redaktionel politik, "Sådan tester vi" (**ærligt**: hvad vi gør og ikke gør — ingen opdigtet testlab), forfatterboks "Kaffeguiden Redaktionen" med reelle kompetencer/ejerinfo, kontakt (`/kontakt/` fuld tekst, ikke 86 ord), kildehenvisninger til producent/SCA/andre | A → A-live + **E** (fakta om ejer) | Sider ≥ 600 ord; kontaktoplysninger reelle |
| LV.13 | **Navigation/forside:** `/` (197 ord) og `/guides/` (223): bliv rigtige hubs med emneklynger, redaktionelt intro, links til de stærkeste guides — ikke tynde indeksskabeloner | A-live | Forside ≥ 400 ord redaktionel tekst + klyngeoversigt |
| LV.14 | **Annonce-/affiliate-balance:** ingen side hvor affiliate-bokse/tabeller dominerer over tekst; maks. ét affiliate-link pr. produktomtale; disclosure over folden som regel; ingen "klik her"-mure | A | Scan: 0 sider over tærsklen |
| LV.15 | **Verificér:** `python3 -B tools/verify.py`, `build_site.py --check`, live-baseline (`tools/live_baseline.py`): 0 sider < 600 ord blandt indekserbare indlæg, 0 skabelonlinjer, alle `/go/` 307, sitemap kun indekserbare URL'er | A | Rapport grøn |
| LV.16 | **Vent og mål:** lad Google gen-crawle (opfordr via Search Console → URL Inspection for udvalgte sider efter B2.1). Anmod **først** om ny AdSense-gennemgang, når LV.0–LV.15 er grønne | **E** | Anmodning sendt; dato noteret |
| LV.17 | Hvis afvist igen: læs ny begrundelse, justér (typisk: mere unik værdi/erfaring, færre sider hellere end tynde sider), gentag LV.2–LV.16. Ingen cloaking, ingen ansøgning fra flere konti | A + **E** | — |

**Princip for Codex:** *færre, stærkere sider vinder over mange svage.* Er der tvivl om en side kan gøres substantiel og sandfærdig, så `noindex` eller merge — slet ikke (reglen "slet aldrig historik": 301/noindex, ikke sletning).

### Fase B1 — Samtykke og tag-hygiejne (P0 compliance)
| # | Opgave | Rolle | Acceptkriterium |
| --- | --- | --- | --- |
| B1.1 | **Browsertest med rent kontekst (Playwright):** log alle netværkskald før samtykke på forside + 3 artikler + 1 værktøj. Test "Afvis" og "Acceptér". Gem HAR + rapport | A | Rapport viser præcist hvilke Google-requests (gtag, adsbygoogle, GTM) der sendes før samtykke |
| B1.2 | Hvis tags indlæses før samtykke: foreslå fix (Complianz-integration for Site Kit/AdSense eller Google Consent Mode v2 + TCF via AdSense CMP). Vælg løsning efter ejerens ja; ét banner kun (ikke Complianz + Google CMP samtidig) | A → A-live | Før samtykke: 0 marketing-/analytics-requests; efter accept: tags indlæses; "Afvis" virker |
| B1.3 | Google CMP/TCF v2.2 i AdSense → Privatliv og meddelelser | **E** | Banner i privat vindue, "Afvis" fungerer |
| B1.4 | Gentag B1.1 efter fix | A | Rapport = grøn |

### Fase B2 — Målbarhed: GSC, Command Center, søgeord
| # | Opgave | Rolle | Bevis |
| --- | --- | --- | --- |
| B2.1 | Search Console: ejerskab, indsend `https://brygguiden.dk/sitemap_index.xml`, URL Inspection på forsiden + `/ristedato-kaffe/` | **E** | "Lykkedes" + antal fundne sider |
| B2.2 | Opret WP-applikationsadgangskode og læg i CC (Moduler → Forbindelser) — **CC-forbindelsen gav 401 15. dec.** | **E** | CC-test OK |
| B2.3 | Forbind GSC i CC; sæt SerpAPI/OpenSEO-kilde hvis ejer vil have placeringer | **E** + A-live | CC viser GSC-tal |
| B2.4 | **5 døde mål-URL'er** (se tabel A): **udføres i LV.5** med de stærke repo-kladder (ikke via auto-flowet). `kaffeabonnement-sammenligner`: afklar slug (`/abonnement-sammenligner/` findes live med 250 ord) og udrul den fulde version | A-live | Se LV.5 |
| B2.5 | De 3 søgeord uden eksakt frase i titel/brødtekst (`rens kaffekværn`, `udstyrs finder kaffe`, `kaffe beregner`): ret H1/titel/første afsnit i kladden | A → A-live | Frase findes i title og brødtekst |
| B2.6 | Importér de 8 udskudte søgeord i CC når B2.4/B2.5 er live; tag første måling | A-live | 29/29 i CC, første måling gemt |
| B2.7 | Indholdsmaskinen: sæt op (kun kladder); testkørsel | A-live | 1 kladde, 0 publicerede |

### Fase B3 — Affiliate: fra "live" til "kontrolleret"
| # | Opgave | Rolle | Acceptkriterium |
| --- | --- | --- | --- |
| B3.1 | Eksportér Pretty Links via REST/WP-CLI til `docs/evidence/pretty-links-<dato>.csv` (slug, mål-domæne, status, redirect-type) — **uden at gemme tracking-ID i Git** | A-live | 35 rækker, alle 307, `nofollow`+`sponsored` sat |
| B3.2 | Afstem mod `pretty_links_verified_01_brygguiden.csv` (18 rækker; findes kun hvis i Drive) og `deploy/`-filer | A | Differens-tabel |
| B3.3 | Scan alle 76 sider med `/go/`: (a) `rel="sponsored nofollow"` + `target="_blank"` på hver; (b) disclosure "Siden indeholder affiliate-links…" **over folden**; (c) intet "bedst i test"/opdigtede tests; (d) 1 link-lokalitet pr. produktomtale | A | Rapport + liste over rettelser (`drafts/` + live-PATCH) |
| B3.4 | Ret fejlene fra B3.3 (kun kladder + live efter ja) | A → A-live | Scan = 0 afvigelser |
| B3.5 | Ejer: Adtraction (+ Awin/Daisycon) konto; når ID findes → nye links som `/go/<navn>/` 307 | **E** → A-live | ≥1 Adtraction-link testet |
| B3.6 | Klik-måling: bekræft Pretty Links-klikstatistik + (hvis muligt) Partner-Ads-rapport; de første reelle klik dokumenteres (krav til Dag 90) | A | Klik-tal i `docs/drift/dag-90-beslutning.html` |

### Fase B4 — Teknik, SVG, cache, indhold
| # | Opgave | Rolle | Acceptkriterium |
| --- | --- | --- | --- |
| B4.1 | `/om-kaffeguiden/` → `/om-brygguiden/`: kun destinations-URL i sitemap; 301 bevaret | A-live | Sitemap uden gammel URL |
| B4.2 | MU-plugin `deploy/cc-universal-100pct-finisher.php`: `php -l`, isoleret test, installér efter ja (backup først) | A → A-live | Headers/Zero-CLS bekræftet; ingen konflikt med Complianz/Rank Math |
| B4.3 | `ai-engine`/WooCommerce inaktive (read-only plugin-liste) | A | Evidens |
| B4.4 | 63 SVG-figurer: paritet repo ↔ live | A | 63/63 |
| B4.5 | W3TC/objektcache: afstem `docs/CACHING.md`; kun efter ja | A / **E** | Beslutning dokumenteret |
| B4.6 | PageSpeed mobil på 5 nøglesider (CWV) | A | Ingen røde CWV; tal gemt |
| B4.7 | `verify.py`, `build_site.py --check`, FAQPage-schema 63/63, intern linkcheck, 0 `[[…]]` | A | Alle grønne |

### Fase B5 — Distribution og Dag-90
| # | Opgave | Rolle | Bevis |
| --- | --- | --- | --- |
| B5.1 | Pinterest-kø: 23 fejlede "needs a photo" — match eksisterende billeder (`tools/pinterest_image_audit.py`), ingen ny billedgenerering. Retning efter ja | A → A-live | Rapport; fejl → 0 |
| B5.2 | Metricool findes som plugin: afklar om det bruges til SoMe-planlægning; planlæg de 5 `@kaffeguiden.dk`-opslag som kladder | A | Plan afleveret |
| B5.3 | AdSense-status: **afvist ("Lavt værdiskabende indhold", 17. dec.)** — håndteres i B-LV. Indtil videre: `ads.txt` live = repo; overvej at holde AdSense-scriptet ude af siderne, til godkendelse (læs først hvad AdSense-politikken siger om kode på ikke-godkendte sites; gate bag samtykke, jf. B1). CC → AdSense-forbindelse først efter godkendelse | **E** + A | Status noteret |
| B5.4 | **Dag-90-rapport**: placering 4–30 på ≥10 søgeord, første `/go/`-klik, RPM — kun målte tal | A (data) / **E** (beslutning) | Udfyldt `dag-90-beslutning.html` |
| B5.5 | Ejerens 4-punkts tjekliste (jf. `AGENTS.md`): affiliate-ID'er, GSC-sitemap, gennemlæsning + Publicér, SoMe-opslag | **E** | Afleveret kort liste |

---

## 3. PhotonSleep (photonsleep.com)

### Mål
26 indlæg er live, men **affiliate-laget er ødelagt (8 links → 404)**, der er **intet samtykke**, og **ingen måling (GSC)**. 45 af 45 artikler er klar i repoet; resten skal udrulles som kladder. AdSense-ansøgning er næste monetiseringstrin.

### Fase S0 — Akut: ødelagte affiliate-links (P0)
| # | Opgave | Rolle | Acceptkriterium |
| --- | --- | --- | --- |
| S0.1 | Bekræft årsag: Pretty Links er aktiv (`pretty-links/v1`), men slugs `amazon-sleep, bon-charge, eight-sleep, higherdose-sauna, hooga-panel, loop-sleep, mito-red-light, oura-ring` findes ikke som links. Eksportér eksisterende Pretty Links (read-only) | A-live (read) | Liste: findes / mangler |
| S0.2 | Hold links **ude af live-indhold**, indtil mål-URL'er er godkendt: foreslå to veje — (a) midlertidigt fjerne `<a>` fra de 10 sider (tekst uden link) eller (b) oprette Pretty Links med **kun verificerede** mål (ejerens tracking-ID kræves; Amazon/Impact/brand). Vælg efter ejerens ja | A → A-live | Ingen `/go/`-link returnerer 404 |
| S0.3 | Når ID'er foreligger: opret Pretty Links (301/307, `nofollow`, `sponsored`, ny fane); test `curl -I` på alle 8 | A-live | 8/8 omdirigerer; ingen 404 |
| S0.4 | Regressionstest: `tools/live_baseline.py` fejler hvis et `/go/`-link ikke omdirigerer (tilføj til P-5-scriptet) | A | Test grøn |
| S0.5 | Dokumentér hændelsen i `docs/ROADMAP.md`/STATE | A | — |

### Fase S1 — Afstemning og repo-sandhed
| # | Opgave | Rolle | Acceptkriterium |
| --- | --- | --- | --- |
| S1.1 | Ret `docs/ROADMAP.md`, `.planning/{ROADMAP,STATE,REQUIREMENTS}.md`, `content/README.md`: 26 live indlæg/7 sider; Pretty Links (ikke ThirstyAffiliates); AdSense-script er tilstede; GTM + Site Kit gtag tilstede; 8 døde `/go/`-links. Genberegn procent | A | Alle docs ens |
| S1.2 | Find hvilke af de 45 repo-artikler der er live (26) og hvilke ikke (19): tabel `slug · WP-ID · status · repo-hash-paritet` (sammenlign `content/articles/*.html` mod REST `content.rendered`/raw) | A | `docs/evidence/live-parity-<dato>.md` |
| S1.3 | `python3 tools/verify.py` (45/45) | A | Grøn |
| S1.4 | Kategoriarkiver: 4 uden canonical → ret i child theme (`assets/child-theme/functions.php`), test lokalt | A | Canonical på alle 37 URL'er (lokalt bevist) |
| S1.5 | Child theme v1.2.2 (JSON-LD-hærdning) udrulles **kirurgisk** (kun ændrede filer; aldrig `ps-deploy-full.php`) efter backup og aktiv-tema-tjek | A-live | JSON-LD valid; sitemap 200 |

### Fase S2 — Samtykke og målbarhed (P0 compliance)
| # | Opgave | Rolle | Acceptkriterium |
| --- | --- | --- | --- |
| S2.1 | **Browsertest før samtykke** (som B1.1): dokumentér Site Kit gtag + GTM + eventuel AdSense | A | Rapport |
| S2.2 | Complianz: aktivér plugin og kør guide (match Privacy Policy). Husk Rank Math ikke aktiv. | **E** | Banner synligt |
| S2.3 | Konfigurér blokering af gtag/GTM/AdSense bag samtykke; **Consent Mode v2** | A-live (efter ja) | 0 marketing-/analytics-requests før samtykke; layoutskift 0 |
| S2.4 | Afklar `GTM-WQ6Q89CT`: hvem oprettede den, hvad indeholder containeren (read-only via GTM-API/connector hvis tilgængelig) | A + **E** | Dokumenteret |
| S2.5 | Site Kit: færdiggør GSC + GA4 OAuth. Indsend **kun** `https://photonsleep.com/wp-sitemap.xml` | **E** | "Lykkedes" |
| S2.6 | URL Inspection: forside + `/red-light-therapy-sleep-guide/`; GA4-consent-verifikation efter Plan 04-01 | **E** + A | Resultater i VERIFICATION.md |
| S2.7 | GSC-baseline (impressions/klik pr. side, 28 dage) i `docs/` | A | Tabel — låser 4.2/4.4 op |

### Fase S3 — Live-sync af resterende indhold (alle `draft`)
Følg `docs/LIVE-SYNC-QUEUE.md` (pre-flight, kategori-fælde `sleep-protocols` term 9, rollback-snapshots).
| # | Opgave | Rolle | Acceptkriterium |
| --- | --- | --- | --- |
| S3.1 | Ejer autoriserer Novamira: `novamira auth login https://photonsleep.com/ --device`; `novamira doctor --json` | **E** | Doctor OK |
| S3.2 | Gruppe 1: opdatér de forbedrede eksisterende indlæg (8 i køen) med snapshot først | A-live | Ordtal i bånd; links intakt |
| S3.3 | Gruppe 2: opret de manglende kø-kladder (op til `#1–#25`) som `draft`, **én kategori**, featured WebP sat | A-live | N/N som draft, 0 dubletter |
| S3.4 | Batch 3-buyer guides (27, 32, 37, 39) + media 122–125 forbliver draft | A-live | Intet publiceret |
| S3.5 | YMYL-liste (`#2,#4,#8,#9,#18,#19,#20`, 27) → "kræver lægedisclaimer-review", draft | A | Liste til ejer |
| S3.6 | Interne links: post 41→32 carry-over; 0 døde interne links efter hver batch | A-live | Linkcheck 0 døde |

### Fase S4 — Affiliate-programmer og publicering
| # | Opgave | Rolle | Bevis |
| --- | --- | --- | --- |
| S4.1 | Programmer: Amazon.com/.co.uk, Impact (kontoverifikation afventer — tags i head), brand-programmer | **E** | ID'er i privat note; `docs/AFFILIATE-IDS.md` kun "netværk + status" |
| S4.2 | Buyer guides: `/go/`-links først efter S0.3; `[ps_disclosure]` over første link; én klar "pick"; kun producent-/uafhængige specs | A-live | Scan 100 % |
| S4.3 | Ejerens gennemlæsning + "Publicér" i batches (YMYL kun efter disclaimer-review) | **E** | Post-ID'er live, 200, i sitemap |
| S4.4 | Efter hver batch: IndexNow, `verify.py`, linkcheck, sitemap-tælling, live-baseline | A | Alle grønne |

### Fase S5 — Distribution, keywords, autoritet, AdSense
| # | Opgave | Rolle | Bevis |
| --- | --- | --- | --- |
| S5.1 | Pinterest Business + domæneclaim | **E** | Claimet |
| S5.2 | 26 live indlæg → pins: manifest viser 16; **generér/planlæg de 10 manglende pins** (1000×1500 WebP, ingen tekst/logo) som filer i repo; upload af ejer eller via API | A → **E** | 26/26 pins klar |
| S5.3 | Bing Webmaster Tools: crawl-bekræftelse efter IndexNow | **E** | Status |
| S5.4 | Keyword-validering for 25 kø-søgeord via GSC (efter S2.5) eller autoriseret værktøj; opfind ingen tal | A | 25/25 målt eller "ikke målt" |
| S5.5 | Autoritetslinks: kør `AUTHORITY-LINK-PLAYBOOK.md`; forbered YMYL-sikre pitches; ejeren sender | A / **E** | Log `0/5 → N/5` |
| S5.6 | **AdSense-ansøgning — læring fra Brygguidens afvisning (17. dec.):** vent med at søge, til PhotonSleep selv består en indholdsaudit som LV.2–LV.3/LV.15 (ingen indlæg < 900 ord blandt buyer guides/H2H, ingen skabelonlinjer, ingen opdigtede tests, reel forfatter/E-E-A-T, få men stærke sider). Tæl kun *publicerede og forbedrede* sider mod 25–30-kravet. Kør auditen (genbrug `live_baseline`/content-inventory-script) før ansøgning. Kræver:  ≥25–30 publicerede (nu 26 → afhænger af optælling) + samtykke live (S2.3). **Bemærk:** samme publisher-ID som Brygguiden bruges allerede i `ads.txt`; afklar om ét ID til to sites er tilsigtet (ét AdSense-konto, flere sites kræver at hvert site er tilføjet og godkendt i kontoen) | **E** | Site tilføjet/ansøgt, status noteret |
| S5.7 | Sæsonkalender → planlagte kladder | A | Kalender → kladder med dato |

---

## 4. Tværgående

| # | Opgave | Rolle |
| --- | --- | --- |
| X-1 | `tools/live_baseline.py` i begge repoer: sitemap-URL'er, noindex, canonical, `/go/`-omdirigeringer, Google-tags (statisk), ads.txt, REST-tællere → markdown-rapport. Kør i CI (kun read-only). | A |
| X-2 | **Ejer-TODO** samlet (CC Todo eller `docs/MANUELLE-HANDLINGER.md`) med bevis-kolonne | A |
| X-3 | `photonsleep-site` (gammelt skelet): foreslå arkivering via README-pointer — ingen sletning | A |
| X-4 | Command Center-projekter/feed for begge sites; "Kør" laver kun kladder | A / A-live |
| X-5 | Ugentlig rutine: brudte links, døde `/go/`, GSC top-10, affiliate-CTR | A |
| X-6 | Delt AdSense-ID: bekræft i AdSense-konto hvilke sites der er tilføjet | **E** |

---

## 5. Anbefalet rækkefølge

1. **P-1…P-6**, derefter **B0 + S1.1/S1.2** (docs = målte tal).
1b. **Brygguiden B-LV.0–LV.3 straks** (frys auto-publicering, læs AdSense-mail, indholdsleksikon, klassificering). Intet nyt publiceres, før ejeren har godkendt LV.3-listen.
2. **P0-fixes uden at røre live:** forbered S0-forslag, B1/S2-browsertest, X-1 (script), udkast til LV.4–LV.13 som kladder i repo.
3. **Ejer-liste nr. 1 (størst effekt, mindst indsats):** LV.1 (send AdSense-mailens ordlyd) · LV.3-godkendelse · S0.2-valg · S3.1 (Novamira) · B2.1/S2.5 (GSC) · B2.2 (CC-adgangskode) · S2.2 (Complianz) · B1.3 (CMP) · B0.2 (brand).
4. **Efter ejerens ja:** LV.4–LV.14 (i batches ≤ 5/dag), S0.3 (ret 404-links), B1.2/S2.3 (samtykke-fix), B4.1/B4.2, S1.5. LV.16 (ny AdSense-gennemgang) først når LV.15 er grøn.
5. **Efter GSC/CC:** B2.3, B2.6, S2.7, S5.4.
6. **Efter ID'er:** B3.5, S4.2.
7. **Efter publicering:** S4.4, S5.x, B5.4.

## 6. Rapportering

Efter hver fase: ROADMAP/STATE/EVIDENCE med opgave-id, status, evidens, testresultat, branch + commit, næste punkt. Slutrapport (dansk, mobilvenlig): udførte punkter (tæller/nævner + %), tests (bestået/fejlet/ikke kørt), CI, branch/commits/push, blokeringer + krævet ejerhandling, **implementeret vs. verificeret live**.

## 7. Åbne spørgsmål (afklar tidligt)

1. Brand: **Kaffeguiden** eller **Brygguiden**? (WP-navn, `AGENTS.md` vs. roadmap uenige.)
2. PhotonSleep S0: fjern de 8 døde links midlertidigt, eller har du allerede tracking-ID'er til at oprette dem nu?
3. Samme AdSense-ID på begge sites: tilsigtet (ét konto, begge sites tilføjet) eller kopi-fejl?
4. Hvem ejer `GTM-WQ6Q89CT` på PhotonSleep, og hvad gør containeren?
5. **AdSense-mailen:** hvilke URL'er/formuleringer nævner Google? (LV.1) Er det kontoen (`pub-3051998776166018`, delt med PhotonSleep) eller kun Brygguiden der er afvist? Ansøg ikke for PhotonSleep før svaret.
5b. Må Indholdsmaskinen/Autopilot-flowet sættes på pause nu (LV.0)? Og må de ~16 korte indlæg `noindex`-markeres midlertidigt, mens de udbygges?
5c. Findes `pretty_links_verified_01_brygguiden.csv`, `apply_partner_ids.py` og launch-pack-zip'en kun i Google Drive?
6. Har Codex-miljøet en aktiv Novamira-session/WP-CLI? Uden den er alle [A-live]-opgaver blokeret.
7. Warpstorm/SteamGears er **uden for scope**.
