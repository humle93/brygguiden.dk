---
phase: "02"
slug: command-center-og-29-soegeord
status: blocked
asvs_level: 1
threats_open: 2
created: "2026-12-14"
---

# Fase 2 — sikkerhed

Statisk gennemgang af fasekode og planer ved generisk audit-agent. Ingen risici er accepteret.

| ID | Grænse | Fund | Niveau | Status |
|---|---|---|---|---|
| T-02-01 | WP-legitimationsoplysninger til REST-origin | Den eksisterende skriveklient i tools/brygguiden_push.py skal begrænse autentificering til den betroede HTTPS-origin, også ved omdirigering. | Høj | Åben |
| T-02-02 | Kladdejob til eksisterende indhold | Skriveklienten kan ændre en eksisterende offentlig side til kladde. Bevar offentlig status og indhold. | Høj | Åben |
| T-02-03 | Søgeord til landingssider | Eksportøren kontrollerer unikke slugs og kanoniske mål-URL'er. | Middel | Lukket |
| T-02-04 | Automatisk udgivelse | Skriveklientens payload bruger fast kladdestatus ved oprettelse og opdatering. | Høj | Lukket |

Fasen afventer rettelser eller ejerens udtrykkelige risikoaccept. Den nye læseklient anvender fast HTTPS-origin og afviser omdirigeringer.
