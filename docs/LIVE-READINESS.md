# Live-readiness: offentlig kontrol (kun læsning)

**Kontrolleret:** 3. december 2026. **Kilde:** frisk hentning af de præcise offentlige URL'er via browserbaseret indholdshentning. Dette er ikke en autentificeret WordPress-/Command Center-test.

| URL | Resultat | Fortolkning |
| --- | --- | --- |
| https://brygguiden.dk/ | Indhold hentet | Forside tilgængelig; viser fortsat affiliate-oplysning, selv om AdSense-only er den nyeste beslutning |
| https://brygguiden.dk/udstyrs-finder/ | HTTP 404 | Planlagt værktøj ikke live på den forventede adresse |
| https://brygguiden.dk/kaffe-beregner/ | HTTP 404 | Planlagt værktøj ikke live på den forventede adresse |
| https://brygguiden.dk/ads.txt | HTTP 404 | Skal først håndteres efter AdSense-godkendelse og med det godkendte publisher-ID |
| https://steamgears.eu/ | Indhold hentet | Forside tilgængelig; fuld drift/AdSense-status ikke bekræftet |
| https://warpstorm.online/ | Indhold hentet | Forside tilgængelig; fan-IP/AdSense-berettigelse ikke afklaret |

## Automatiske kontroller

- `tools/site_readiness.py --offline`: printer mål uden netværkskald, bruges i pull request-tests.
- `tools/site_readiness.py`: read-only GET til faste offentlige HTTPS-adresser, uden redirect-follow. Rapporterer status og registrerer 404 som et problem til gennemgang; påstår ikke at indhold virker, blot fordi HTTP returnerer 200.
- `.github/workflows/site-readiness.yml`: kan køres manuelt og er planlagt hver mandag 07:15 UTC. GitHub-schedule gælder først efter workflowet er på repositoryets default branch.
- Anvend ikke resultaterne som automatisk publicerings- eller AdSense-godkendelse.

## Afventer autenticering og egentlig driftskontrol

- Command Centers præcise `/health`-version, forbindelse og deployment-log; kræver korrekt adresse og rettigheder.
- WordPress-app-login og pluginversion pr. site; test med en ufarlig kladde, kontroller status og evt. rollback.
- Bekræft, at Autopilot-plugin ikke har aktiveret selvstændig auto-publicering.
- GSC- og AdSense-konti, indeksering, CMP, Core Web Vitals og statistikker.
- Afklar Games Workshop-IP-begrænsninger, inden Warpstorm monetiseres.

**Ingen produktionsændringer eller publicering er foretaget som del af denne kontrol.**
