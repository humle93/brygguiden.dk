"""Static regression checks for the GitHub Pages publishing gate."""
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
WORKFLOW = ROOT / ".github/workflows/site.yml"
GATE = "${{ github.event_name == 'workflow_dispatch' && github.ref == 'refs/heads/main' && inputs.confirm == 'PUBLISH' }}"


class PagesGateTests(unittest.TestCase):
    def setUp(self):
        self.text = WORKFLOW.read_text(encoding="utf-8")

    def test_artifact_and_deploy_require_manual_main_confirmation(self):
        self.assertIn(f"- if: {GATE}\n        uses: actions/upload-pages-artifact@v3", self.text)
        self.assertIn(f"  deploy:\n    if: {GATE}\n    needs: build", self.text)
        self.assertEqual(self.text.count("actions/deploy-pages@"), 1)
        self.assertEqual(self.text.count("actions/upload-pages-artifact@"), 1)

    def test_dispatch_requires_confirmation_and_build_is_read_only(self):
        self.assertIn("workflow_dispatch:\n    inputs:\n      confirm:", self.text)
        self.assertIn("required: true\n        type: string", self.text)
        self.assertIn("\npermissions:\n  contents: read\n", self.text)
        build = self.text.split("  deploy:", 1)[0]
        self.assertNotIn("pages: write", build)
        self.assertNotIn("id-token: write", build)

    def test_push_and_pr_still_build(self):
        self.assertIn("push:\n    branches: [main]", self.text)
        self.assertIn("pull_request:\n    branches: [main]", self.text)
        self.assertIn("run: python3 tools/verify.py", self.text)
        self.assertIn("run: python3 tools/build_site.py --check", self.text)


if __name__ == "__main__":
    unittest.main()
