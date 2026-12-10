"""Tests for broen: signatur, idempotens, konflikt, blueprint og godkendelse.

Kør uden WordPress:
    python3 -m unittest discover -s tools/tests -v
"""

from __future__ import annotations

import hashlib
import hmac
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from wsgiref.simple_server import make_server

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import blueprint as bp  # noqa: E402
import build_site  # noqa: E402
from bridge_client import BridgeClient, approval_signature, sign  # noqa: E402
from sitegen import pages as site_pages  # noqa: E402
from sitegen import render as site_render  # noqa: E402

SECRET = "test-secret-ikke-i-brug"


class StubBridge:
    """Minimal efterligning af BG_REST: signaturkrav, idempotens og konflikt."""

    def __init__(self):
        self.jobs: dict[str, dict] = {}
        self.pending: dict[str, dict] = {}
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
            content_hash = hashlib.sha256(content.encode("utf-8")).hexdigest()
            slug = payload["payload"]["slug"]
            self.pending[slug] = {"content_hash": content_hash, "payload": payload["payload"]}
            result = {
                "ok": True,
                "state": "draft_created",
                "post_id": 4711,
                "content_hash": content_hash,
            }
        elif payload["action"] == "publish_job":
            content_hash = payload["payload"]["content_hash"]
            slug = payload["payload"]["slug"]
            expected_approval = approval_signature(SECRET, job_id, content_hash)
            approved = hmac.compare_digest(expected_approval, environ.get("HTTP_X_BG_APPROVAL", ""))
            if not approved:
                result = {"ok": False, "state": "forbidden"}
            elif slug not in self.pending or self.pending[slug]["content_hash"] != content_hash:
                result = {"ok": False, "state": "rejected"}
            else:
                del self.pending[slug]
                result = {"ok": True, "state": "published"}
        else:
            result = {"ok": True, "state": "applied"}

        self.jobs[job_id] = {"body_hash": digest, "result": result}

        return self._json(start_response, 200, result)

    @staticmethod
    def _json(start_response, status: int, payload: dict):
        body = json.dumps(payload).encode("utf-8")
        start_response(f"{status} OK", [("Content-Type", "application/json"), ("Content-Length", str(len(body)))])
        return [body]


PHP_HARNESS = r"""
define('ABSPATH', '/tmp/wp/');
define('WP_PLUGIN_DIR', '/tmp/wp/wp-content/plugins');
define('OBJECT', 'OBJECT');
define('BRIDGE_SECRET', 'test-secret-ikke-i-brug');
$GLOBALS['wp_options'] = [];
$GLOBALS['wp_posts'] = [];
$GLOBALS['wp_meta'] = [];
$GLOBALS['wp_next_id'] = 100;

class WP_Post {
    public int $ID;
    public string $post_title;
    public string $post_name;
    public string $post_content;
    public string $post_status;
    public string $post_type;
    public function __construct(array $data) {
        $this->ID = (int)($data['ID'] ?? 0);
        $this->post_title = (string)($data['post_title'] ?? '');
        $this->post_name = (string)($data['post_name'] ?? '');
        $this->post_content = (string)($data['post_content'] ?? '');
        $this->post_status = (string)($data['post_status'] ?? 'draft');
        $this->post_type = (string)($data['post_type'] ?? 'post');
    }
}
class WP_Error {
    public string $code;
    public string $message;
    public mixed $data;
    public function __construct(string $code, string $message = '', mixed $data = '') {
        $this->code = $code;
        $this->message = $message;
        $this->data = $data;
    }
    public function get_error_code(): string { return $this->code; }
    public function get_error_message(): string { return $this->message; }
    public function get_error_data(): mixed { return $this->data; }
}
class WP_REST_Response {
    public mixed $data;
    public int $status;
    public function __construct(mixed $data = null, int $status = 200) {
        $this->data = $data;
        $this->status = $status;
    }
}
class WP_REST_Request {
    private array $headers = [];
    private string $body = '';
    public function __construct(array $headers = [], string $body = '') {
        foreach ($headers as $k => $v) {
            $this->headers[strtolower($k)] = $v;
        }
        $this->body = $body;
    }
    public function get_header(string $key): ?string {
        return $this->headers[strtolower($key)] ?? null;
    }
    public function get_body(): string {
        return $this->body;
    }
}
class DummyUser {
    public string $user_login = 'redaktion';
    public function exists(): bool { return true; }
}
class DummyTheme {
    public function get(string $key): string { return 'GeneratePress'; }
}
function add_action(...$args) {}
function register_rest_route(...$args) {}
function is_wp_error($thing): bool { return $thing instanceof WP_Error; }
function rest_ensure_response($data) { return $data instanceof WP_REST_Response ? $data : new WP_REST_Response($data, 200); }
function wp_get_current_user() { return new DummyUser(); }
function wp_get_theme() { return new DummyTheme(); }
function get_bloginfo(string $show = ''): string { return $show === 'version' ? '6.7' : 'Brygguiden'; }
function user_can($user, string $cap): bool { return true; }
function home_url(string $path = ''): string { return 'https://brygguiden.dk' . $path; }
function get_option(string $name, $default = false) { return $GLOBALS['wp_options'][$name] ?? $default; }
function add_option(string $name, $value, $dep = '', $autoload = 'yes') {
    if (!array_key_exists($name, $GLOBALS['wp_options'])) $GLOBALS['wp_options'][$name] = $value;
    return true;
}
function update_option(string $name, $value, $autoload = null) {
    $GLOBALS['wp_options'][$name] = $value;
    return true;
}
function delete_option(string $name) {
    unset($GLOBALS['wp_options'][$name]);
    return true;
}
function sanitize_title(string $title): string {
    return trim(preg_replace('/[^a-z0-9-]+/', '-', strtolower($title)), '-');
}
function get_page_by_path(string $slug, $output = 'OBJECT', $types = ['page']) {
    foreach ($GLOBALS['wp_posts'] as $post) {
        if ($post->post_name === $slug && in_array($post->post_type, (array)$types, true)) {
            return $post;
        }
    }
    return null;
}
function wp_insert_post(array $data, bool $wp_error = false) {
    $id = ++$GLOBALS['wp_next_id'];
    $data['ID'] = $id;
    $GLOBALS['wp_posts'][$id] = new WP_Post($data);
    return $id;
}
function wp_update_post(array $data, bool $wp_error = false) {
    $id = (int)$data['ID'];
    $existing = $GLOBALS['wp_posts'][$id];
    $merged = array_merge((array)$existing, $data);
    $GLOBALS['wp_posts'][$id] = new WP_Post($merged);
    return $id;
}
function update_post_meta(int $id, string $key, $value) {
    $GLOBALS['wp_meta'][$id][$key] = $value;
    return true;
}
function get_preview_post_link(int $id): string { return 'https://brygguiden.dk/?p=' . $id . '&preview=true'; }
function get_permalink(int $id): string { return 'https://brygguiden.dk/' . $GLOBALS['wp_posts'][$id]->post_name . '/'; }

require_once __DIR__ . '/wp-plugin/brygguiden-bridge/brygguiden-bridge.php';
"""


