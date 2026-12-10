# Kladder der bevidst ikke publiceres

Bygget tager kun kladder med **mindst 800 ord** med (`MIN_WORDS` i
`tools/sitegen/pages.py`), fordi tynde sider ikke må udgives. Hvis der ligger en
kladde under 800 ord i `drafts/`, skal den stå i tabellen herunder — ellers
stopper bygget med en fejl, så en tynd side ikke kan snige sig med eller forsvinde
uden forklaring.

Status er nu **0 stubbe under 800 ord**: alle kladder fra den oprindelige
01–04-serie er udbygget til over 900 ord med tabeller, fejlfinding, interne links
og FAQ.

| Fil | Slug | Ord | Hvorfor den ikke publiceres |
| --- | --- | --- | --- |

## Filer i `drafts/` der slet ikke er sider

- `drafts/reusable-blocks.html` er en samling genbrugsblokke (affiliate-linje,
  »du skal bruge«-bokse), ikke en kladde. Den har ingen header og indgår ikke i bygget.
- `drafts/INDEX.md` er kladdeindekset, og `drafts/figures.json` knytter hver slug til
  sit figur-emne og sin unikke billed- og alt-tekst.
- De 9 interne drifts- og opsætningsguides er flyttet fra `drafts/nye-sider/` til
  `docs/drift/`, så de holdes helt adskilt fra det offentlige forbrugersite.
