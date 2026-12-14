"""Offline regression tests for T-02-01 and T-02-02."""
import io
import unittest
from unittest.mock import patch
from urllib.error import HTTPError
from urllib.parse import parse_qs, urlsplit
from urllib.request import Request

from tools import brygguiden_push as writer


class DraftSafety(unittest.TestCase):
    def setUp(self):
        for name, value in (("BASE", writer.TRUSTED_ORIGIN), ("USER", "test-user"),
                            ("APP_PASSWORD", "test-password")):
            p = patch.object(writer, name, value)
            p.start()
            self.addCleanup(p.stop)
        self.payload = {"slug": "coffee", "title": "Coffee", "content": "Draft", "status": "draft"}

    def test_untrusted_origin_blocked_before_network(self):
        for base in ("http://brygguiden.dk", "https://evil.example", "https://brygguiden.dk@evil.example",
                     "https://brygguiden.dk:444"):
            with self.subTest(base=base), patch.object(writer, "BASE", base), patch.object(writer.urllib.request, "build_opener") as opener:
                self.assertEqual(writer.request("/pages")[0], 0)
                opener.assert_not_called()

    def test_absolute_url_and_existing_id_and_publication_blocked(self):
        cases = [("https://evil.example/pages", "GET", None),
                 ("//evil.example/pages", "GET", None),
                 ("/pages/123", "POST", self.payload),
                 ("/posts/123", "POST", self.payload),
                 ("/pages", "POST", dict(self.payload, status="publish")),
                 ("/pages", "POST", dict(self.payload, id=123))]
        with patch.object(writer.urllib.request, "build_opener") as opener:
            for path, method, payload in cases:
                with self.subTest(path=path, method=method):
                    self.assertEqual(writer.request(path, method=method, payload=payload)[0], 0)
            opener.assert_not_called()

    def test_redirect_handler_rejects_all_destinations(self):
        req = Request(writer.API + "/pages", headers={"Authorization": "Basic fake"})
        handler = writer.NoRedirect()
        for code in (301, 302, 303, 307, 308):
            for destination in ("https://evil.example/", "http://brygguiden.dk/", writer.API + "/posts"):
                with self.subTest(code=code, destination=destination):
                    self.assertIsNone(handler.redirect_request(req, None, code, "", {}, destination))

    def test_redirect_error_is_not_retried_or_logged_with_body(self):
        for code in (301, 302, 303, 307, 308):
            with self.subTest(code=code), patch.object(writer.urllib.request, "build_opener") as builder:
                builder.return_value.open.side_effect = HTTPError(writer.API + "/pages", code, "", {"Location": "https://evil.example/"}, io.BytesIO(b"secret"))
                status, result = writer.request("/pages")
                self.assertEqual(status, code)
                self.assertNotIn("secret", str(result))
                builder.return_value.open.assert_called_once()
                self.assertIsInstance(builder.call_args.args[0], writer.NoRedirect)

    def test_existing_content_any_status_never_written(self):
        for status in ("publish", "draft", "private", "future", "pending"):
            with self.subTest(status=status), patch.object(writer, "request", return_value=(200, [{"id": 123, "slug": "coffee", "status": status, "content": {"raw": "Original"}}])) as req:
                self.assertEqual(writer.write_draft(self.payload)[0], 409)
                self.assertTrue(all(call.kwargs.get("method", "GET") == "GET" for call in req.call_args_list))

    def test_failed_or_malformed_lookup_never_creates(self):
        for response in ((401, {}), (403, {}), (302, {}), (500, {}), (0, {}), (200, {}), (200, [{"id": 123, "slug": "other"}])):
            with self.subTest(response=response), patch.object(writer, "request", return_value=response) as req:
                self.assertEqual(writer.write_draft(self.payload)[0], 0)
                self.assertTrue(all(call.kwargs.get("method", "GET") == "GET" for call in req.call_args_list))

    def test_new_target_only_creates_draft(self):
        with patch.object(writer, "request", side_effect=[(200, []), (200, []), (201, {"id": 42, "status": "draft"})]) as req:
            self.assertEqual(writer.write_draft(self.payload)[0], 201)
            self.assertEqual(req.call_args.args, ("/pages",))
            self.assertEqual(req.call_args.kwargs, {"method": "POST", "payload": self.payload})
            self.assertEqual(len(req.call_args_list), 3)

    def test_slug_query_is_encoded(self):
        slug = "coffee&status=publish"
        with patch.object(writer, "request", return_value=(200, [])) as req:
            self.assertIsNone(writer.find_target(slug))
            for call in req.call_args_list:
                query = parse_qs(urlsplit(call.args[0]).query)
                self.assertEqual(query["slug"], [slug])
                self.assertEqual(query["status"], ["any"])

    def test_no_credentials_means_no_lookup_or_create(self):
        with patch.object(writer, "USER", ""), patch.object(writer, "request") as req:
            self.assertEqual(writer.write_draft(self.payload)[0], 0)
            req.assert_not_called()


if __name__ == "__main__":
    unittest.main()
