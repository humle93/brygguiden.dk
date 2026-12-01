#!/usr/bin/env python3
"""Brygguiden – roadmap som data.

Fremskridtet er ikke et tal, nogen skriver i hånden. Det udledes af
statusmarkeringerne i docs/ROADMAP.md:

    | 1.4 | Dedikeret »Kontakt«-side … | ✓ 1. dec. 2026 — … | `drafts/…` |

Markeringer: ✓ = færdig · ◐ = klar til udrulning · ☐ = mangler.
Syntaksen læses række for række, så værktøjet også virker, hvis punktskemaet
ændrer sig (nye faser, andre talkolonner), og det fejler højt, hvis filen ikke
længere indeholder noget, der ligner en punkt-tabel.

Brug:
    python3 tools/roadmap_status.py            # menneskelig opsummering
    python3 tools/roadmap_status.py --json     # maskinlæsbart
    python3 tools/roadmap_status.py --write    # ret de udledte tal i filen
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
ROADMAP = ROOT / "docs" / "ROADMAP.md"

DONE = "✓"
PARTIAL = "◐"
MISSING = "☐"
MARKERS = (DONE, PARTIAL, MISSING)

# | 1.4 | Punkt | Status | Kladde |   (kolonneantal varierer mellem versioner)
POINT_ROW = re.compile(r"^\|\s*(\d+)\.(\d+)\s*\|")
PHASE_ROW = re.compile(r"^\|\s*(\d+)\.\s+([^|]+?)\s*\|\s*(\d+)\s*af\s*(\d+)\s*\|")
CLAIM_RE = re.compile(r"(\d+)\s*af\s*(\d+)\s*punkter")
PERCENT_RE = re.compile(r"\((\d+)\s*%\)")


class RoadmapError(RuntimeError):
    """Filen kan ikke læses som en roadmap."""


def _cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _marker(text: str) -> str | None:
    for marker in MARKERS:
        if marker in text:
            return marker
    return None


def analyze(path: pathlib.Path = ROADMAP) -> dict:
    if not path.exists():
        raise RoadmapError(f"finder ikke {path}")

    lines = path.read_text(encoding="utf-8").splitlines()

    points: list[dict] = []
    phases: dict[str, dict] = {}
    phase_claims: dict[str, tuple[int, int]] = {}

    for number, line in enumerate(lines, 1):
        if POINT_ROW.match(line):
            cells = _cells(line)
            identifier = cells[0].replace(" ", "")
            phase = identifier.split(".")[0]
            status = cells[2] if len(cells) > 2 else ""
            marker = _marker(status)
            if marker is None:
                raise RoadmapError(f"linje {number}: punkt {identifier} har ingen statusmarkering")
            points.append({
                "id": identifier,
                "phase": phase,
                "marker": marker,
                "line": number,
                "text": cells[1] if len(cells) > 1 else "",
                "draft": cells[3] if len(cells) > 3 else "",
            })
            continue

        phase_match = PHASE_ROW.match(line)
        if phase_match:
            phase_claims[phase_match.group(1)] = (int(phase_match.group(3)), int(phase_match.group(4)))

    if not points:
        raise RoadmapError(
            "ingen punkt-rækker fundet — filen har skiftet skema, så fremskridtet kan ikke beregnes"
        )

    for point in points:
        bucket = phases.setdefault(point["phase"], {"total": 0, "done": 0, "partial": 0, "missing": 0})
        bucket["total"] += 1
        bucket[{DONE: "done", PARTIAL: "partial", MISSING: "missing"}[point["marker"]]] += 1

    total = len(points)
    done = sum(1 for p in points if p["marker"] == DONE)
    partial = sum(1 for p in points if p["marker"] == PARTIAL)

    # Overskriften er en påstand, ikke en kilde: den holdes op mod beregningen.
    header_claim = None
    header_percent = None
    header_line = None
    for number, line in enumerate(lines[:12], 1):
        match = CLAIM_RE.search(line)
        if match:
            header_claim = (int(match.group(1)), int(match.group(2)))
            header_line = number
            percent_match = PERCENT_RE.search(line)
            if percent_match:
                header_percent = int(percent_match.group(1))
            break

    mismatches: list[str] = []
    if header_claim:
        claimed_done, claimed_total = header_claim
        if claimed_done != done or claimed_total != total:
            mismatches.append(
                f"overskriften (linje {header_line}) siger {claimed_done} af {claimed_total}, "
                f"markeringerne giver {done} af {total}"
            )
        if header_percent is not None and header_percent != percent(done, total):
            mismatches.append(
                f"overskriften siger {header_percent} %, beregningen giver {percent(done, total)} %"
            )
    else:
        mismatches.append("overskriften indeholder intet fremskridtstal at holde op mod beregningen")

    for phase, (claimed_done, claimed_total) in sorted(phase_claims.items()):
        bucket = phases.get(phase)
        if bucket is None:
            mismatches.append(f"fase {phase} er nævnt i status-tabellen men har ingen punkter")
            continue
        if (claimed_done, claimed_total) != (bucket["done"], bucket["total"]):
            mismatches.append(
                f"fase {phase} er angivet som {claimed_done} af {claimed_total}, "
                f"markeringerne giver {bucket['done']} af {bucket['total']}"
            )

    with_draft = sum(1 for p in points if p["draft"] and p["draft"].strip("—–- ") != "")

    return {
        "file": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
        "total": total,
        "done": done,
        "partial": partial,
        "missing": total - done - partial,
        "percent": percent(done, total),
        "projected_percent": percent(done + partial, total),
        "draft_coverage": percent(with_draft, total),
        "phases": {phase: phases[phase] for phase in sorted(phases)},
        "header": {"claim": header_claim, "percent": header_percent, "line": header_line},
        "mismatches": mismatches,
    }


def percent(part: int, whole: int) -> int:
    if whole <= 0:
        return 0

    return round(part * 100 / whole)


def summary(data: dict) -> str:
    return (
        f"{data['done']} af {data['total']} punkter færdige ({data['percent']} %)"
        f" · {data['partial']} klar til udrulning → {data['projected_percent']} %"
        f" · kladde-dækning {data['draft_coverage']} %"
    )


def rewrite(path: pathlib.Path = ROADMAP) -> list[str]:
    """Retter kun de udledte tal (overskrift + 'I alt'-rækken). Punkttekster røres ikke."""
    data = analyze(path)
    lines = path.read_text(encoding="utf-8").splitlines()
    changed: list[str] = []

    for index, line in enumerate(lines):
        if CLAIM_RE.search(line) and "punkter" in line and index < 12:
            new_line = re.sub(
                r"\d+\s*af\s*\d+\s*punkter",
                f"{data['done']} af {data['total']} punkter",
                line,
                count=1,
            )
            new_line = re.sub(r"\(\d+\s*%\)", f"({data['percent']} %)", new_line, count=1)
            if new_line != line:
                lines[index] = new_line
                changed.append(f"linje {index + 1}: overskrift")
            break

    for index, line in enumerate(lines):
        if line.strip().startswith("| **I alt**"):
            new_line = (
                f"| **I alt** | **{data['done']} af {data['total']} ({data['percent']} %)** "
                f"| {data['partial']} ◐ klar → {data['projected_percent']} % når udrullet |"
            )
            if new_line != line:
                lines[index] = new_line
                changed.append(f"linje {index + 1}: I alt")
            break

    if changed:
        path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    return changed


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Beregn roadmap-fremskridt ud fra statusmarkeringer.")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--write", action="store_true", help="ret de udledte tal i filen")
    parser.add_argument("--file", default=None, help="alternativ roadmap-fil")
    args = parser.parse_args(argv)

    path = pathlib.Path(args.file) if args.file else ROADMAP

    try:
        data = analyze(path)
    except RoadmapError as err:
        print(f"FEJL: {err}", file=sys.stderr)
        return 2

    if args.write:
        for change in rewrite(path):
            print(f"rettet: {change}")
        data = analyze(path)

    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(f"Roadmap : {data['file']}")
        print(f"Status  : {summary(data)}")
        for phase, bucket in data["phases"].items():
            print(
                f"  fase {phase}: {bucket['done']} af {bucket['total']} "
                f"({bucket['partial']} ◐, {bucket['missing']} ☐)"
            )
        for mismatch in data["mismatches"]:
            print(f"  MISMATCH: {mismatch}")

    return 0 if not data["mismatches"] else 1


if __name__ == "__main__":
    sys.exit(main())
