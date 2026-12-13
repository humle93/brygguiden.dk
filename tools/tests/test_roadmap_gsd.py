"""Tests af GSD-fasevisningen i tools/roadmap_status.py (--gsd)."""

from __future__ import annotations

import pathlib
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import roadmap_status as rs  # noqa: E402

CHECKLIST = """# Roadmap — 2 af 4 punkter færdige (50 %)

| # | Punkt | Status | Kladde |
| --- | --- | --- | --- |
| 0.1 | A | ✓ | x |
| 0.2 | B | ✓ | x |
| 1.1 | C | ◐ | x |
| 1.2 | D | ☐ | x |
"""


class GsdMappingTest(unittest.TestCase):
    def _run(self, gsd_text: str) -> dict:
        with tempfile.TemporaryDirectory() as tmp:
            roadmap = pathlib.Path(tmp) / "ROADMAP.md"
            gsd = pathlib.Path(tmp) / "GSD.md"
            roadmap.write_text(CHECKLIST, encoding="utf-8")
            gsd.write_text(gsd_text, encoding="utf-8")
            return rs.analyze_gsd(gsd, roadmap)

    def test_interval_og_procent(self):
        data = self._run("| GSD 1 | 0.1-0.2 | x |\n| GSD 2 | 1.1, 1.2 | y |\n")
        self.assertEqual(data["problems"], [])
        self.assertEqual(data["phases"]["1"]["percent"], 100)
        self.assertEqual(data["phases"]["2"]["done"], 0)
        self.assertEqual(data["phases"]["2"]["partial"], 1)
        self.assertEqual(data["percent_exact"], 50.0)

    def test_manglende_og_dobbelt_mapping_fanges(self):
        data = self._run("| GSD 1 | 0.1, 0.2 | x |\n| GSD 2 | 0.2, 9.9 | y |\n")
        joined = " ".join(data["problems"])
        self.assertIn("0.2 er mappet til både", joined)
        self.assertIn("9.9 findes ikke", joined)
        self.assertIn("ikke mappet til en GSD-fase: 1.1, 1.2", joined)

    def test_repoets_planning_daekker_alle_punkter(self):
        data = rs.analyze_gsd()
        self.assertEqual(data["problems"], [])
        self.assertEqual(sum(p["total"] for p in data["phases"].values()), data["total"])


if __name__ == "__main__":
    unittest.main()
