"""Tests for tools/steamgears_plugin.py — uden netværk og uden PHP.

Kør:
    python3 -m unittest discover -s tools/tests -v

Værktøjet er den vej, der henter pluginnet; dets vigtigste egenskab er at sige nej.
Derfor prøves hver regel for sig: en udgivelse uden pakke, en udgivelse uden
checksum, en pakke hvis SHA-256 ikke matcher, og en kilde der ikke kan læses.
"""

from __future__ import annotations

import contextlib
import hashlib
import io
import json
import pathlib
import sys
import tempfile
import unittest
import zipfile
from unittest.mock import patch

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import steamgears_plugin as sg  # noqa: E402

VERSION = "7.103.0"
ZIP_URL = (
    "https://github.com/humle93/steamgears-site/releases/download/"
    f"v{VERSION}/steamgears-autopilot-v{VERSION}.zip"
)
SHA_URL = ZIP_URL + ".sha256"


def plugin_zip(version: str = VERSION) -> bytes:
    """En pakke med samme form som den rigtige: én rodmappe, header, SGAP_VERSION, changelog."""
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w") as archive:
        archive.writestr(
            "steamgears-autopilot/steamgears-autopilot.php",
            "<?php\n/**\n * Plugin Name: Steamgears Autopilot\n"
            f" * Version: {version}\n */\ndefine('SGAP_VERSION', '{version}');\n",
        )
        archive.writestr(
            "steamgears-autopilot/CHANGELOG.md",
            f"# Patch notes\n\n## {version} — 2026-12-01\n\n- Noget nyt\n",
        )
    return buffer.getvalue()


def release_body(assets: list[dict], version: str = VERSION) -> bytes:
    return json.dumps(
        {
            "tag_name": "v" + version,
            "html_url": f"https://github.com/humle93/steamgears-site/releases/tag/v{version}",
            "body": "Release notes",
            "assets": assets,
        }
    ).encode()


def assets(version: str = VERSION, zip_url: str = ZIP_URL, sha_url: str | None = SHA_URL) -> list[dict]:
    zip_name = f"steamgears-autopilot-v{version}.zip"
    found = [{"name": zip_name, "browser_download_url": zip_url}]
    if sha_url is not None:
        found.append({"name": zip_name + ".sha256", "browser_download_url": sha_url})
    return found


class Source:
    """Stand-in for sg.fetch: svarer kun på de URLs testen har lagt ind."""

    def __init__(self, responses: dict[str, bytes]) -> None:
        self.responses = responses
        self.calls: list[str] = []

    def __call__(self, url: str, timeout: int = 30) -> bytes:
        self.calls.append(url)
        if url not in self.responses:
            raise sg.FetchError(f"{url} findes ikke (404)")
        return self.responses[url]


