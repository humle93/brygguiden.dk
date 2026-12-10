#!/usr/bin/env python3
"""Brygguiden – ét kald til hele verifikationen.

Kører de kontroller, der ellers bliver gjort i hånden, og fejler med exit != 0
hvis bare én af dem ikke består:

  1. Broens tests (tools/tests) kører grønt
  2. Alle Python-filer kompilerer
  3. Alle relative links i README peger på filer, der findes
  4. Push-scriptet kan ikke genindføre en publish-status
  5. PHP-filerne har <?php og balancerede kode-braces (ABSPATH-guard i plugins)
  6. Roadmap-fremskridtet kan beregnes ud fra statusmarkeringerne
  7. Ingen fil uden for roadmapen indeholder et håndskrevet fremskridtstal

Brug:
    python3 tools/verify.py            # menneskelig rapport
    python3 tools/verify.py --json     # maskinlæsbart

Exit: 0 = alt grønt, 1 = mindst én kontrol fejlede, 2 = kunne ikke køre.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys

# Et grønt kald må ikke efterlade bytecode i arbejdstræet: verifikationen skal
# kunne gentages, uden at `git status` viser noget, der kan forveksles med en
# indholdsændring. Sættes før importen af det lokale modul, som ellers skriver
# tools/__pycache__.
sys.dont_write_bytecode = True

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import roadmap_status  # noqa: E402

SKIP_DIRS = {".git", "__pycache__", ".work", "node_modules", "wp-content"}
REQUIRED_TESTS = 26


class Result:
    def __init__(self, name: str, ok: bool, detail: list[str] | None = None, note: str | None = None):
        self.name = name
        self.ok = ok
        self.detail = detail or []
        self.note = note

    def as_dict(self) -> dict:
        return {"check": self.name, "ok": self.ok, "detail": self.detail, "note": self.note}


def walk(pattern: str) -> list[pathlib.Path]:
    """Finder filer under ROOT og springer build-/cache-mapper over.

    Der sammenlignes på den *relative* sti: ellers ville et repo, der selv ligger
    i en mappe med et navn fra SKIP_DIRS (fx en midlertidig .work-kopi), blive
    sprunget helt over — og så består kontrollen uden at have set noget.
    """
    found = []
    for path in ROOT.rglob(pattern):
        relative = path.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in relative.parts[:-1]):
            continue
        found.append(path)

    return sorted(found)


def strip_code(text: str) -> str:
    """Fjerner kommentarer og strenge, så escapede regex-braces ikke tælles som kode.

    Rækkefølgen er vigtig: strenge fjernes *før* linjekommentarer, ellers bliver
    en URL som 'https://…' inde i en streng klippet ved '//', og resten af filen
    står tilbage som ubalanceret kode.
    """
    text = re.sub(r"/\*.*?\*/", "", text, flags=re.S)
    text = re.sub(r"'(?:\\.|[^'\\])*'", "''", text, flags=re.S)
    text = re.sub(r'"(?:\\.|[^"\\])*"', '""', text, flags=re.S)
    text = re.sub(r"//.*", "", text)
    text = re.sub(r"#(?![^\n]*\?>).*", "", text)

    return text


def check_tests() -> Result:
    process = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tools/tests"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        # Testkørslen importerer testmoduler og broklient; den skal heller ikke
        # skrive __pycache__ i repoet.
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )
    output = process.stderr + process.stdout
    ran = re.search(r"Ran (\d+) tests?", output)
    count = int(ran.group(1)) if ran else 0

    detail = [line for line in output.splitlines() if line.startswith(("FAILED", "OK", "Ran ", "ERROR", "FAIL:"))]
    ok = process.returncode == 0 and count >= REQUIRED_TESTS

    if not ok and process.returncode == 0 and count < REQUIRED_TESTS:
        detail.append(f"kun {count} tests kørt, forventede mindst {REQUIRED_TESTS}")

    return Result(f"tests ({count}/{REQUIRED_TESTS})", ok, detail)


def check_compile() -> Result:
    files = walk("*.py")
    if not files:
        return Result("python-kompilering", False, ["ingen Python-filer fundet — søgningen fejlede"])

    errors: list[str] = []
    for path in files:
        # compile() giver samme syntakskontrol som py_compile, men uden at
        # skrive en .pyc-fil ved siden af kilden.
        try:
            compile(path.read_bytes(), str(path), "exec")
        except (SyntaxError, ValueError) as err:
            message = getattr(err, "msg", None) or str(err)
            errors.append(f"{path.relative_to(ROOT)}: {str(message).strip().splitlines()[-1]}")

    return Result(f"python-kompilering ({len(files)} filer)", not errors, errors)


def check_readme_links() -> Result:
    readme = ROOT / "README.md"
    if not readme.exists():
        return Result("README-links", False, ["README.md findes ikke"])

    text = readme.read_text(encoding="utf-8")
    targets = re.findall(r"\]\(([^)\s]+)\)", text)
    missing: list[str] = []
    checked = 0

    for target in targets:
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        checked += 1
        if not (readme.parent / target.split("#")[0]).exists():
            missing.append(target)

    detail = [f"mangler: {m}" for m in missing]
    if not detail:
        detail = [f"{checked} relative links peger på eksisterende filer"]

    return Result(f"README-links ({checked})", not missing, detail)


def check_push_script() -> Result:
    path = ROOT / "tools" / "brygguiden_push.py"
    if not path.exists():
        return Result("push-script", False, ["tools/brygguiden_push.py findes ikke"])

    text = path.read_text(encoding="utf-8")
    problems: list[str] = []

    if re.search(r"[\"']status[\"']\s*:\s*[\"']publish[\"']", text):
        problems.append("payload sætter status: publish")
    if re.search(r"post_status[^\n]*publish", text):
        problems.append("post_status sættes til publish")
    if not re.search(r"DRAFT_STATUS\s*=\s*[\"']draft[\"']", text):
        problems.append("DRAFT_STATUS = draft mangler")

    return Result("push-script (altid kladde)", not problems, problems or ["ingen publish-status i scriptet"])


def check_php() -> Result:
    files = walk("*.php")
    if not files:
        return Result("PHP-struktur", False, ["ingen PHP-filer fundet"])

    php_bin = shutil.which("php")
    problems: list[str] = []
    for path in files:
        name = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        code = strip_code(text)

        if not text.lstrip().startswith("<?php"):
            problems.append(f"{name}: starter ikke med <?php")
        # ABSPATH-guarden kræves kun af plugin-kode. Snippets i drafts/ indsættes
        # via et snippet-plugin og har ingen ABSPATH at tjekke imod.
        if name.startswith("wp-plugin/") and "ABSPATH" not in text:
            problems.append(f"{name}: mangler ABSPATH-guard")
        braces = code.count("{") - code.count("}")
        parens = code.count("(") - code.count(")")
        if braces or parens:
            problems.append(f"{name}: ubalanceret kode (braces {braces:+d}, parens {parens:+d})")
        if php_bin:
            lint = subprocess.run([php_bin, "-l", str(path)], capture_output=True, text=True)
            if lint.returncode != 0:
                msg = (lint.stderr or lint.stdout).strip().splitlines()[-1]
                problems.append(f"{name}: php -l fejl ({msg})")

    if php_bin:
        note = None
        detail = problems or [f"{len(files)} PHP-filer: <?php, guards, balanceret kode og php -l OK"]
    else:
        note = "php -l er ikke kørt: php findes ikke i miljøet"
        detail = problems or [f"{len(files)} PHP-filer: <?php, guards og balanceret kode"]

    return Result(f"PHP-struktur ({len(files)})", not problems, detail, note)


def check_roadmap() -> dict | None:
    try:
        data = roadmap_status.analyze()
    except roadmap_status.RoadmapError as err:
        return {"result": Result("roadmap-beregning", False, [str(err)]), "data": None}

    detail = [roadmap_status.summary(data)]
    for phase, bucket in data["phases"].items():
        detail.append(f"fase {phase}: {bucket['done']} af {bucket['total']}")

    return {
        "result": Result("roadmap-beregning", not data["mismatches"], detail + data["mismatches"]),
        "data": data,
    }


def check_no_handwritten_numbers() -> Result:
    """Fremskridtstal må kun stå i roadmapen, hvor de er beregnede og kontrollerede.

    Mønstrene er bevidst uafhængige af det aktuelle punkttal, så kontrollen også
    fanger et gammelt tal efter et skema-skift (fx "21 af 40 punkter" i en fil,
    hvor roadmapen nu har 39).
    """
    patterns = [
        re.compile(r"\b\d+\s+af\s+\d+\s+punkter\b"),
        re.compile(r"\b\d+\s*%\s*(færdig|færdigt|klar|kladde)"),
        re.compile(r"\b\d+\s+punkter\b"),
        re.compile(r"\balle\s+\d+\s+punkter\b"),
    ]

    offenders: list[str] = []
    for path in walk("*.md"):
        if path.parent.name == "docs" and path.name == "ROADMAP.md":
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for pattern in patterns:
                if pattern.search(line):
                    offenders.append(f"{path.relative_to(ROOT).as_posix()}:{number}: {line.strip()[:90]}")
                    break

    detail = offenders or ["ingen håndskrevne fremskridtstal uden for docs/ROADMAP.md"]

    return Result("ingen håndskrevne fremskridtstal", not offenders, detail)


def run() -> list[Result]:
    results = [
        check_tests(),
        check_compile(),
        check_readme_links(),
        check_push_script(),
        check_php(),
    ]

    roadmap = check_roadmap()
    results.append(roadmap["result"])
    results.append(check_no_handwritten_numbers())

    return results


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Kør hele verifikationen for brygguiden.dk.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    results = run()
    failed = [result for result in results if not result.ok]

    if args.json:
        print(json.dumps([result.as_dict() for result in results], ensure_ascii=False, indent=2))
    else:
        for result in results:
            print(f"[{'OK  ' if result.ok else 'FEJL'}] {result.name}")
            for line in result.detail:
                print(f"         {line}")
            if result.note:
                print(f"         note: {result.note}")
        print()
        if failed:
            print(f"VERIFIKATION FEJLEDE — {len(failed)} af {len(results)} kontroller:")
            for result in failed:
                print(f"  - {result.name}")
        else:
            print(f"VERIFIKATION OK — {len(results)} kontroller bestået")

    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
