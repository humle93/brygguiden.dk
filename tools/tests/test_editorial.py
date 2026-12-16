import sys
import unittest
from io import BytesIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from audit_wxr import audit
from sitegen.editorial import INTERNAL, reason


class Editorial(unittest.TestCase):
    def test_internal(self):
        for key in INTERNAL:
            self.assertTrue(reason(key))
            self.assertTrue(reason("/" + key + "-2/"))
        self.assertEqual(len(INTERNAL), 9)

    def test_chat(self):
        for msg in ("<p><b>Du sagde:</b> tekst", "ChatGPT sagde&#58;",
                    "User: test", "Vil du have, at jeg skriver en guide?"):
            self.assertTrue(reason("kaffe", msg))

    def test_coffee(self):
        self.assertIsNone(reason("kaffe", "Vil du have en stærkere kop?"))

    def test_export(self):
        xml = b"""<rss xmlns:wp="urn:wp" xmlns:c="urn:content"><channel>
        <item><wp:post_id>12</wp:post_id><wp:post_type>page</wp:post_type>
        <wp:status>publish</wp:status><c:encoded>Assistant: private</c:encoded></item>
        <item><wp:post_type>post</wp:post_type><wp:status>draft</wp:status></item>
        </channel></rss>"""
        self.assertEqual(audit(BytesIO(xml)), (1, [(12, "page", "mulig chatdialog")]))