class SteamgearsPluginTests(unittest.TestCase):
    def setUp(self) -> None:
        self._fetch = sg.fetch
        self._php = sg.php_binary
        sg.php_binary = lambda explicit=None: None  # ingen PHP i denne kørsel

    def tearDown(self) -> None:
        sg.fetch = self._fetch
        sg.php_binary = self._php

    def source(self) -> Source:
        payload = plugin_zip()
        digest = hashlib.sha256(payload).hexdigest()
        return Source({
            sg.LATEST_URL: release_body(assets()),
            ZIP_URL: payload,
            SHA_URL: f"{digest}  steamgears-autopilot-v{VERSION}.zip\n".encode(),
        })

    def run_main(self, source: Source, *argv: str) -> tuple[int, str]:
        sg.fetch = source
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = sg.main(list(argv))
        return code, out.getvalue() + err.getvalue()

    # --- udgivelsen ---------------------------------------------------------

    def test_release_gives_version_and_asset_urls(self):
        sg.fetch = self.source()
        found = sg.release()
        self.assertEqual(found["version"], VERSION)
        self.assertEqual(found["zip"], ZIP_URL)
        self.assertEqual(found["sha256"], SHA_URL)

    def test_release_without_a_zip_asset_is_refused(self):
        sg.fetch = Source({sg.LATEST_URL: release_body([])})
        with self.assertRaises(sg.FetchError) as caught:
            sg.release()
        self.assertIn("ingen pakke", str(caught.exception))

    def test_tag_without_a_version_is_refused(self):
        sg.fetch = Source({sg.LATEST_URL: json.dumps({"tag_name": "", "assets": []}).encode()})
        with self.assertRaises(sg.FetchError) as caught:
            sg.release()
        self.assertIn("versionsnummer", str(caught.exception))

    def test_a_named_version_reads_that_tag(self):
        source = self.source()
        source.responses[sg.TAG_URL.format(version=VERSION)] = source.responses[sg.LATEST_URL]
        sg.fetch = source
        found = sg.release(VERSION)
        self.assertEqual(found["version"], VERSION)
        self.assertIn(sg.TAG_URL.format(version=VERSION), source.calls)

    def test_requested_version_mismatch_is_refused(self):
        source = self.source()
        source.responses[sg.TAG_URL.format(version="7.999.0")] = source.responses[sg.LATEST_URL]
        sg.fetch = source
        with self.assertRaisesRegex(sg.FetchError, "forventede"):
            sg.release("7.999.0")

    def test_unsafe_archive_is_refused_before_extraction(self):
        for name in ("steamgears-autopilot/../evil.php", "/absolute.php", "steamgears-autopilot/evil\\\\file.php"):
            with self.subTest(name=name):
                buf = io.BytesIO()
                with zipfile.ZipFile(buf, "w") as archive:
                    archive.writestr(name, "<?php")
                with patch.object(zipfile.ZipFile, "extractall") as extract:
                    self.assertTrue(sg.check_package(buf.getvalue(), VERSION).failures())
                    extract.assert_not_called()

    def test_explicit_php_is_forwarded(self):
        with patch.object(sg, "php_binary", return_value="/test/php") as php:
            with patch.object(sg.subprocess, "run") as run:
                run.return_value.returncode = 0
                code, output = self.run_main(self.source(), "--check", "--php", "/test/php")
                self.assertEqual(code, 0, output)
                php.assert_called_once_with("/test/php")
                self.assertEqual(run.call_args.args[0][:2], ["/test/php", "-l"])

    def test_explicit_unavailable_php_fails(self):
        with patch.object(sg, "php_binary", return_value="/missing/php"):
            with patch.object(sg.subprocess, "run", side_effect=FileNotFoundError("missing")):
                code, output = self.run_main(self.source(), "--check", "--php", "/missing/php")
                self.assertEqual(code, 1, output)

    # --- vejen igennem main() ----------------------------------------------

    def test_a_verified_package_passes(self):
        code, output = self.run_main(self.source(), "--check")
        self.assertEqual(code, 0, output)
        self.assertIn("SHA-256 matcher", output)
        self.assertIn(f"plugin-header: {VERSION}", output)
        self.assertIn("PAKKEN ER KONTROLLERET", output)

    def test_a_mismatched_checksum_is_refused(self):
        source = self.source()
        source.responses[SHA_URL] = ("0" * 64 + "  steamgears-autopilot-v7.103.0.zip\n").encode()
        code, output = self.run_main(source, "--check")
        self.assertEqual(code, 1, output)
        self.assertIn("udgivelsen siger", output)

    def test_a_release_without_checksum_is_refused(self):
        source = self.source()
        source.responses[sg.LATEST_URL] = release_body(assets(sha_url=None))
        code, output = self.run_main(source, "--check")
        self.assertEqual(code, 1, output)
        self.assertIn("ingen", output)
        self.assertIn("checksum", output)

    def test_an_expected_sha256_must_match(self):
        code, output = self.run_main(self.source(), "--check", "--expect-sha256", "f" * 64)
        self.assertEqual(code, 1, output)
        self.assertIn("forventede", output)

    def test_the_package_is_written_when_no_check_is_asked_for(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, output = self.run_main(self.source(), "--dest", tmp)
            self.assertEqual(code, 0, output)
            saved = pathlib.Path(tmp) / f"steamgears-autopilot-v{VERSION}.zip"
            self.assertTrue(saved.is_file(), output)
            self.assertEqual(hashlib.sha256(saved.read_bytes()).digest(),
                             hashlib.sha256(plugin_zip()).digest())

    def test_an_unreadable_source_exits_with_two(self):
        code, output = self.run_main(Source({}), "--check")
        self.assertEqual(code, 2, output)
        self.assertIn("FEJL", output)


if __name__ == "__main__":
    unittest.main(verbosity=2)
