---
phase: 02
slug: command-center-og-29-soegeord
status: validated
nyquist_compliant: false
---

# Fase 2 — validering

De fem ejerbekræftelser er bevaret i 02-UAT.md. Den efterfølgende læsekontrol den 14. december 2026 fandt en afvigelse, der blokerer faseafslutningen.

| Krav | Gentagelig kontrol | Resultat |
|---|---|---|
| CMD-01 | Forbindelsesbadge i Command Center | Ejerbekræftet. En direkte REST-læsning beviser ikke forbindelsen gennem Command Center. |
| CMD-02 | `python3 -B tools/check_keyword_baseline.py SNAPSHOT` mod en selvstændig SQLite-backup | Testet med fixtures. Ingen produktionsbackup til rådighed. |
| CMD-03 | `python3 -B tools/check_wp_delivery.py --post-id ID` med WP_USER og WP_APP_PASSWORD | Aktuel status kan kontrolleres med kendt test-id. Oprindelse og publiceringshistorik kræver kørselslog eller ejerobservation. |
| CMD-04 | `python3 -B tools/check_wp_delivery.py`, tilføj `--drafts` for REST | 0/63 SVG'er godkendt på de planlagte URL'er. Stikprøve espressomaskine.svg gav HTTP 404. W3TC viste 83/90 objektcachetræffere med Disk. Kladder kræver autentificering. |

Kontrollen bruger alene GET mod brygguiden.dk. Fravær af nye Redis-markørfiler kræver adgang til serverens filhistorik. Den lokale suite bestod med 63 tests og alle syv kontroller i tools/verify.py. En test af produktionsdata skal fortsat gentages efter afklaring af SVG-stien.

## Genkontrol efter gendannelse 14. december 2026

Efter ejerens godkendelse blev alle 63 SVG-filer fra `assets/img/` gendannet via Novamira under `/wp-content/uploads/brygguiden/img/`. Alle 63 offentlige svar matchede repository-filerne byte for byte. Den efterfølgende kørsel af `python -B tools/check_wp_delivery.py` fandt 63/63 gyldige SVG-filer og 47/101 W3TC-diskcachetræffere. SVG-afvigelsen er lukket. Denne kontrol omfattede alene billeder og cache.
