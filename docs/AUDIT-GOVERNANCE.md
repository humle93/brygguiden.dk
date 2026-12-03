# Auditstandard — 2026-12-03

Gældende for Brygguiden og Command Center. Beslutningen 29/11 om AdSense alene for de tre eksisterende sites har forrang. Affiliate-funktioner bevares, men er på pause for disse sites. Ingen ændring af eksisterende links eller konti uden særskilt beslutning.

## Status
Dokumenteret → Implementeret → Testet → Udrullet → Verificeret. Registrér bevis (commit, testresultat, deploy-version, dateret live-kontrol) for hvert trin. Kun verificeret tæller som driftsfærdig. Kladder er ikke publicerede leverancer. Historiske roadmap-tal er ikke driftsprocenter.

## Publicering
Kladde-først. Ingen automatisk publicering. Kontrollér både Command Center og plugin-konfiguration før udrulning; en dokumentationsregel er ikke en teknisk gate.

## Åbne kontroller
- [ ] Live-version og autentificeret health for Command Center.
- [ ] WordPress-forbindelse og plugin-version pr. site; test med kladde og rollback.
- [ ] Verificér at auto-publicering er slået fra og at alle skriveveje respekterer godkendelse.
- [ ] GSC-data, CMP, CWV, AdSense-status og Cloudflare live-test.
- [ ] Begræns AI-admin til nødvendige scopes; kontrollér audit og destruktive handlinger.
- [ ] Projektdashboard: vis separat implementerings- og driftsstatus, ingen opdigtede procenter.
- [ ] Brygguiden: verificér tre værktøjer, artikel-URL'er og kladdeudrulning; affiliate-mål er historiske.
- [ ] Synkronisér eventuelle åbne roadmap-branches før merge.

Ingen live-kontrol er udført af denne dokumentationsændring.
