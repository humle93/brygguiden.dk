# Manuelle handlinger — åbne roadmap-punkter

Disse punkter i [`ROADMAP.md`](ROADMAP.md) kræver ejerens eget login. Et punkt markeres færdigt i roadmappen først, når beviset i højre kolonne er set. Intet udgives på det levende site uden ejerens ja.

## Fase 4 — AdSense-klargøring

| # | Handling | Bevis for at det er færdigt |
| --- | --- | --- |
| 4.2 | Opret Googles europæiske samtykkemeddelelse i AdSense → Privatliv og meddelelser. Slå Complianz' banner fra, så der kun er ét. | Banneret vises i et privat vindue, og »Afvis« virker uden at annoncer eller sporing indlæses |
| 4.3 | Search Console → Sitemaps: indsend `sitemap_index.xml`. | Status »Lykkedes« og et antal fundne sider |

## Fase 5 — Indtægt

| # | Handling | Bevis |
| --- | --- | --- |
| 5.1 | Ansøg om Google AdSense for brygguiden.dk. Hent udgiver-ID (`pub-…`) under Konto → Kontoinformation. Læg `ads.txt` i roden med linjen `google.com, pub-<ID>, DIRECT, f08c47fec0942fa0`. | `https://brygguiden.dk/ads.txt` kan åbnes, og AdSense viser status »Fundet« |
| 5.2 | Forbind AdSense i Command Center (Sites & AdSense). Kræver 5.1. | Forbindelsen vises som aktiv |
| 5.3 | Opret konto hos Partner-Ads og ansøg til kaffebutikkernes programmer. | Mindst ét program godkendt |
| 5.4 | Opret konto hos Adtraction (evt. Awin og Daisycon). | Konto oprettet, ansøgninger sendt |
| 5.5 | Læg godkendte links i ThirstyAffiliates som `/go/<navn>/` med `sponsored nofollow` og Reklamelink-mærkning. Kræver 5.3 eller 5.4. | Linket svarer med omdirigering, og mærkningen er synlig på siden |

## Fase 3 — Command Center

| # | Handling | Bevis |
| --- | --- | --- |
| 3.3 | Opret en applikationsadgangskode i WordPress (Brugere → Profil) og læg den under Moduler → Forbindelser. | Forbindelsen består testen |
| 3.4 | Læg de 29 søgeord ind og tag første måling. Kræver 3.3. | Første måling ligger i Command Center |
| 3.5 | Sæt flowet *Indholdsmaskinen* op. Det laver kun kladder. Kræver 3.3. | En testkørsel giver en kladde og ingen udgivelse |

## Fase 6 — Vækst

| # | Handling | Bevis |
| --- | --- | --- |
| 6.4 | Validér og genbrug eksisterende AI-billeder, mærket »Illustration (AI)«; afstem Pinterest-køen separat. Liveændringer først efter ejerens ja. | Entydigt match, billede og mærkning samt verificeret køstatus |
| 6.5 | Dag 90-beslutning: fortsæt og skåler, eller skift niche. Krav: placering 4–30 på mindst 10 søgeord og de første klik på `/go/`. | Tal fra Search Console og affiliate-klik |

## Afstemning før live-handlinger

Se [historiske observationer og aktuelle beviskrav](GSD-EVIDENCE-2026-12-13.md). Kontrollér rapporterede planlagte indlæg via read-only WordPress-statusser og begge abonnementsslugs før import; foretag ingen liveændringer uden særskilt godkendelse.
