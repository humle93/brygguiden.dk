# AGENTS.md — brygguiden.dk

Dette repo er **plan-, dokumentations- og designrepoet** for **Brygguiden** (`brygguiden.dk`) — en dansk guideside om kaffeudstyr og kaffebrygning derhjemme. Sitet kører på WordPress hos Simply.com og styres fra [Command Center](https://github.com/humle93/command-center). Dette repo indeholder **ikke** WordPress-kernen.

## Hvad der ligger hvor

- [`docs/ROADMAP.md`](docs/ROADMAP.md) — faser, status og hvad der er næste.
- [`docs/DEPLOY-PLAN.md`](docs/DEPLOY-PLAN.md) — udrulningstrin mod AdSense og affiliate, kontroller, adgang og rollback.
- [`assets/brygguiden-adsense.css`](assets/brygguiden-adsense.css) — CSS med faste annoncehøjder (0 CLS) og nordisk kaffe-æstetik.
- [`drafts/UNPUBLISHED.md`](drafts/UNPUBLISHED.md) — kladder under 800 ord (aktuelt 0) og filer i `drafts/`, der ikke er sider; interne driftsguides ligger i [`docs/drift/`](docs/drift/).
- [`assets/img/`](assets/img/) — 60 figurer, én pr. forbrugerkladde, genereret af [`tools/make_figures.py`](tools/make_figures.py); markup'en står i kladden.
- Grundteksterne til de første 14 sider ligger i [`humle93/steamgears-site`](https://github.com/humle93/steamgears-site/tree/main/docs/library) under `kaffeguiden-*`.

## Regler

1. **Konsekvent brandnavn:** Brug altid **Brygguiden** (ikke *Kaffeguiden*) i logo, titler, menu, footer og nye tekster.
2. **Dupliker ikke sideindhold her.** Redigér eksisterende grundtekster i `steamgears-site/docs/library/kaffeguiden-*` og link til dem herfra.
3. **Ændringer på det levende site går gennem Command Center / MCP**, ikke ved at redigere filer i dette repo direkte.
4. **E-E-A-T og indholdsstandard:** Brug et rigtigt forfatter- eller redaktionsnavn (aldrig `Humle91`), vis ét tydeligt datoformat (`Opdateret: ...`), og sigt efter 800–1.500 ord med tabeller, fejlfinding, FAQ og 3–5 interne links på hovedguider.
5. **Sproget er dansk**, tekniske termer på engelsk.
6. **Hold `docs/ROADMAP.md` og `docs/DEPLOY-PLAN.md` opdateret**, før en fase meldes færdig — "kode skrevet" er ikke det samme som "udrullet og verificeret".
7. **Commit og push i samme tur** som arbejdet er lavet.

8. **Monetisering:** Kun AdSense/displayannoncer og affiliate. Ingen WooCommerce, webshop, POD eller MWAPI.
9. **AI og billeder:** Tekstautomation bruger kun OpenRouter `:free` / `openrouter/free`; stop frem for betalt fallback. Genbrug eksisterende billeder i Pinterest-recovery; ingen ny billedgenerering.
10. **Draft-first og ejer-gates:** Nye WordPress-indlæg skal altid være `draft`. Ingen liveændringer, publicering eller Pinterest-retry uden eksplicit ejer-godkendelse. Ingen ændring af Novamira-pluginnet.
