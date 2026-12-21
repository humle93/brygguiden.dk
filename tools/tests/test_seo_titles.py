import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import seo_titles


class SeoTitlesTest(unittest.TestCase):
    def test_plan(self):
        plan = json.loads(seo_titles.PLAN.read_text())
        self.assertEqual(len(set(plan["titles"].values())), 19)
        self.assertTrue(all(0 < len(t) <= 58 for t in plan["titles"].values()))
        self.assertEqual(len(set(plan["review_noindex"])), 21)
        self.assertFalse(set(plan["review_noindex"]).intersection(plan["titles"]))
        self.assertTrue(all("/" not in s for s in plan["review_noindex"]))

    @patch("seo_titles.wp")
    def test_unchanged_and_missing(self, wp):
        site = "https://brygguiden.dk"
        wp.side_effect = [site, "", "1", site + "/a/",
                          '[{"meta_key":"rank_math_title","meta_value":"A"}]',
                          "2", site + "/b/", "[]"]
        self.assertEqual(list(seo_titles.changes({"a": "A", "b": "B"})),
                         [dict(slug="b", id="2", before=[], after="B")])

    @patch("seo_titles.wp")
    def test_reject_ambiguous_slug(self, wp):
        wp.side_effect = ["https://brygguiden.dk", "", "1 2"]
        with self.assertRaises(ValueError):
            list(seo_titles.changes({"a": "A"}))
