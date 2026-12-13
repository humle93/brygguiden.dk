"""Regressionstests for repo-paritet i assets/ads.txt (MON-01).

Kør uden WordPress:
    PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools/tests -v
"""

from __future__ import annotations

import pathlib
import re
import sys
import unittest

sys.dont_write_bytecode = True

ROOT = pathlib.Path(__file__).resolve().parents[2]
ADS_TXT_PATH = ROOT / "assets" / "ads.txt"
EXPECTED_PUBLISHER_ID = "pub-3051998776166018"
VALID_ADS_LINE_RE = re.compile(r"^google\.com,\s*pub-\d{16},\s*DIRECT,\s*f08c47fec0942fa0$")


class AdsTxtParityTest(unittest.TestCase):
    def test_ads_txt_exists_with_valid_live_publisher_line(self) -> None:
        self.assertTrue(ADS_TXT_PATH.is_file(), f"Mangler {ADS_TXT_PATH}")
        content = ADS_TXT_PATH.read_text(encoding="utf-8")
        data_lines = [
            line.strip()
            for line in content.splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]
        valid_lines = [line for line in data_lines if VALID_ADS_LINE_RE.match(line)]
        self.assertGreaterEqual(
            len(valid_lines),
            1,
            f"Ingen gyldig ads.txt-linje fundet i {ADS_TXT_PATH}: {data_lines!r}",
        )
        self.assertTrue(
            any(EXPECTED_PUBLISHER_ID in line for line in valid_lines),
            f"Forventede {EXPECTED_PUBLISHER_ID} i {valid_lines!r}",
        )

    def test_ads_txt_contains_no_placeholder_markers(self) -> None:
        self.assertTrue(ADS_TXT_PATH.is_file(), f"Mangler {ADS_TXT_PATH}")
        content = ADS_TXT_PATH.read_text(encoding="utf-8")
        for marker in ("XXXX", "TODO", "FIXME", "placeholder", "[[", "{{", "<dit-id>"):
            self.assertNotIn(
                marker.lower(),
                content.lower(),
                f"Pladsholdermarkør '{marker}' fundet i {ADS_TXT_PATH}",
            )


if __name__ == "__main__":
    unittest.main()
