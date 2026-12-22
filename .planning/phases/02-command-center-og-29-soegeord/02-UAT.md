---
status: testing
phase: 02-command-center-og-29-soegeord
source: [02-01-SUMMARY.md, 02-VERIFICATION.md, 02-02-PLAN.md, 02-LIVE-20261217.md]
started: 2026-12-17T06:10:54.991736+00:00
updated: 2026-12-17T10:07:56.032411+00:00
---

## Current Test

number: 4
name: Første måling af søgeord
expected: |
  Command Center skal vise 29 aktive søgeord med en gemt måling for hvert. Jeg fandt alle 29 søgeord i Brygguidens projekt, men ingen gemte målinger. Viser din oversigt også 0 af 29? Svar i så fald „mangler målinger“.
awaiting: user response

## Tests

### 1. WordPress connection
expected: The connection test for brygguiden.dk is green in Command Center under Moduler → Forbindelser.
result: pass

### 2. Draft and SVG synchronization
expected: All 63 consumer pages including the three tools are synchronized as drafts, and all 63 SVGs are available at the configured WordPress upload path.
result: pass

### 3. W3TC object cache
expected: The owner-approved file engine is active, Object Caching is above zero, and no new Redis bypass files appear.
result: pass
evidence: W3TC file, 28/159 cachetræffere, ingen Redis-bypassfiler i de kontrollerede mapper.

### 4. Første måling af søgeord
expected: Command Center shows 29 active imported keywords and their first saved baseline measurement.
result: [pending]

### 5. Draft-first delivery
expected: One Indholdsmaskinen test run creates a WordPress draft without publishing.
result: [pending]

## Summary

total: 5
passed: 3
issues: 0
pending: 2
skipped: 0
blocked: 0

## Gaps
