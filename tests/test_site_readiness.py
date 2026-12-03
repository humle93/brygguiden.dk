"""Offline tests for strict read-only, allowlisted live readiness probes."""
import io
import unittest
import urllib.error

from tools.site_readiness import CHECKS, NoRedirect, probe, targets


class Response:
    status = 200

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False


class Opener:
    def __init__(self, result):
        self.result = result
        self.calls = []

    def open(self, request, timeout):
        self.calls.append((request, timeout))
        if isinstance(self.result, Exception):
            raise self.result
        return self.result


class SiteReadinessTests(unittest.TestCase):
    def test_only_known_https_targets_are_accepted(self):
        for url in ("http://brygguiden.dk/", "https://127.0.0.1/", "https://brygguiden.dk/wp-admin/"):
            with self.assertRaises(ValueError):
                probe(url, opener=Opener(Response()))
        self.assertIn("https://brygguiden.dk/ads.txt", targets())

    def test_successful_response_is_reported_without_mutation(self):
        client = Opener(Response())
        item = probe("https://steamgears.eu/", opener=client)
        self.assertEqual(item["result"], "ok")
        request, timeout = client.calls[0]
        self.assertEqual(request.get_method(), "GET")
        self.assertEqual(timeout, 10)

    def test_missing_page_is_reported_as_review_not_success(self):
        error = urllib.error.HTTPError("https://brygguiden.dk/ads.txt", 404, "Not Found", {}, io.BytesIO())
        item = probe("https://brygguiden.dk/ads.txt", opener=Opener(error))
        self.assertEqual(item["http"], 404)
        self.assertEqual(item["result"], "needs_review")

    def test_redirect_is_blocked(self):
        handler = NoRedirect()
        self.assertIsNone(handler.redirect_request(None, None, 302, "redirect", {}, "http://127.0.0.1/"))


if __name__ == "__main__":
    unittest.main()
