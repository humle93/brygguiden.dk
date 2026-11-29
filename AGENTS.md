# AGENTS.md — brygguiden.dk

Dette repo er **plan- og dokumentationsrepoet** for brygguiden.dk — en dansk guideside om
kaffeudstyr og kaffebrygning derhjemme. Sitet selv kører på WordPress hos Simply.com og
styres fra [Command Center](https://github.com/humle93/command-center) som projektet
*Kaffeguiden*. Dette repo indeholder **ikke** applikationskode eller WordPress-kernen.

## Hvad der ligger hvor

- [`docs/ROADMAP.md`](docs/ROADMAP.md) — faser, status og hvad der er næste.
- [`docs/DEPLOY-PLAN.md`](docs/DEPLOY-PLAN.md) — udrulningstrin, kontroller, adgang og rollback.
- Teksterne til de første 14 sider og den oprindelige plan bag sitet ligger **ikke** her, men i
  [`humle93/steamgears-site`](https://github.com/humle93/steamgears-site/tree/main/docs/library)
  under `kaffeguiden-*`.

## Regler

1. **Dupliker ikke sideindhold her.** Hvis en tekst allerede findes i
   `steamgears-site/docs/library/kaffeguiden-*`, redigér den der og link til den herfra —
   skriv den ikke om i dette repo.
2. **Ændringer på det levende site går gennem Command Center / MCP**, ikke ved at redigere
   filer i dette repo direkte. Dette repo er planen, ikke driften.
3. Sproget er dansk, tekniske termer på engelsk — som i `steamgears-site`.
4. Hold `docs/ROADMAP.md` og `docs/DEPLOY-PLAN.md` opdateret, før en fase meldes færdig —
   "kode skrevet" er ikke det samme som "udrullet og verificeret".
5. Commit og push i samme tur som arbejdet er lavet. Efterlad ikke planændringer uden at de
   er committet til `main`.
