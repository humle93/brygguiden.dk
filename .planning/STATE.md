# STATE — brygguiden.dk

Sidst opdateret: 01-12-2026

## Hvor vi er

- Aktiv milepæl: **M1 — Få kladderne i luften**
- Aktiv fase: **01 `drive-sync-vaern`** — ikke startet (mangler discuss/CONTEXT.md og plan)
- Faserne 02–07 venter på ejerhandlinger, som står med bevis i `docs/MANUELLE-HANDLINGER.md`.

## Fakta man kan stole på (målt 01-12-2026)

- `https://brygguiden.dk/` → 200, `/sitemap_index.xml` → 200, `/kontakt/` → 200.
- `https://brygguiden.dk/ads.txt` → 404, så AdSense (5.1) er ikke sat op live.
- `python3 tools/verify.py` → »VERIFIKATION OK — 7 kontroller bestået« (`php -l` ikke kørt: php findes ikke i miljøet).
- Det statiske spejl `https://humle93.github.io/brygguiden.dk/` → 200 med `canonical` til brygguiden.dk på forsiden.
- Git-loggen for 01-12-2026 viser syv commits, der gendanner filer efter Drive-synkroniseringen.

## Blokeret / kræver ejeren

- Applikationsadgangskode (3.3), CMP og Search Console (4.2, 4.3), AdSense (5.1, 5.2), affiliate-konti
  (5.3, 5.4), billedgodkendelse (6.4) og dag 90-beslutningen (6.5).

## Log

- 01-12-2026 — GSD-onboarding: PROJECT, REQUIREMENTS, ROADMAP og STATE skrevet ud fra repoet,
  `tools/verify.py` og live HTTP-tjek. Intet live arbejde startet.