def run_php(snippet: str) -> dict:
    php = shutil.which("php")
    if not php:
        raise unittest.SkipTest("php ikke tilgængelig")
    code = "<?php\n" + PHP_HARNESS + "\n" + snippet
    proc = subprocess.run([php], input=code, text=True, capture_output=True, cwd=ROOT)
    if proc.returncode != 0:
        raise AssertionError(f"PHP fejlede ({proc.returncode}):\nSTDOUT:{proc.stdout}\nSTDERR:{proc.stderr}")
    return json.loads(proc.stdout)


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
        _, imp = self.client.call("import_draft", package, job_id="job-godkend-01")
        content_hash = imp["content_hash"]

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

    def test_php_import_draft_stages_new_and_updated_draft_for_publish_job(self):
        snippet = r"""
        $payload1 = [
            'slug' => 'ny-test-guide',
            'title' => 'Ny Test Guide',
            'content_html' => '<p>Første version af teksten.</p>',
            'meta_description' => 'Kort beskrivelse.',
            'focus_keyword' => 'test guide',
            'rank_math_title' => 'Ny Test Guide',
        ];
        $res1 = BG_Actions::import_draft($payload1, 'job-stage-0001');
        $pending1 = BG_Store::get_pending('ny-test-guide');

        $payload2 = [
            'slug' => 'ny-test-guide',
            'title' => 'Ny Test Guide v2',
            'content_html' => '<p>Opdateret version af teksten.</p>',
            'meta_description' => 'Opdateret beskrivelse.',
            'focus_keyword' => 'test guide',
            'rank_math_title' => 'Ny Test Guide v2',
        ];
        $res2 = BG_Actions::import_draft($payload2, 'job-stage-0002');
        $pending2 = BG_Store::get_pending('ny-test-guide');

        $approval = hash_hmac('sha256', 'approve:job-publish-0003:' . $res2['content_hash'], BRIDGE_SECRET);
        $pub = BG_Actions::publish_job(
            ['slug' => 'ny-test-guide', 'content_hash' => $res2['content_hash']],
            'job-publish-0003',
            $approval
        );
        $pending_after = BG_Store::get_pending('ny-test-guide');
        echo json_encode([
            'res1_state' => $res1['state'],
            'pending1_hash' => $pending1['content_hash'] ?? null,
            'res2_state' => $res2['state'],
            'pending2_hash' => $pending2['content_hash'] ?? null,
            'pub_state' => $pub['state'] ?? null,
            'pending_after' => $pending_after,
            'post_status' => $GLOBALS['wp_posts'][$res2['post_id']]->post_status ?? null,
        ]);
        """
        out = run_php(snippet)
        self.assertEqual(out["res1_state"], "draft_created")
        self.assertIsNotNone(out["pending1_hash"])
        self.assertEqual(out["res2_state"], "draft_updated")
        self.assertIsNotNone(out["pending2_hash"])
        self.assertEqual(out["pub_state"], "published")
        self.assertIsNone(out["pending_after"])
        self.assertEqual(out["post_status"], "publish")

    def test_php_rest_rejects_invalid_x_bg_job_header(self):
        snippet = r"""
        $ts = (string)time();
        $body = json_encode(['action' => 'check_permissions', 'payload' => []]);
        $sig = hash_hmac('sha256', $ts . "\n" . $body, BRIDGE_SECRET);
        $bad_req = new WP_REST_Request([
            'X-BG-Timestamp' => $ts,
            'X-BG-Signature' => $sig,
            'X-BG-Job' => '../bad!',
        ], $body);
        $bad_res = BG_REST::handle_job($bad_req);

        $short_req = new WP_REST_Request([
            'X-BG-Timestamp' => $ts,
            'X-BG-Signature' => $sig,
            'X-BG-Job' => 'abc',
        ], $body);
        $short_res = BG_REST::handle_job($short_req);

        $good_req = new WP_REST_Request([
            'X-BG-Timestamp' => $ts,
            'X-BG-Signature' => $sig,
            'X-BG-Job' => 'valid_job-1234',
        ], $body);
        $good_res = BG_REST::handle_job($good_req);

        echo json_encode([
            'bad_is_error' => is_wp_error($bad_res),
            'bad_code' => is_wp_error($bad_res) ? $bad_res->get_error_code() : null,
            'bad_status' => is_wp_error($bad_res) ? ($bad_res->get_error_data()['status'] ?? null) : null,
            'short_is_error' => is_wp_error($short_res),
            'short_code' => is_wp_error($short_res) ? $short_res->get_error_code() : null,
            'good_is_error' => is_wp_error($good_res),
            'good_status' => $good_res instanceof WP_REST_Response ? $good_res->status : null,
        ]);
        """
        out = run_php(snippet)
        self.assertTrue(out["bad_is_error"])
        self.assertEqual(out["bad_code"], "bg_bad_job_id")
        self.assertEqual(out["bad_status"], 422)
        self.assertTrue(out["short_is_error"])
        self.assertEqual(out["short_code"], "bg_bad_job_id")
        self.assertFalse(out["good_is_error"])
        self.assertEqual(out["good_status"], 200)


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


