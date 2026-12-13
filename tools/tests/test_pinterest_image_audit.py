"""Offline regression tests for existing Pinterest assets; no network."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import pinterest_image_audit as audit


class PinterestAuditTest(unittest.TestCase):
    def setUp(self):
        self.entries = json.loads((ROOT / "assets/illustrations/manifest.json").read_text())
        self.hashes = json.loads((ROOT / "assets/pins-lock.json").read_text())["git_blob_sha1"]

    def test_inventory(self):
        self.assertEqual(len(audit.validate_inventory(self.entries, self.hashes)), 39)

    def test_missing_pin_fails(self):
        pins = [e for e in self.entries if e.get("pin_file")]
        with self.assertRaises(ValueError):
            audit.validate_inventory(pins[:-1], self.hashes)

    def test_duplicate_pin_fails(self):
        pins = [dict(e) for e in self.entries if e.get("pin_file")]
        pins[-1]["pin_file"] = pins[0]["pin_file"]
        with self.assertRaises(ValueError):
            audit.validate_inventory(pins, self.hashes)

    def test_wrong_dimensions_and_hash_fail(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "assets").mkdir()
            path = root / "assets/test.webp"
            Image.new("RGB", (10, 15)).save(path, format="WEBP")
            data = path.read_bytes()
            # Match Git's NUL-delimited blob header.
            blob_hash = hashlib.sha1(b"blob " + str(len(data)).encode() + bytes([0]) + data, usedforsecurity=False).hexdigest()
            with patch.object(audit, "ROOT", root):
                audit.asset("assets/test.webp", len(data), dimensions=(10, 15), git_hash=blob_hash)
                with self.assertRaisesRegex(ValueError, "dimensions"):
                    audit.asset("assets/test.webp", len(data), dimensions=(11, 15), git_hash=blob_hash)
                with self.assertRaisesRegex(ValueError, "hash mismatch"):
                    audit.asset("assets/test.webp", len(data), dimensions=(10, 15), git_hash="0" * 40)

    def test_full_offline_audit(self):
        result = subprocess.run([sys.executable, str(ROOT / "tools/pinterest_image_audit.py"), "--offline"],
                                cwd=ROOT, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["total"], 39)
        self.assertEqual(report["counts"], {"assets_validated": 39})
        self.assertFalse(report["queue_verified"])


if __name__ == "__main__":
    unittest.main()
