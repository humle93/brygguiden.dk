#!/usr/bin/env python3
"""Read-only inventory for Pinterest image recovery (GROW-01).
Run from repo checkout. Optional WP_USER / WP_APP_PASSWORD for draft lookup.
Never uploads, updates posts, publishes, or retries the Pinterest queue.
"""
import argparse
import base64
import hashlib
import json
import os
import re
from pathlib import Path
import sys
from io import BytesIO
from PIL import Image
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
API = "https://brygguiden.dk/wp-json/wp/v2"
EXPECTED_PINS = 39
ARTICLE_SIZE = (1200, 675)
PIN_SIZE = (1000, 1500)
PIN_LOCK = ROOT / "assets/pins-lock.json"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def lookup(collection, slug, auth):
    query = {"slug": slug, "per_page": 100,
             "_fields": "id,slug,status,featured_media,link"}
    if auth:
        query.update(status="any", context="edit")
    headers = {"Accept": "application/json", "User-Agent": "brygguiden-image-audit/1.0"}
    if auth:
        headers["Authorization"] = "Basic " + auth
    url = API + "/" + collection + "?" + urllib.parse.urlencode(query)
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.build_opener(NoRedirect()).open(req, timeout=20) as res:
        data = json.load(res)
    if not isinstance(data, list):
        raise ValueError("Unexpected REST response")
    return [p for p in data if p.get("slug") == slug]


def valid_digest(value, length):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{" + str(length) + "}", value) is not None


def validate_inventory(entries, hashes):
    pins = [entry for entry in entries if entry.get("pin_file")]
    paths = [entry["pin_file"] for entry in pins]
    if len(pins) != EXPECTED_PINS or len(hashes) != EXPECTED_PINS:
        raise ValueError(f"Expected {EXPECTED_PINS} pins and locked hashes")
    if len(set(paths)) != EXPECTED_PINS or set(paths) != set(hashes):
        raise ValueError("Pin inventory does not match locked paths")
    if len({entry.get("slug") for entry in pins}) != EXPECTED_PINS:
        raise ValueError("Duplicate pin target slug")
    if any(not valid_digest(entry.get("sha256"), 64) for entry in pins):
        raise ValueError("Missing or invalid article SHA256")
    if any(not valid_digest(hashes[path], 40) for path in paths):
        raise ValueError("Missing or invalid pin Git blob hash")
    return pins


def asset(path, expected_bytes, expected_hash=None, *, dimensions, git_hash=None):
    if expected_hash is None and git_hash is None:
        raise ValueError("Expected asset hash required")
    if expected_hash is not None and not valid_digest(expected_hash, 64):
        raise ValueError("Invalid expected SHA256")
    if git_hash is not None and not valid_digest(git_hash, 40):
        raise ValueError("Invalid expected Git blob hash")
    f = (ROOT / path).resolve()
    if not f.is_relative_to(ROOT / "assets"):
        raise ValueError("Asset outside assets directory")
    data = f.read_bytes()
    if len(data) != expected_bytes or data[:4] != b"RIFF" or data[8:12] != b"WEBP":
        raise ValueError("Invalid WebP or byte count: " + path)
    if expected_hash is not None and hashlib.sha256(data).hexdigest() != expected_hash:
        raise ValueError("SHA256 mismatch: " + path)
    if git_hash is not None:
        blob = f"blob {len(data)}\0".encode("ascii") + data
        if hashlib.sha1(blob, usedforsecurity=False).hexdigest() != git_hash:
            raise ValueError("Git blob hash mismatch: " + path)
    with Image.open(BytesIO(data)) as image:
        if image.format != "WEBP" or image.size != dimensions:
            raise ValueError("Unexpected actual WebP dimensions or format: " + path)
        image.load()
    return path


def classify(entry, matches):
    if len(matches) != 1:
        return "missing_target" if not matches else "ambiguous_target"
    target = matches[0]
    if entry.get("wp_id") is not None and entry["wp_id"] != target["id"]:
        return "id_mismatch"
    if target.get("status") != "publish":
        return "not_published"
    if not isinstance(target.get("featured_media"), int):
        return "unknown_media"
    return "existing_media" if target["featured_media"] else "needs_featured_media"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", help="Validate assets without WordPress requests")
    args = parser.parse_args()
    user, password = os.getenv("WP_USER"), os.getenv("WP_APP_PASSWORD")
    if not args.offline and bool(user) != bool(password):
        parser.error("Provide both WP_USER and WP_APP_PASSWORD, or neither.")
    auth = base64.b64encode(f"{user}:{password}".encode()).decode("ascii") if user and password else None
    try:
        entries = json.loads((ROOT / "assets/illustrations/manifest.json").read_text(encoding="utf-8"))
        hashes = json.loads(PIN_LOCK.read_text(encoding="utf-8"))["git_blob_sha1"]
        entries = validate_inventory(entries, hashes)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        print(json.dumps({"mode": "offline" if args.offline else "read_only",
                          "error": str(exc), "queue_verified": False}, ensure_ascii=False))
        return 1
    rows = []
    errors = 0
    slugs = set()
    for entry in entries:
        if not entry.get("pin_file"):
            continue
        row = {k: entry.get(k) for k in ("slug", "wp_id", "wp_type", "file", "pin_file", "alt", "caption")}
        try:
            if row["slug"] in slugs:
                raise ValueError("Duplicate slug")
            slugs.add(row["slug"])
            if row["wp_type"] not in ("posts", "pages"):
                raise ValueError("Unsupported WordPress type")
            if (entry.get("width"), entry.get("height")) != (1200, 675):
                raise ValueError("Unexpected manifest article dimensions")
            if not row["alt"] or "Illustration (AI)" not in (row["caption"] or ""):
                raise ValueError("Missing alt text or AI disclosure")
            asset(row["file"], entry["bytes"], entry["sha256"], dimensions=ARTICLE_SIZE)
            asset(row["pin_file"], entry["pin_bytes"], dimensions=PIN_SIZE,
                  git_hash=hashes[row["pin_file"]])
            if args.offline:
                row["result"] = "assets_validated"
            else:
                matches = lookup(row["wp_type"], row["slug"], auth)
                row["result"] = classify(entry, matches)
                if len(matches) == 1:
                    row["target"] = matches[0]
                if row["result"] in ("missing_target", "ambiguous_target", "id_mismatch", "unknown_media"):
                    errors += 1
        except Exception as exc:
            row["result"] = "error"
            row["error"] = str(exc)
            errors += 1
        rows.append(row)
    counts = {}
    for row in rows:
        counts[row["result"]] = counts.get(row["result"], 0) + 1
    print(json.dumps({"mode": "offline" if args.offline else "read_only",
                      "total": len(rows), "counts": counts, "rows": rows,
                      "queue_verified": False}, ensure_ascii=False, indent=2))
    return 1 if errors or not rows else 0


if __name__ == "__main__":
    sys.exit(main())
