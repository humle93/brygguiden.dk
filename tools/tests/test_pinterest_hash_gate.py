"""Fail closed when the expected image hash is absent or malformed."""
import hashlib
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pinterest_image_audit as audit


class PinterestHashGateTest(unittest.TestCase):
    def setUp(self):
        self.entries = [{"slug": f"slug-{i}", "pin_file": f"assets/pin-{i}.webp",
                         "sha256": "a" * 64} for i in range(39)]
        self.hashes = {e["pin_file"]: "b" * 40 for e in self.entries}

    def test_valid_inventory(self):
        self.assertEqual(len(audit.validate_inventory(self.entries, self.hashes)), 39)

    def test_article_digest_required(self):
        for value in (None, "", False, "a" * 63, "z" * 64):
            with self.subTest(value=value):
                self.entries[0]["sha256"] = value
                with self.assertRaises(ValueError):
                    audit.validate_inventory(self.entries, self.hashes)
        del self.entries[0]["sha256"]
        with self.assertRaises(ValueError):
            audit.validate_inventory(self.entries, self.hashes)

    def test_pin_digest_required(self):
        for value in (None, "", False, "b" * 39, "z" * 40):
            with self.subTest(value=value):
                self.hashes[self.entries[0]["pin_file"]] = value
                with self.assertRaises(ValueError):
                    audit.validate_inventory(self.entries, self.hashes)

    def test_asset_requires_hash_and_accepts_correct_hash(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "assets").mkdir()
            path = root / "assets/test.webp"
            Image.new("RGB", (10, 15)).save(path, format="WEBP")
            data = path.read_bytes()
            with patch.object(audit, "ROOT", root):
                for value in (None, "", False):
                    with self.subTest(value=value):
                        with self.assertRaises(ValueError):
                            audit.asset("assets/test.webp", len(data), value, dimensions=(10, 15))
                self.assertEqual(audit.asset("assets/test.webp", len(data), hashlib.sha256(data).hexdigest(), dimensions=(10, 15)), "assets/test.webp")


if __name__ == "__main__":
    unittest.main()
