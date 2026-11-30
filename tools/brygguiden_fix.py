#!/usr/bin/env python3
"""Brygguiden – brand- og forfatterfix via WordPress REST (roadmap 1.5 + dele af 1.6).

Retter det gamle brandnavn »Kaffeguiden« til »Brygguiden« i site-titel,
indlæg, sider og menupunkter.

Standard er TØR KØRSEL: scriptet læser kun og skriver en rapport.
Med --apply skrives ændringerne (kræver WP_USER + WP_APP_PASSWORD).

Brug:
    python3 tools/brygguiden_fix.py                  # tør kørsel mod brygguiden.dk
    WP_USER=... WP_APP_PASSWORD=... python3 tools/brygguiden_fix.py --apply

Adgangskoden er en WordPress-applikationsadgangskode
(Brugere → Profil → Applikationsadgangskoder), ikke brugerens login.
Slugs rettes IKKE automatisk – /om-kaffeguiden/ skal have en 301 i Redirection.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request

BASE = os.environ.get("WP_URL", "https://brygguiden.dk").rstrip("/")
API = f"{BASE}/wp-json/wp/v2"
USER = os.environ.get("WP_USER", "")
APP_PASSWORD = os.environ.get("WP_APP_PASSWORD", "")

# Rækkefølge er vigtig: store bogstaver før små.
REPLACEMENTS = (
    ("Kaffeguiden", "Brygguiden"),
    ("Kaffeguide", "Brygguide"),
    ("kaffeguiden", "brygguiden"),
    ("kaffeguide", "brygguide"),
)

TEXT_FIELDS = ("title", "content", "excerpt")
COLLECTIONS = ("posts", "pages")


def request(path: str, *, method: str = "GET", payload: dict | None = None) -> tuple[int, object]:
    url = path if path.startswith("http") else f"{API}{path}"
    data = None
    headers = {"Accept": "application/json", "User-Agent": "brygguiden-fix/1.0"}

    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"

    if USER and APP_PASSWORD:
        token = base64.b64encode(f"{USER}:{APP_PASSWORD}".encode("utf-8")).decode("ascii")
        headers["Authorization"] = f"Basic {token}"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8") or "null")
    except urllib.error.HTTPError as err:
        body = err.read().decode("utf-8", "replace")[:400]
        return err.code, {"error": body}


def field_value(item: dict, field: str) -> str:
    value = item.get(field)
    if isinstance(value, dict):
        return value.get("raw") or value.get("rendered") or ""
    return value or ""


def rewrite(text: str) -> str:
    for old, new in REPLACEMENTS:
        text = text.replace(old, new)
    return text


def fetch_all(collection: str, with_auth: bool) -> list[dict]:
    items: list[dict] = []
    page = 1
    while True:
        if with_auth:
            query = f"/{collection}?per_page=100&page={page}&status=any"
        else:
            query = f"/{collection}?per_page=100&page={page}"
        status, data = request(query)
        if status != 200 or not isinstance(data, list) or not data:
            break
        items.extend(data)
        page += 1
    return items


def main() -> int:
    parser = argparse.ArgumentParser(description="Ret Kaffeguiden → Brygguiden via WordPress REST.")
    parser.add_argument("--apply", action="store_true", help="skriv ændringerne (standard: tør kørsel)")
    args = parser.parse_args()

    if args.apply and not (USER and APP_PASSWORD):
        print("FEJL: --apply kræver WP_USER og WP_APP_PASSWORD i miljøet.", file=sys.stderr)
        return 2

    status, settings = request("/settings")
    findings: list[tuple[str, int, str, str]] = []  # (type, id, felt, slug)
    updates: list[tuple[str, int, dict]] = []

    if status == 200 and isinstance(settings, dict):
        dirty = {}
        for key in ("title", "description"):
            current = settings.get(key, "")
            if any(old in current for old in ("Kaffeguiden", "kaffeguiden")):
                findings.append(("settings", 0, key, current))
                dirty[key] = rewrite(current)
        if dirty:
            updates.append(("settings", 0, dirty))
    else:
        print(f"Bemærk: /settings kunne ikke læses ({status}) – site-titel springes over i denne kørsel.")

    for collection in COLLECTIONS:
        for item in fetch_all(collection, args.apply):
            dirty = {}
            for field in TEXT_FIELDS:
                current = field_value(item, field)
                if current and rewrite(current) != current:
                    findings.append((collection, int(item["id"]), field, field_value(item, "slug")))
                    dirty[field] = rewrite(current)
            if dirty:
                updates.append((collection, int(item["id"]), dirty))

    print(f"Fundet {len(findings)} forekomster i {len(updates)} objekter:\n")
    for kind, item_id, field, slug in findings:
        print(f"  {kind:<8} #{item_id:<5} {field:<8} {slug}")

    slugs = [f for k, _, _, f in findings if f and "kaffeguiden" in f]
    if slugs:
        print("\nSlugs med det gamle navn (kræver 301 via Redirection, rettes ikke automatisk):")
        for slug in sorted(set(slugs)):
            print(f"  /{slug}/")

    if not updates:
        print("\nIntet at rette.")
        return 0

    if not args.apply:
        print(f"\nTØR KØRSEL – {len(updates)} objekter ville blive opdateret. Kør med --apply for at skrive.")
        return 0

    failures = 0
    for kind, item_id, payload in updates:
        path = "/settings" if kind == "settings" else f"/{kind}/{item_id}"
        status, body = request(path, method="POST", payload=payload)
        if status not in (200, 201):
            failures += 1
            print(f"  FEJL {kind} #{item_id}: HTTP {status} {body}")
        else:
            print(f"  OK   {kind} #{item_id}")

    print(f"\nFærdig: {len(updates) - failures} opdateret, {failures} fejlede.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
