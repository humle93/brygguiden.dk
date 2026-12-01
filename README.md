# brygguiden.dk

**Brygguiden** er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme på [https://brygguiden.dk](https://brygguiden.dk) (WordPress hos Simply.com).

- [Fælles 90-dages eksekveringsplan](docs/UNIFIED-90-DAY-EXECUTION-PLAN.md) — samler uge 1–12, succeskriterier, tekniske afhængigheder og kontrolbeviser
- [Bro til WordPress](docs/BRIDGE-CONTRACT.md) — signeret job-API, håndhævet draft-first, `tools/job_runner.py` og `wp-plugin/brygguiden-bridge/`
- [Kladdeindeks](drafts/INDEX.md) — 48 kladder, hver kortlagt til roadmap-punkt og live-slug
- [Roadmap](docs/ROADMAP.md) — faser, status pr. punkt og næste skridt. Procenten står kun i den fil, så den ikke kan komme til at modsige sig selv her
- [Deployplan](docs/DEPLOY-PLAN.md) — AdSense-klargøring, kontroller, adgang og rollback
- [AdSense CSS](assets/brygguiden-adsense.css) — CLS-sikret layout og annoncezoner til GeneratePress child-tema
- [Child-tema-snippet](assets/brygguiden-child-functions.php) — forfatter, én dato, Kontakt-link i footer og korrekt brand i copyright
- [Brandfix-script](tools/brygguiden_fix.py) — retter »Kaffeguiden« til »Brygguiden« via WordPress REST (tør kørsel som standard)
- [Logo](assets/brygguiden-logo.svg) og [ads.txt](assets/ads.txt)

Grundteksterne til de første 14 sider ligger i [`humle93/steamgears-site`](https://github.com/humle93/steamgears-site/tree/main/docs/library) (`kaffeguiden-*`). Sitet styres fra [Command Center](https://github.com/humle93/command-center), og de levende ændringer går gennem Command Center / MCP (se regel 3 i `AGENTS.md`).

Tests af broen kører uden WordPress: `python3 -m unittest discover -s tools/tests`.
