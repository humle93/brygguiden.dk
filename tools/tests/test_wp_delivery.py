import sys
import unittest
from email.message import Message
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import check_wp_delivery as delivery


class DeliveryTests(unittest.TestCase):
    def test_cache_requires_positive_disk_hits_in_comment(self):
        line = b"Object Caching 3/7 objects using Disk"
        self.assertEqual(delivery.cache_counts(b"<!--" + line + b"-->"), (3, 7))
        for invalid in (line, line.replace(b"3/7", b"0/7"), line.replace(b"Disk", b"Redis")):
            body = invalid if invalid == line else b"<!--" + invalid + b"-->"
            with self.assertRaises(ValueError):
                delivery.cache_counts(body)

    @patch.object(delivery, "get")
    def test_svg_requires_media_type_and_svg_root(self, get):
        headers = Message()
        headers["Content-Type"] = "image/svg+xml"
        get.return_value = headers, b'<svg xmlns="http://www.w3.org/2000/svg"/>'
        delivery.verify_svg("test")
        get.return_value = headers, b"<html/>"
        with self.assertRaises(ValueError):
            delivery.verify_svg("test")
        headers.replace_header("Content-Type", "text/html")
        with self.assertRaises(ValueError):
            delivery.verify_svg("test")

    @patch.object(delivery, "get")
    def test_collects_drafts_across_pages_and_collections(self, get):
        get.side_effect = [
            ({"X-WP-TotalPages": "2"}, b'[{"slug":"a","status":"draft"}]'),
            ({"X-WP-TotalPages": "2"}, b'[{"slug":"b","status":"draft"}]'),
            ({"X-WP-TotalPages": "1"}, b'[{"slug":"c","status":"publish"}]'),
        ]
        self.assertEqual(delivery.draft_slugs("test"), {"a", "b"})
        self.assertIn("page=2&", get.call_args_list[1].args[0])
        self.assertIn("/pages?", get.call_args_list[2].args[0])
