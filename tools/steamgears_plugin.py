#!/usr/bin/env python3
"""Henter Steamgears Autopilot fra en GitHub-udgivelse og kontrollerer pakken, før den bruges.

Baggrund: pluginnet opdaterer sig selv fra `releases/latest` og installerer kun en
pakke, hvis SHA-256 matcher den publicerede `<zip>.sha256` (se
`.planning/research/steamgears-plugin.md`). Pakken ligger ikke længere i git, så
denne vej er den samme som pluginnets: find udgivelsen, hent zip'en, hent
checksummen, sammenlign.

Værktøjet gør hentningen gentagelig og kontrolleret:

  1. læser udgivelsen fra GitHub API (nyeste, eller den version man beder om)
  2. kræver at udgivelsen har både `steamgears-autopilot-v<version>.zip` og
     `<zip>.sha256` — ellers er der intet at hente, og det siges med det samme
  3. henter pakken og afviser den, hvis SHA-256 ikke matcher den publicerede
  4. kontrollerer at pakken har én rodmappe, ingen testfiler og hverken bytecode eller `.git`
  5. kontrollerer at `Version:`, `SGAP_VERSION`, pakkenavnet og CHANGELOG-overskriften er samme version
  6. kører `php -l` på hver PHP-fil, når en PHP-binær er tilgængelig
  7. udskriver SHA-256, så en bestemt pakke kan pinnes med `--expect-sha256`

Intet skrives i git: som standard lægges zip'en i `.work/steamgears/`.

Brug:
    python3 tools/steamgears_plugin.py                       # nyeste udgivelse
    python3 tools/steamgears_plugin.py --version 7.103.0      # en bestemt udgivelse
    python3 tools/steamgears_plugin.py --check                # kontrollér uden at gemme
    python3 tools/steamgears_plugin.py --expect-sha256 <hex>  # afvis andre pakker
    python3 tools/steamgears_plugin.py --php /sti/til/php     # vælg PHP-binær

Exit: 0 = pakken er hentet og alle kontroller bestod, 1 = mindst én kontrol fejlede,
2 = kunne ikke køre (netværk, manglende udgivelse/pakke/checksum, ugyldigt argument).
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile
from pathlib import Path

API = "https://api.github.com/repos/humle93/steamgears-site/releases"
LATEST_URL = API + "/latest"
TAG_URL = API + "/tags/v{version}"
SLUG = "steamgears-autopilot"
ZIP_NAME = SLUG + "-v{version}.zip"
ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DEST = ROOT / ".work" / "steamgears"

VERSION_RE = re.compile(r"^[\s*#@]*Version:\s*([0-9][0-9A-Za-z.\-]*)\s*$", re.M)
SGAP_VERSION_RE = re.compile(r"define\(\s*['\"]SGAP_VERSION['\"]\s*,\s*['\"]([^'\"]+)['\"]")
CHANGELOG_RE = re.compile(r"^##\s+([0-9]+\.[0-9]+\.[0-9]+[0-9A-Za-z.\-]*)", re.M)
SHA256_RE = re.compile(r"\b([a-f0-9]{64})\b", re.I)

# Pakken må ikke indeholde det her: testene hører til repoet, ikke til et site.
FORBIDDEN = ("tests/", "__pycache__/", ".git/", ".DS_Store")


class FetchError(RuntimeError):
    """Kilden kunne ikke læses, eller udgivelsen er ubrugelig."""


def fetch(url: str, timeout: int = 30) -> bytes:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "brygguiden-steamgears-fetch",
            "Accept": "application/vnd.github+json, application/octet-stream;q=0.9, */*;q=0.8",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            if response.status != 200:
                raise FetchError(f"{url} svarede {response.status}")
            return response.read()
    except urllib.error.HTTPError as err:
        if err.code == 404:
            raise FetchError(f"{url} findes ikke (404) — udgivelsen eller filen er ikke lagt ud.") from err
        if err.code == 403:
            raise FetchError(
                f"{url} svarede 403 — GitHub afviste kaldet (ofte rate limit). Prøv igen senere."
            ) from err
        raise FetchError(f"{url} svarede {err.code}") from err
    except urllib.error.URLError as err:
        raise FetchError(f"kunne ikke nå {url}: {err.reason}") from err


def release(version: str | None = None) -> dict:
    """Udgivelsen fra GitHub: version, pakke-URL og checksum-URL. Fejler højlydt."""
    if version is not None and not re.fullmatch(r"[0-9][0-9A-Za-z.\-]*", version):
        raise FetchError("Ugyldigt versionsnummer")
    url = LATEST_URL if version is None else TAG_URL.format(version=version)
    raw = fetch(url)
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as err:
        raise FetchError(f"{url} svarede ikke JSON: {err}") from err
    if not isinstance(data, dict):
        raise FetchError(f"{url} svarede ikke et udgivelsesobjekt")

    tag = str(data.get("tag_name") or "")
    found = tag[1:] if tag[:1] in ("v", "V") else tag
    if not re.fullmatch(r"[0-9][0-9A-Za-z.\-]*", found):
        raise FetchError(f"udgivelsen på {url} har intet læsbart versionsnummer (tag: {tag!r})")

    if version is not None and found != version:
        raise FetchError(f"Udgivelsen har version {found}, forventede {version}")

    assets = {
        str(asset.get("name")): str(asset.get("browser_download_url"))
        for asset in (data.get("assets") or [])
        if isinstance(asset, dict) and asset.get("name") and asset.get("browser_download_url")
    }
    zip_name = ZIP_NAME.format(version=found)
    if zip_name not in assets:
        raise FetchError(
            f"udgivelsen {found} har ingen pakke ({zip_name}) — "
            f"assets: {', '.join(sorted(assets)) or 'ingen'}"
        )
    return {
        "version": found,
        "zip": assets[zip_name],
        "sha256": assets.get(zip_name + ".sha256", ""),
        "url": str(data.get("html_url") or ""),
    }


def published_checksum(url: str) -> str:
    """SHA-256 fra `<zip>.sha256` (samme format som `sha256sum`). '' når filen ikke findes."""
    if not url:
        return ""
    match = SHA256_RE.search(fetch(url).decode("utf-8", "replace"))
    return match.group(1).lower() if match else ""


class Report:
    def __init__(self) -> None:
        self.lines: list[tuple[bool, str]] = []

    def add(self, ok: bool, text: str) -> None:
        self.lines.append((ok, text))

    def failures(self) -> list[str]:
        return [text for ok, text in self.lines if not ok]


def check_package(blob: bytes, version: str, explicit_php: str | None = None) -> Report:
    report = Report()

    try:
        archive = zipfile.ZipFile(io.BytesIO(blob))
    except zipfile.BadZipFile as err:
        report.add(False, f"arkivet kan ikke åbnes: {err}")
        return report

    # Reject unsafe or ambiguous paths before extracting anything.
    all_names = archive.namelist()
    unsafe = [
        item.filename for item in archive.infolist()
        if (item.filename.startswith("/") or "\\" in item.filename
            or any(part in ("", ".", "..") or ":" in part
                   for part in item.filename.rstrip("/").split("/"))
            or stat.S_ISLNK(item.external_attr >> 16))
    ]
    if unsafe or len(all_names) != len(set(all_names)):
        report.add(False, "usikre eller dublerede ZIP-stier")
        archive.close()
        return report
    names = [name for name in all_names if not name.endswith("/")]
    report.add(bool(names), f"{len(names)} filer i pakken")

    roots = {name.split("/")[0] for name in names}
    report.add(roots == {SLUG}, f"én rodmappe ({', '.join(sorted(roots)) or 'ingen'})")

    forbidden = [name for name in names if any(part in name for part in FORBIDDEN)]
    report.add(not forbidden, "ingen testfiler, bytecode eller .git" if not forbidden
               else "uventede filer: " + ", ".join(forbidden[:5]))

    if report.failures():
        archive.close()
        return report

    with archive, tempfile.TemporaryDirectory() as tmp:
        archive.extractall(tmp)
        base = Path(tmp) / SLUG

        main_file = base / "steamgears-autopilot.php"
        if main_file.exists():
            source = main_file.read_text(encoding="utf-8", errors="replace")
            header = source[:2000]
            match = VERSION_RE.search(header)
            report.add(bool(match) and match.group(1) == version,
                       f"plugin-header: {match.group(1) if match else 'mangler'} (forventet {version})")

            match = SGAP_VERSION_RE.search(source)
            report.add(bool(match) and match.group(1) == version,
                       f"SGAP_VERSION: {match.group(1) if match else 'mangler'} (forventet {version})")
        else:
            report.add(False, "steamgears-autopilot.php mangler i pakken")

        changelog = base / "CHANGELOG.md"
        if changelog.exists():
            match = CHANGELOG_RE.search(changelog.read_text(encoding="utf-8", errors="replace"))
            report.add(bool(match) and match.group(1) == version,
                       f"CHANGELOG-overskrift: {match.group(1) if match else 'mangler'} "
                       f"(forventet {version})")
        else:
            report.add(False, "CHANGELOG.md mangler i pakken")

        php = php_binary(explicit_php)
        php_files = sorted(base.rglob("*.php"))
        if php is None:
            report.add(explicit_php is None, f"php -l ikke kørt: php findes ikke (springer {len(php_files)} filer over)")
        else:
            broken = []
            for path in php_files:
                try:
                    result = subprocess.run([php, "-l", str(path)], capture_output=True, text=True, timeout=30)
                except (OSError, subprocess.TimeoutExpired) as err:
                    broken.append(f"{path.relative_to(base).as_posix()}: {err}")
                    break
                if result.returncode != 0:
                    broken.append(f"{path.relative_to(base).as_posix()}: "
                                  f"{((result.stdout + result.stderr).strip().splitlines() or [str(result.returncode)])[-1]}")
            report.add(not broken, f"php -l: {len(php_files)} filer, "
                       + ("alle rene" if not broken else "; ".join(broken[:5])))

    return report


def php_binary(explicit: str | None = None) -> str | None:
    if explicit:
        return explicit
    found = shutil.which("php")
    if found:
        return found
    local = ROOT / ".work" / "tools" / "php" / "env" / "bin" / "php"
    return str(local) if local.exists() else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Hent og kontrollér Steamgears Autopilot-pakken.")
    parser.add_argument("--version", default=None, help="udgivelse (standard: nyeste)")
    parser.add_argument("--check", action="store_true", help="kontrollér uden at gemme zip'en")
    parser.add_argument("--dest", default=str(DEFAULT_DEST), help="mappe til den hentede zip")
    parser.add_argument("--expect-sha256", default=None, help="kræv præcis denne SHA-256")
    parser.add_argument("--php", default=None, help="PHP-binær til php -l")
    args = parser.parse_args(argv)

    try:
        found = release(args.version)
    except FetchError as err:
        print(f"FEJL: {err}", file=sys.stderr)
        return 2

    version = found["version"]
    print(f"Udgivelse : {version}  ({found['url'] or 'uden link'})")
    print(f"Pakke     : {found['zip']}")
    if not found["sha256"]:
        # Samme regel som i pluginnet: uden checksum er der ingen installation.
        print(f"FEJL: udgivelsen {version} har ingen {ZIP_NAME.format(version=version)}.sha256 — "
              "pakken må ikke bruges uden en publiceret checksum.", file=sys.stderr)
        return 1

    try:
        blob = fetch(found["zip"], timeout=60)
        published = published_checksum(found["sha256"])
    except FetchError as err:
        print(f"FEJL: {err}", file=sys.stderr)
        return 2

    digest = hashlib.sha256(blob).hexdigest()
    print(f"Størrelse : {len(blob)} bytes")
    print(f"SHA-256   : {digest}")

    if args.expect_sha256 and digest != args.expect_sha256.lower():
        print(f"[FEJL] SHA-256 er {digest}, forventede {args.expect_sha256.lower()}")
        return 1
    if not published:
        print("[FEJL] checksum-filen indeholder ingen SHA-256")
        return 1
    if digest != published:
        print(f"[FEJL] pakkens SHA-256 er {digest}, udgivelsen siger {published}")
        return 1
    print("[OK  ] SHA-256 matcher den publicerede checksum")

    report = check_package(blob, version, args.php)
    for ok, text in report.lines:
        print(f"[{'OK  ' if ok else 'FEJL'}] {text}")

    failures = report.failures()
    if failures:
        print()
        print(f"PAKKEN ER IKKE BRUGBAR — {len(failures)} kontrol(ler) fejlede.")
        return 1

    if not args.check:
        dest = Path(args.dest)
        dest.mkdir(parents=True, exist_ok=True)
        target = dest / ZIP_NAME.format(version=version)
        target.write_bytes(blob)
        print(f"Gemt      : {target}")

    print()
    print("PAKKEN ER KONTROLLERET — version, checksum, pakkeindhold, dokumentation og syntaks stemmer.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
