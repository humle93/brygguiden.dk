# Kladder der bevidst ikke publiceres

Bygget tager kun kladder med **mindst 800 ord** med (`MIN_WORDS` i
`tools/sitegen/pages.py`), fordi tynde sider ikke må udgives. Derfor findes der kladder
i `drafts/`, som aldrig bliver sider — de skal stå i tabellen herunder, ellers stopper
bygget med en fejl, så en kladde ikke bare kan forsvinde fra sitet uden forklaring.

En kladde forlader listen på én af to måder: den skrives op over 800 ord og bliver en
side, eller den slettes fra `drafts/`.

| Fil | Slug | Ord | Hvorfor den ikke publiceres |
| --- | --- | --- | --- |
| `drafts/02-kaffens-formaling.html` | `kaffens-formaling` | 510 | Stub fra den oprindelige 01–04-serie. Mangler 290 ord for at nå grænsen; svarer 404 både på brygguiden.dk og på GitHub Pages. |
| `drafts/03-hvorfor-smager-kaffe-sur-eller-bitter.html` | `hvorfor-smager-kaffe-sur-eller-bitter` | 302 | Stub fra samme serie. Mangler 498 ord; svarer 404 begge steder. Emnet dækkes i `espresso-smager-surt` og `smagshjulet-for-kaffe`. |
| `drafts/04-afkalkning-af-kaffemaskine.html` | `afkalkning-af-kaffemaskine` | 279 | Stub fra samme serie. Mangler 521 ord; svarer 404 begge steder. Emnet dækkes i `afkalkning-espressomaskine`. |

## Filer i `drafts/` der slet ikke er sider

- `drafts/reusable-blocks.html` er en samling genbrugsblokke (affiliate-linje,
  »du skal bruge«-bokse), ikke en kladde. Den har ingen header og indgår ikke i bygget.
- `drafts/INDEX.md` er kladdeindekset, og `drafts/figures.json` knytter hver slug til
  sit figur-emne.
