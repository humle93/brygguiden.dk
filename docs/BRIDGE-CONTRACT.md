# Kontrakt — Brygguiden Bridge

Broen mellem Command Center og WordPress. Kort fortalt: Command Center laver kladden, plugin'et ejer tilladelserne og sørger for at siden kan rulles ud — men **publicering kræver en signeret godkendelse fra et menneske**.

- Plugin: `wp-plugin/brygguiden-bridge/` (MU-plugin)
- Klient: `tools/bridge_client.py`
- Jobkører: `tools/job_runner.py`
- Roadmap: 3.3 (applikationsadgangskode), 4.1 (udrulning af kladder), 5.1 (`ads.txt`)

## 1. Adresse og transport

Base: `https://brygguiden.dk/wp-json/brygguiden/v1`

Alle kald er `POST /jobs` med JSON-body, undtagen læsning af et enkelt job (`GET /jobs/<job_id>`) og revisionsloggen (`GET /audit?limit=20`).

## 2. Autentifikation

To lag, bevidst adskilt:

1. **WordPress:** applikationsadgangskode (Basic auth) — afgør *hvem* der kalder.
2. **Broen:** HMAC — afgør *om kaldet er fra Command Center*.

| Header | Indhold |
| --- | --- |
| `X-BG-Timestamp` | Unix-sekunder, maks. 300 s skew |
| `X-BG-Job` | job-id, 6–64 tegn `[a-zA-Z0-9_-]` |
| `X-BG-Signature` | `hex(hmac_sha256(secret, "<timestamp>\n<raw body>"))` |
| `X-BG-Approval` | kun ved `publish_job`: `hex(hmac_sha256(secret, "approve:<job_id>:<content_hash>"))` |

Hemmeligheden er `BRIDGE_SECRET` i `wp-config.php`. Den ligger ikke i databasen, så et dump lækker den ikke.

## 3. Idempotens

- Samme `X-BG-Job` + samme body-hash → det **gemte** svar returneres med `"replayed": true`. Handlingen køres ikke igen.
- Samme `X-BG-Job` + anden body → `409 bg_job_conflict`.
- Nyt job-id pr. reel ændring. Klienten genererer id og kan derfor gentage et kald efter netværksfejl uden dobbeltvirkning.

## 4. Handlinger

| `action` | Kræver capability | Virkning |
| --- | --- | --- |
| `check_permissions` | `edit_posts` | Rapport: WP/PHP-version, bruger, capabilities, plugins, permalink, sitemap-option, `ads.txt` |
| `install_dependencies` | `install_plugins` | Installerer/aktiverer kun allowlistede wp.org-plugins (Rank Math, Complianz, Site Kit) |
| `ensure_options` | `manage_options` | `/%postname%/`, `pt_post_sitemap=on`, sitemap-cache ryddes, rewrite flush. Idempotent |
| `write_ads_txt` | `manage_options` | Skriver `ads.txt`, men afviser alt der ikke matcher `google.com, pub-…, DIRECT, f08c47fec0942fa0` |
| `import_draft` | `edit_posts` | Opretter/opdaterer **kladde** og stager forslaget i `bg_bridge_pending_*`. Publiceret målside røres ikke |
| `publish_job` | `publish_posts` | Publicerer et karantænelagt forslag, hvis `content_hash` og godkendelsessignatur passer |
| `report` | `edit_posts` | Status for et job + de seneste revisionslog-poster |

## 5. Tilstande

`draft_created` · `draft_updated` · `awaiting_approval` · `published` · `applied` · `reported` · `rejected` · `forbidden` · `failed`

`awaiting_approval` er den vigtigste: Command Center har skrevet, men siden er live, så intet er ændret. Klienten får `content_hash` tilbage og skal bruge det i godkendelsen.

## 6. Draft-first, håndhævet i plugin'et

Repoets regel 1 ("altid kladde først") er ikke en konvention her — den er kodet:

- `import_draft` skriver altid `post_status = draft`.
- Både nye/opdaterede kladder og opdateringer til en **publiceret** side stages i `bg_bridge_pending_<md5(slug)>`, så live-siden aldrig røres uden godkendelse.
- `publish_job` kræver HMAC over `approve:<job_id>:<content_hash>`, altså en bevidst handling fra Command Center efter menneskelig godkendelse.

## 7. Sikkerhedsprofil

- Ingen `execute-php`, ingen vilkårlig kode — kun de syv handlinger ovenfor.
- Alt valideres server-side: `X-BG-Job` (`^[a-zA-Z0-9_-]{6,64}$`), pladsholdere (`[[…]]`, `{{…}}`), slug, `ads.txt`-format.
- Revisionslog i `bg_bridge_audit` (maks. 500 poster) med tid, handling, bruger og job-id.
- Job- og karantænelager i options med `autoload = no`, maks. 200 jobs.

## 8. Kald i praksis

```bash
export BRIDGE_SECRET='…'
export BRIDGE_URL='https://brygguiden.dk/wp-json/brygguiden/v1'
export WP_USER='redaktion'
export WP_APP_PASSWORD='xxxx xxxx xxxx xxxx xxxx xxxx'

python3 tools/bridge_client.py check_permissions
python3 tools/bridge_client.py ensure_options
python3 tools/job_runner.py --keyword 'kaffekvaern til espresso' --dry-run
python3 tools/job_runner.py --keyword 'kaffekvaern til espresso' --apply
```

Klienten er tør som standard. `--apply` kræver alle fire miljøvariabler.

## 9. Grænser

Broen kan installere, konfigurere og importere kladder. Den kan **ikke** få Google til at godkende AdSense, indeksere sider eller godkende partnerprogrammer — det er stadig 4.2, 4.3 og 5.1 i [`ROADMAP.md`](ROADMAP.md).
