# PROJECT — brygguiden.dk

Startet 01-12-2026 (GSD-onboarding af et eksisterende site).

## Hvad det er

**Brygguiden** — en dansk guideside om kaffeudstyr og kaffebrygning derhjemme på
https://brygguiden.dk (WordPress + GeneratePress + eget child-tema, Simply.com). Indtægt fra
Google AdSense på informationsartikler og affiliate-provision fra danske kaffebutikker på
købsguides.

## Hvem det er til

Danske hjemmebryggere, der vil have konkrete svar (dosering, formaling, afkalkning) og hjælp til
at vælge udstyr.

## Hvad det skal kunne

1. Rangere på danske kaffesøgninger med guides på 800–1.500 ord, tabeller, fejlfinding og FAQ.
2. Tjene penge via AdSense og `/go/`-affiliatelinks uden at bryde markedsføringsloven.
3. Bevise E-E-A-T: rigtigt redaktionsnavn, ét datoformat, tillidssider i footeren.

## Begrænsninger (fra AGENTS.md)

- Brandnavnet er altid **Brygguiden**, aldrig »Kaffeguiden«.
- Ændringer på det levende site går gennem Command Center / MCP, ikke direkte fra repoet.
- Kladder først: intet udgives uden ejerens ja (`tools/brygguiden_push.py` er draft-first).
- Ingen opdigtede tests, priser eller specifikationer.
- `docs/ROADMAP.md` og `docs/DEPLOY-PLAN.md` holdes ajour; fremskridtstal står **kun** i
  `docs/ROADMAP.md` og beregnes af `tools/roadmap_status.py` (`tools/verify.py` afviser tal andre steder).
- Dansk i docs og commits; commit og push i samme tur.

## Sandhedskilder

| Ting | Hvor sandheden er |
| --- | --- |
| Plan og status pr. roadmap-punkt | `docs/ROADMAP.md` (beregnet) |
| Sidernes tekster | `drafts/` (kladder) → WordPress via push-scriptet |
| Udrulning, kontroller, rollback | `docs/DEPLOY-PLAN.md` |
| Ejerhandlinger med bevis | `docs/MANUELLE-HANDLINGER.md` |
| Fase-arbejde (GSD) | denne `.planning/`-mappe |

`.planning/` dublerer ikke roadmappen: faserne her grupperer de åbne roadmap-punkter i
arbejdspakker og henviser til punktnumrene.
