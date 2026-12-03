"""Read-only regression tests for the documentation audit."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from tools.check_audit_docs import check


class AuditDocumentationTests(unittest.TestCase):
    def make_tree(self, count=39, expected=39, strategy="AdSense alene"):
        temp = TemporaryDirectory()
        root = Path(temp.name)
        (root / "docs").mkdir()
        (root / "docs" / "AUDIT-GOVERNANCE.md").write_text(
            strategy + " Kladde-først Verificeret", encoding="utf-8"
        )
        (root / "docs" / "ROADMAP.md").write_text(
            f"26 af {count} punkter\n[AUDIT-GOVERNANCE.md](AUDIT-GOVERNANCE.md)",
            encoding="utf-8"
        )
        (root / "docs" / "UNIFIED-90-DAY-EXECUTION-PLAN.md").write_text(
            f"(`ROADMAP.md`): {expected} tekniske", encoding="utf-8"
        )
        self.addCleanup(temp.cleanup)
        return root

    def test_matching_status(self):
        self.assertEqual(check(self.make_tree()), [])

    def test_mismatched_item_count_is_rejected(self):
        self.assertIn("Roadmap item count mismatch", check(self.make_tree(expected=40)))

    def test_missing_policy_is_rejected(self):
        self.assertIn("Missing policy: AdSense alene",
                      check(self.make_tree(strategy="Affiliate-only")))

    def test_conflicting_monetization_is_rejected(self):
        root = self.make_tree()
        path = root / "docs" / "ROADMAP.md"
        path.write_text(path.read_text(encoding="utf-8") +
                        "\nhybridmodel: Google AdSense", encoding="utf-8")
        self.assertIn("Conflicting monetization policy", check(root))


if __name__ == "__main__":
    unittest.main()
