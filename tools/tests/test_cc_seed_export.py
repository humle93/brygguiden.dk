"""Tests for Command Center 29-søgeordseksport og kannibaliseringskontrol.

Kør uden WordPress:
    PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tools/tests -v
"""

from __future__ import annotations

import copy
import io
import json
import pathlib
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

sys.dont_write_bytecode = True

ROOT = pathlib.Path(__file__).resolve().parents[2]
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))

import cc_seed_export as seed_export  # noqa: E402
from sitegen import pages as site_pages  # noqa: E402


class CommandCenterSeedExportTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.pages = site_pages.load_pages(verbose=False)
        cls.by_slug = {page.slug: page for page in cls.pages}
        cls.payload = seed_export.build_export(cls.pages)

    def test_export_has_exact_29_count_and_required_coverage(self) -> None:
        self.assertEqual(self.payload["count"], 29)
        self.assertEqual(len(self.payload["keywords"]), 29)
        self.assertEqual(self.payload["publish_policy"], "draft")
        self.assertEqual(self.payload["brand"], "Brygguiden")

        clusters = {entry["cluster"] for entry in self.payload["keywords"]}
        self.assertEqual(clusters, seed_export.REQUIRED_CLUSTERS)

        slugs = {entry["slug"] for entry in self.payload["keywords"]}
        for tool_slug in seed_export.REQUIRED_TOOL_SLUGS:
            self.assertIn(tool_slug, slugs)

        for entry in self.payload["keywords"]:
            self.assertEqual(entry["target_url"], f"https://brygguiden.dk/{entry['slug']}/")
            self.assertEqual(entry["publish_policy"], "draft")
            self.assertTrue(entry["category"])
            self.assertIn(entry["intent"], seed_export.VALID_INTENTS)

        self.assertEqual(seed_export.validate_payload(self.payload, self.by_slug), [])

    def test_every_slug_exists_in_built_site_catalog(self) -> None:
        for entry in self.payload["keywords"]:
            self.assertIn(entry["slug"], self.by_slug)

        mutated = copy.deepcopy(self.payload)
        mutated["keywords"][0]["slug"] = "ikke-eksisterende-guide"
        mutated["keywords"][0]["target_url"] = "https://brygguiden.dk/ikke-eksisterende-guide/"
        problems = seed_export.validate_payload(mutated, self.by_slug)
        self.assertTrue(any("ikke-eksisterende-guide" in p for p in problems), problems)

    def test_rejects_duplicate_or_cannibalizing_keyword(self) -> None:
        dup = copy.deepcopy(self.payload)
        dup["keywords"][1]["keyword"] = "Pour-Over"
        dup["keywords"][1]["normalized_keyword"] = seed_export.normalize_keyword("Pour-Over")
        problems = seed_export.validate_payload(dup, self.by_slug)
        self.assertTrue(any("kannibaliser" in p or "dubleret" in p for p in problems), problems)

        diacritic = copy.deepcopy(self.payload)
        diacritic["keywords"][6]["keyword"] = "kaffekvaern til espresso"
        diacritic["keywords"][6]["normalized_keyword"] = seed_export.normalize_keyword("kaffekvaern til espresso")
        problems = seed_export.validate_payload(diacritic, self.by_slug)
        self.assertTrue(any("kolliderer" in p for p in problems), problems)

    def test_rejects_duplicate_target_slug_or_url(self) -> None:
        mutated = copy.deepcopy(self.payload)
        target = mutated["keywords"][0]
        mutated["keywords"][1]["slug"] = target["slug"]
        mutated["keywords"][1]["target_url"] = target["target_url"]
        mutated["keywords"][1]["page_title"] = target["page_title"]
        mutated["keywords"][1]["source_draft"] = target["source_draft"]
        problems = seed_export.validate_payload(mutated, self.by_slug)
        self.assertTrue(any("dubleret mål-slug" in p for p in problems), problems)
        self.assertTrue(any("dubleret target_url" in p for p in problems), problems)

    def test_enforces_draft_only_publish_policy(self) -> None:
        top_bad = copy.deepcopy(self.payload)
        top_bad["publish_policy"] = "publish"
        top_problems = seed_export.validate_payload(top_bad, self.by_slug)
        self.assertTrue(any("top-level publish_policy" in p for p in top_problems), top_problems)

        row_bad = copy.deepcopy(self.payload)
        row_bad["keywords"][4]["publish_policy"] = "publish"
        row_problems = seed_export.validate_payload(row_bad, self.by_slug)
        self.assertTrue(any("publish_policy skal være 'draft'" in p for p in row_problems), row_problems)

    def test_rejects_forbidden_brand_tokens(self) -> None:
        bad_brand = copy.deepcopy(self.payload)
        bad_brand["keywords"][0]["page_title"] = "Kaffeguiden: testtitel"
        brand_problems = seed_export.validate_payload(bad_brand, self.by_slug)
        self.assertTrue(any("kaffeguiden" in p for p in brand_problems), brand_problems)

        bad_author = copy.deepcopy(self.payload)
        bad_author["keywords"][2]["keyword"] = "humle91 test"
        bad_author["keywords"][2]["normalized_keyword"] = "humle91 test"
        author_problems = seed_export.validate_payload(bad_author, self.by_slug)
        self.assertTrue(any("humle91" in p for p in author_problems), author_problems)

    def test_cli_write_and_check_parity(self) -> None:
        buf_out = io.StringIO()
        buf_err = io.StringIO()
        with redirect_stdout(buf_out), redirect_stderr(buf_err):
            rc = seed_export.main(["--check"])
        self.assertEqual(rc, 0, buf_out.getvalue() + buf_err.getvalue())

        with tempfile.TemporaryDirectory() as tmp:
            temp_file = pathlib.Path(tmp) / "keywords-29.json"
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                write_rc = seed_export.main(["--write", "--file", str(temp_file)])
                check_rc = seed_export.main(["--check", "--file", str(temp_file)])
            self.assertEqual(write_rc, 0)
            self.assertEqual(check_rc, 0)
            self.assertEqual(temp_file.read_text(encoding="utf-8"), seed_export.render_json(self.payload))

            drifted = json.loads(temp_file.read_text(encoding="utf-8"))
            drifted["keywords"].pop()
            drifted["count"] = 28
            temp_file.write_text(json.dumps(drifted, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
                fail_rc = seed_export.main(["--check", "--file", str(temp_file)])
            self.assertEqual(fail_rc, 1)


if __name__ == "__main__":
    unittest.main()
