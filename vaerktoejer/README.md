# Værktøjer (90-dagesplanen, uge 2 og 5)

| Side | Kilde | Live-URL (når publiceret) |
| --- | --- | --- |
| Udstyrs-finder | [`udstyrs-finder.html`](udstyrs-finder.html) | `/udstyrs-finder/` |
| Kaffe-økonomiberegner | [`kaffe-beregner.html`](kaffe-beregner.html) | `/kaffe-beregner/` |
| Kaffeabonnement-sammenligner | [`abonnement-sammenligner.html`](abonnement-sammenligner.html) | `/abonnement-sammenligner/` |

Data ligger i [`data/products.json`](../data/products.json): udstyrskategorier med guide og `/go/`-link, abonnementer med kilde og kontroldato, og beregnerens eksempelpriser.

```
python3 tools/build_vaerktoejer.py --check          # bygger vaerktoejer/build/<slug>.html
node tools/tests/vaerktoejer_test.js vaerktoejer/build   # 30 browsertests, mobil og desktop
```

`vaerktoejer/build/` ligger i git, så WordPress kan hente præcis den byggede version fra et bestemt commit. Byg altid igen, før du committer ændringer i kilderne.

Hver side bygges til én Custom HTML-blok (`<!-- wp:html -->`), så WordPress ikke laver `<p>` og `<br>` inde i scriptet. Siderne lægges i WordPress som **kladder**; ejeren publicerer.

Abonnementsdata skal kontrolleres hver uge (onsdag, se 90-dagesplanen): opdatér `kontrolleret`, priser og vilkår, byg og opdatér kladden/siden. E-mail capture (uge 8) er ikke med endnu; det kræver en e-mailplatform.
