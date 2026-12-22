# brygguiden.dk

**Brygguiden** er en dansk guideside om kaffeudstyr og kaffebrygning derhjemme på [https://brygguiden.dk](https://brygguiden.dk) (WordPress hos Simply.com).

- [Fælles 90-dages eksekveringsplan](docs/UNIFIED-90-DAY-EXECUTION-PLAN.md) — samler uge 1–12, succeskriterier, tekniske afhængigheder og kontrolbeviser
- [Bro til WordPress](docs/BRIDGE-CONTRACT.md) — signeret job-API, håndhævet draft-first, `tools/job_runner.py` og `wp-plugin/brygguiden-bridge/`
- [29 søgeord til Command Center](deploy/keywords-29.json) — kanonisk 1:1-eksport (udstyr, brygmetoder, bønner, vand/vedligehold og 3 interaktive værktøjer) med `publish_policy: "draft"` og 0 kannibalisering, genereret og valideret af [`tools/cc_seed_export.py`](tools/cc_seed_export.py)
- [Kladdeindeks](drafts/INDEX.md) — 63 forbrugerkladder (heraf 3 interaktive værktøjer), hver med fil, roadmap-punkt, slug og ordtal
- [Ikke-publicerede kladder](drafts/UNPUBLISHED.md) — nu 0 stubbe under 800 ord samt filer i `drafts/`, der ikke er sider
- [Interne driftsguides](docs/drift/) — 9 interne SOP- og opsætningsguides flyttet ud af `drafts/` af hensyn til AdSense-kvalitet
- [Roadmap](docs/ROADMAP.md) — faser, status pr. punkt og næste skridt. Fremskridtet beregnes af `tools/roadmap_status.py` ud fra statusmarkeringerne i filen og skrives ikke i hånden her
- [GSD-plan](.planning/ROADMAP.md) — de samme punkter ordnet i 5 eksekveringsfaser med afhængigheder, succeskriterier, ejer- vs. agent-handling og målte blokeringer; status pr. fase beregnes med `python3 tools/roadmap_status.py --gsd`. Se også [STATE](.planning/STATE.md), [PROJECT](.planning/PROJECT.md) og [REQUIREMENTS](.planning/REQUIREMENTS.md)
- [Deployplan](docs/DEPLOY-PLAN.md) — AdSense-klargøring, kontroller, adgang og rollback
- [Caching](docs/CACHING.md) — page cache og objektcache på det levende site: målinger, Redis-bypass og kontroltrin
- [Statisk site](tools/build_site.py) — `python3 tools/build_site.py` bygger hele sitet som rene HTML-sider i `site/`; [workflowen](.github/workflows/site.yml) kører verifikation på push og PR samt publicerer mappen til GitHub Pages ved push til `main`
- [Figurer](assets/img/) — 63 SVG'er med `<title>` og unikke alt-/billedtekster, én pr. kladde, lavet af [`tools/make_figures.py`](tools/make_figures.py)
- [Open Graph-billeder](tools/make_og_images.py) — genererer standard [`assets/brygguiden-og.webp`](assets/brygguiden-og.webp) og pr-side OG-billeder (`1200×630`) til det statiske site
- [AdSense CSS](assets/brygguiden-adsense.css) — CLS-sikret layout og annoncezoner til GeneratePress child-tema
- [Child-tema-snippet](assets/brygguiden-child-functions.php) — forfatter, én dato, Kontakt-link i footer og korrekt brand i copyright
- [Brandfix-script](tools/brygguiden_fix.py) — retter »Kaffeguiden« til »Brygguiden« via WordPress REST (tør kørsel som standard)
- [Logo](assets/brygguiden-logo.svg) og [ads.txt](assets/ads.txt)

Grundteksterne til de første 14 sider ligger i [`humle93/steamgears-site`](https://github.com/humle93/steamgears-site/tree/main/docs/library) (`kaffeguiden-*`). Sitet styres fra [Command Center](https://github.com/humle93/command-center), og de levende ændringer går gennem Command Center / MCP (se regel 3 i `AGENTS.md`).

Hele verifikationen kører med ét kald: `python3 tools/verify.py` (tests, `php -l`, kompilering, links, push-script, PHP-struktur og beregnet roadmap-status). Broens, sitebyggets og søgeordseksportens tests kan også køres alene: `python3 -m unittest discover -s tools/tests`.

Sitet kan også køres helt statisk: `python3 tools/build_site.py --check` bygger `site/` ud fra de 63 forbrugerkladder, som push-scriptet sender til WordPress — 63 sider (inkl. `/udstyrs-finder/`, `/kaffe-beregner/` og `/kaffeabonnement-sammenligner/`), forside, 404, sitemap, robots og OG-billeder — og `.github/workflows/site.yml` verificerer på push/PR og publicerer mappen til GitHub Pages ved push til `main`. Siderne ligger i git som kladder, indtil de udrulles.## Planer og prioritering

- [Business, keywords og AEO (17/12/2026)](docs/BUSINESS-SEO-AEO-PLAN-2026-12-17.md) — samlet forretningsmodel, seed-prioritering og målbare gates.


