#!/usr/bin/env python3
"""Brygguiden – jobkører: søgeord -> blueprint -> validering -> kladde -> bevis.

Kører hele kæden mod broen (docs/BRIDGE-CONTRACT.md) og skriver et bevis pr.
job i reports/jobs/. Beviset er det, roadmap-verifikationsloggen kan bygges på.

    python3 tools/job_runner.py --keyword 'kaffekvaern til espresso'
    python3 tools/job_runner.py --keyword 'kaffekvaern til espresso' --apply
    python3 tools/job_runner.py --publish --job-id draft-abc --slug kaffekvaern --content-hash abc…

Tør kørsel som standard. --apply kræver BRIDGE_SECRET og en applikations­adgangskode.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys
from datetime import datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from sitegen.editorial import reason  # noqa: E402

import blueprint as bp  # noqa: E402
from bridge_client import BridgeClient, BridgeError, approval_signature, new_job_id  # noqa: E402

REPORTS = ROOT / "reports" / "jobs"


def write_evidence(job_id: str, keyword: str, package: dict, state: str, result: dict, words: int) -> pathlib.Path:
    REPORTS.mkdir(parents=True, exist_ok=True)
    path = REPORTS / f"{job_id}.md"
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        f"# Job {job_id}",
        "",
        f"- **Tid:** {stamp}",
        f"- **Søgeord:** {keyword}",
        f"- **Slug:** `{package.get('slug', '')}`",
        f"- **Ord:** {words}",
        f"- **Tilstand:** `{state}`",
        f"- **content_hash:** `{result.get('content_hash', '')}`",
    ]
    for key in ("post_id", "preview", "permalink", "message", "error"):
        if result.get(key):
            lines.append(f"- **{key}:** {result[key]}")

    lines += ["", "## Maskinelt svar", "", "```json", json.dumps(result, ensure_ascii=False, indent=2), "```", ""]
    path.write_text("\n".join(lines), encoding="utf-8")

    return path


def run(args) -> int:
    if args.blueprint:
        package = json.loads(pathlib.Path(args.blueprint).read_text(encoding="utf-8"))
    else:
        package = bp.build(args.keyword, slug=args.slug)

    issue = reason(package.get("slug"), *package.values())
    if issue:
        print(f"STOP: {issue}", file=sys.stderr)
        return 1
    problems = bp.validate(package)
    words = bp.word_count(package.get("content_html", ""))

    print(f"Søgeord : {package.get('focus_keyword', '')}")
    print(f"Slug    : {package.get('slug', '')}")
    print(f"Ord     : {words} (krav: {bp.MIN_WORDS})")
    print(f"Titel   : {package.get('title', '')}")

    if problems:
        print("\nSTOP — blueprintet er ikke klart:")
        for problem in problems:
            print(f"  - {problem}")
        print("\nUdfyld teksten (eller ret blueprintet) og kør igen. Intet er sendt.")
        return 1

    job_id = args.job_id or new_job_id("draft")

    if not args.apply:
        print(f"\nTØR KØRSEL: klar til import som kladde. Job-id: {job_id}")
        print("Tilføj --apply for at sende til broen.")
        return 0

    client = BridgeClient()
    try:
        status, result = client.call("import_draft", package, job_id=job_id)
    except BridgeError as err:
        print(f"Broen svarede ikke: {err}", file=sys.stderr)
        return 2

    state = str(result.get("state", "unknown"))
    path = write_evidence(job_id, package.get("focus_keyword", ""), package, state, result, words)

    print(f"\nHTTP {status} · tilstand: {state}")
    print(f"Bevis skrevet: {path.relative_to(ROOT)}")

    if state == "awaiting_approval":
        print("\nSiden er publiceret i forvejen. Intet er ændret på live-siden.")
        print("Godkend med:")
        print(
            f"  python3 tools/job_runner.py --publish --job-id {job_id} "
            f"--slug {package.get('slug')} --content-hash {result.get('content_hash')}"
        )

    return 0 if status == 200 and result.get("ok") else 1


def publish(args) -> int:
    if reason(args.slug):
        print("STOP: intern driftsguide", file=sys.stderr)
        return 1
    if not (args.job_id and args.slug and args.content_hash):
        print("--publish kræver --job-id, --slug og --content-hash", file=sys.stderr)
        return 2

    client = BridgeClient()
    if not client.secret:
        print("BRIDGE_SECRET mangler — kan ikke signere godkendelsen.", file=sys.stderr)
        return 2

    approval = approval_signature(client.secret, args.job_id, args.content_hash)
    payload = {"slug": args.slug, "content_hash": args.content_hash}

    try:
        status, result = client.call("publish_job", payload, job_id=args.job_id, approval=approval)
    except BridgeError as err:
        print(f"Broen svarede ikke: {err}", file=sys.stderr)
        return 2

    print(json.dumps(result, ensure_ascii=False, indent=2))

    return 0 if status == 200 and result.get("ok") else 1


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Kør et blueprint som kladde gennem broen.")
    parser.add_argument("--keyword")
    parser.add_argument("--slug")
    parser.add_argument("--blueprint", help="sti til JSON-blueprint")
    parser.add_argument("--job-id", dest="job_id")
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--publish", action="store_true", help="publicér et afventende forslag")
    parser.add_argument("--content-hash", dest="content_hash")
    args = parser.parse_args(argv)

    if args.publish:
        return publish(args)

    if not args.keyword and not args.blueprint:
        parser.error("angiv --keyword eller --blueprint")

    return run(args)


if __name__ == "__main__":
    sys.exit(main())
