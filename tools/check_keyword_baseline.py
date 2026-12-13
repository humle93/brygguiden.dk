#!/usr/bin/env python3
"""Kontrollér Brygguidens søgeord i en selvstændig SQLite-backup fra Command Center."""

import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys

from cc_seed_export import OUTPUT_PATH, check_export


def audit(snapshot, keywords, main_domain=None):
    """Returnér manglende aktive ord og manglende historik for aktive ord."""
    path = snapshot.resolve(strict=True)
    if any(Path(str(path) + suffix).exists() for suffix in ("-wal", "-journal")):
        raise ValueError("Brug en selvstændig backup oprettet med SQLite .backup.")
    with closing(sqlite3.connect(path.as_uri() + "?mode=ro&immutable=1", uri=True)) as db:
        if main_domain is None:
            row = db.execute(
                "SELECT id FROM sites WHERE domain = ? COLLATE NOCASE",
                ("brygguiden.dk",),
            ).fetchone()
            if row is None:
                raise ValueError("brygguiden.dk findes ikke i databasens sites.")
            site_id = row[0]
        elif main_domain.strip().lower() == "brygguiden.dk":
            site_id = 0
        else:
            raise ValueError("Projektets TRACK_DOMAIN skal være brygguiden.dk.")

        records = dict(db.execute("""
            SELECT k.keyword, EXISTS (
                SELECT 1 FROM keyword_history AS h
                WHERE h.keyword = k.keyword
                  AND (h.site_id = k.site_id OR (k.site_id = 0 AND h.site_id IS NULL))
                  AND julianday(h.checked_at) IS NOT NULL
            )
            FROM keywords AS k WHERE k.site_id = ?
        """, (site_id,)))
    missing = [word for word in keywords if word not in records]
    unmeasured = [word for word in keywords if records.get(word) == 0]
    return missing, unmeasured


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path, help="Selvstændig backup af den valgte sites/projekts database")
    parser.add_argument("--main-domain", help="Angiv projektets verificerede TRACK_DOMAIN ved kontrol af hovedsitet (site_id 0)")
    args = parser.parse_args()
    try:
        problems = check_export()
        if problems:
            raise ValueError("; ".join(problems))
        words = [entry["keyword"] for entry in json.loads(OUTPUT_PATH.read_text())["keywords"]]
        missing, unmeasured = audit(args.snapshot, words, args.main_domain)
    except (OSError, sqlite3.Error, ValueError) as err:
        print(f"Kontrollen kunne ikke køres: {err}", file=sys.stderr)
        return 2

    tracked = len(words) - len(missing)
    print(f"{tracked}/{len(words)} aktive søgeord; {tracked - len(unmeasured)}/{len(words)} med gemt måling.")
    for label, values in (("Mangler i Keywords", missing), ("Mangler måling", unmeasured)):
        for word in values:
            print(f"{label}: {word}")
    return int(bool(missing or unmeasured))


if __name__ == "__main__":
    sys.exit(main())