class SitegenAndBuildCheckTest(unittest.TestCase):
    def test_word_count_ignores_script_tags(self):
        markup = (
            "<p>Fem rigtige ord i tekst.</p>"
            '<script type="application/ld+json">'
            '{"@context":"https://schema.org","text":"en to tre fire fem seks syv otte ni ti"}'
            "</script>"
        )
        self.assertEqual(site_pages.word_count(markup), 5)

    def test_build_site_check_fails_on_unknown_internal_slug_links(self):
        filler = " ".join(["kaffeguide"] * 820)
        body = (
            f"<p>{filler}</p>"
            '<p>Se også <a href="/ukendt-intern-side/">ukendt</a> '
            'og <a href="/guides/aeropress/">gammel sti</a>.</p>'
        )
        page = site_pages.Page(
            slug="test-side",
            title="Test side om kaffe",
            description="Kort beskrivelse af test side om kaffe.",
            body=body,
            source="drafts/nye-sider/test-side.html",
            figure={"motif": "filter", "file": "assets/img/pour-over.svg", "alt": "Alt tekst", "caption": "Billedtekst"},
        )
        with tempfile.TemporaryDirectory() as tmp:
            out = pathlib.Path(tmp)
            (out / "assets" / "img").mkdir(parents=True)
            shutil.copy2(ROOT / "tools" / "site" / "style.css", out / "assets" / "style.css")
            shutil.copy2(ROOT / "tools" / "site" / "figures.css", out / "assets" / "figures.css")
            shutil.copy2(ROOT / "assets" / "img" / "pour-over.svg", out / "assets" / "img" / "pour-over.svg")
            (out / "test-side").mkdir()
            (out / "test-side" / "index.html").write_text(
                site_render.page(page, {page.slug}),
                encoding="utf-8",
            )
            (out / "index.html").write_text("<h1>Forside</h1>", encoding="utf-8")
            (out / "404.html").write_text("<h1>404</h1>", encoding="utf-8")
            (out / "sitemap.xml").write_text("<urlset/>", encoding="utf-8")
            (out / "robots.txt").write_text("User-agent: *\n", encoding="utf-8")
            (out / "ads.txt").write_text("google.com, pub-1234567890123456, DIRECT, f08c47fec0942fa0\n", encoding="utf-8")

            problems = build_site.check(out, [page])
            self.assertTrue(any("/ukendt-intern-side/" in p for p in problems), problems)
            self.assertTrue(any("/guides/aeropress/" in p for p in problems), problems)


if __name__ == "__main__":
    unittest.main()

