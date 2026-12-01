"""Tests for broen: signatur, idempotens, konflikt, blueprint og godkendelse.

Kør uden WordPress:
    python3 -m unittest discover -s tools/tests -v
"""

from __future__ import annotations

import hashlib
import hmac
import json
import pathlib
import sys
import threading
import unittest
from wsgiref.simple_server import make_server

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import blueprint as bp  # noqa: E402
from bridge_client import BridgeClient, approval_signature, sign  # noqa: E402

SECRET = "test-secret-ikke-i-brug"


class StubBridge:
    """Minimal efterligning af BG_REST: signaturkrav, idempotens og konflikt."""

    def __init__(self):
        self.jobs: dict[str, dict] = {}
        self.calls = 0

    def __call__(self, environ, start_response):
        body = environ["wsgi.input"].read(int(environ.get("CONTENT_LENGTH") or 0)).decode("utf-8")
        timestamp = environ.get("HTTP_X_BG_TIMESTAMP", "")
        signature = environ.get("HTTP_X_BG_SIGNATURE", "")
        job_id = environ.get("HTTP_X_BG_JOB", "")
        self.calls += 1

        expected = sign(SECRET, timestamp, body)
        if not hmac.compare_digest(expected, signature):
            return self._json(start_response, 401, {"ok": False, "error": "bg_bad_signature"})

        payload = json.loads(body)
        digest = hashlib.sha256(body.encode("utf-8")).hexdigest()

        if job_id in self.jobs:
            if self.jobs[job_id]["body_hash"] != digest:
                return self._json(start_response, 409, {"ok": False, "error": "bg_job_conflict"})
            return self._json(start_response, 200, {**self.jobs[job_id]["result"], "replayed": True})

        if payload["action"] == "import_draft":
            content = payload["payload"]["content_html"]
            result = {
                "ok": True,
                "state": "draft_created",
                "post_id": 4711,
                "content_hash": hashlib.sha256(content.encode("utf-8")).hexdigest(),
            }
        elif payload["action"] == "publish_job":
            content_hash = payload["payload"]["content_hash"]
            expected_approval = approval_signature(SECRET, job_id, content_hash)
            approved = hmac.compare_digest(expected_approval, environ.get("HTTP_X_BG_APPROVAL", ""))
            result = {"ok": approved, "state": "published" if approved else "forbidden"}
        else:
            result = {"ok": True, "state": "applied"}

        self.jobs[job_id] = {"body_hash": digest, "result": result}

        return self._json(start_response, 200, result)

    @staticmethod
    def _json(start_response, status: int, payload: dict):
        body = json.dumps(payload).encode("utf-8")
        start_response(f"{status} OK", [("Content-Type", "application/json"), ("Content-Length", str(len(body)))])
        return [body]


class BridgeTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.stub = StubBridge()
        cls.server = make_server("127.0.0.1", 0, cls.stub)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.url = f"http://127.0.0.1:{cls.server.server_address[1]}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        self.client = BridgeClient(base_url=self.url, secret=SECRET, user="", app_password="")

    def test_signature_formel(self):
        # Samme formel som hash_hmac('sha256', ts . "\n" . body, secret) i PHP.
        expected = hmac.new(SECRET.encode(), b"1700000000\n{}", hashlib.sha256).hexdigest()
        self.assertEqual(sign(SECRET, "1700000000", "{}"), expected)

    def test_import_draft_giver_kladde(self):
        package = bp.build("kaffekvaern til espresso")
        status, data = self.client.call("import_draft", package, job_id="job-kladde-0001")
        self.assertEqual(status, 200)
        self.assertEqual(data["state"], "draft_created")

    def test_samme_job_koeres_kun_en_gang(self):
        package = bp.build("stempelkande til to")
        first, _ = self.client.call("import_draft", package, job_id="job-idem-0001")
        second, data = self.client.call("import_draft", package, job_id="job-idem-0001")
        self.assertEqual((first, second), (200, 200))
        self.assertTrue(data["replayed"])

    def test_samme_job_med_andet_indhold_giver_konflikt(self):
        self.client.call("import_draft", bp.build("aeropress guide"), job_id="job-konflikt-01")
        status, data = self.client.call("import_draft", bp.build("pour over guide"), job_id="job-konflikt-01")
        self.assertEqual(status, 409)
        self.assertEqual(data["error"], "bg_job_conflict")

    def test_forkert_hemmelighed_afvises(self):
        forkert = BridgeClient(base_url=self.url, secret="forkert", user="", app_password="")
        status, data = forkert.call("check_permissions", {})
        self.assertEqual(status, 401)

    def test_publish_kraever_godkendelse(self):
        package = bp.build("mokkakande guide")
        self.client.call("import_draft", package, job_id="job-godkend-01")
        content_hash = "a" * 64

        status, data = self.client.call(
            "publish_job", {"slug": package["slug"], "content_hash": content_hash}, job_id="job-godkend-02"
        )
        self.assertEqual(data["state"], "forbidden")

        approval = approval_signature(SECRET, "job-godkend-03", content_hash)
        status, data = self.client.call(
            "publish_job",
            {"slug": package["slug"], "content_hash": content_hash},
            job_id="job-godkend-03",
            approval=approval,
        )
        self.assertEqual(data["state"], "published")


class BlueprintTest(unittest.TestCase):
    def test_tomt_blueprint_stoppes(self):
        problems = bp.validate(bp.build("kaffekvaern"))
        self.assertTrue(any("pladsholdere" in p for p in problems))
        self.assertTrue(any("for få ord" in p for p in problems))

    def test_udfyldt_blueprint_er_gyldigt(self):
        filler = "Det her er rigtig tekst om kaffekværne og formaling uden pladsholdere. " * 90
        package = bp.build("kaffekvaern", sections=[{"h2": "Kort svar", "paragraphs": [filler]}])
        package["content_html"] = bp.PLACEHOLDER_RE.sub("x", package["content_html"])
        self.assertEqual(bp.validate(package), [])
        self.assertGreaterEqual(bp.word_count(package["content_html"]), bp.MIN_WORDS)

    def test_slug_udledes_af_danske_ord(self):
        self.assertEqual(bp.build("kaffekværn til espresso")["slug"], "kaffekvaern-til-espresso")


if __name__ == "__main__":
    unittest.main()
